"""SQLite queue and incident registry, shared by polling and the supervisor."""
from contextlib import contextmanager
from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import sqlite3
import time
from engine.pipeline_common import redact

STATES = ('new', 'waiting_data', 'queued', 'running', 'done', 'failed_infra', 'parked', 'held', 'held_config')


class Ledger:
    owner = "legacy"
    def __init__(self, data):
        self.data = Path(data).resolve()
        self.path = self.data / 'state' / 'ledger.sqlite3'
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            db.executescript('''
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS items (
                    id INTEGER PRIMARY KEY, orcus_id TEXT NOT NULL, channel TEXT NOT NULL,
                    window_label TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'new',
                    payload TEXT NOT NULL, plan TEXT, result TEXT, signature TEXT, incident_id TEXT,
                    retry_at REAL, attempts INTEGER NOT NULL DEFAULT 0,
                    created_at REAL NOT NULL, updated_at REAL NOT NULL,
                    UNIQUE(orcus_id, channel, window_label));
                CREATE TABLE IF NOT EXISTS incidents (
                    id TEXT PRIMARY KEY, signature TEXT NOT NULL, status TEXT NOT NULL,
                    category TEXT NOT NULL, created_at REAL NOT NULL, metadata TEXT NOT NULL);
                CREATE INDEX IF NOT EXISTS incident_signature ON incidents(signature);
                CREATE TABLE IF NOT EXISTS launches (
                    id INTEGER PRIMARY KEY, incident_id TEXT NOT NULL, time REAL NOT NULL);
            ''')
            if 'config_message' not in {r['name'] for r in db.execute('PRAGMA table_info(items)')}:
                db.execute('ALTER TABLE items ADD COLUMN config_message TEXT')
            if 'incident_id' not in {r['name'] for r in db.execute('PRAGMA table_info(items)')}:
                db.execute('ALTER TABLE items ADD COLUMN incident_id TEXT')

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=30)
        db.row_factory = sqlite3.Row
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    @staticmethod
    def decode(row):
        if row is None:
            return None
        item = dict(row)
        for key in ('payload', 'plan', 'result', 'metadata'):
            if key in item and item[key] is not None:
                item[key] = json.loads(item[key])
        return item

    def add(self, target, window_label=None):
        payload = asdict(target) if is_dataclass(target) else target
        oid, channel = payload['orcus_id'], payload['channel']
        label = window_label or channel
        now = time.time()
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO items '
                       '(orcus_id,channel,window_label,payload,created_at,updated_at) VALUES (?,?,?,?,?,?)',
                       (oid, channel, label, redact(json.dumps(payload)), now, now))
            row = db.execute('SELECT * FROM items WHERE orcus_id=? AND channel=? AND window_label=?',
                             (oid, channel, label)).fetchone()
            # A pending target can gain photometry; completed/in-flight inputs remain immutable.
            if row['state'] in ('new', 'waiting_data'):
                db.execute('UPDATE items SET payload=?,updated_at=? WHERE id=?',
                           (redact(json.dumps(payload)), now, row['id']))
        return self.get(row['id'])

    def get(self, item_id):
        with self.connect() as db:
            return self.decode(db.execute('SELECT * FROM items WHERE id=?', (item_id,)).fetchone())

    def items(self, states=None):
        with self.connect() as db:
            sql, args = 'SELECT * FROM items', []
            if states:
                sql += ' WHERE state IN (' + ','.join('?' for _ in states) + ')'
                args = list(states)
            return [self.decode(r) for r in db.execute(sql + ' ORDER BY id', args)]

    def update(self, item_id, state=None, **values):
        allowed = {'payload', 'plan', 'result', 'signature', 'incident_id', 'retry_at', 'attempts', 'config_message'}
        if set(values) - allowed or (state is not None and state not in STATES):
            raise ValueError('Invalid ledger update')
        if state is not None:
            values['state'] = state
        values['updated_at'] = time.time()
        for key in ('payload', 'plan', 'result'):
            if key in values:
                values[key] = redact(json.dumps(values[key], default=str))
        with self.connect() as db:
            db.execute('UPDATE items SET ' + ','.join(k + '=?' for k in values) + ' WHERE id=?',
                       [*values.values(), item_id])

    def ready(self, now=None):
        now = time.time() if now is None else now
        with self.connect() as db:
            db.execute("UPDATE items SET state='queued',updated_at=? WHERE state='new' OR "
                       "(state IN ('failed_infra','waiting_data') AND (retry_at IS NULL OR retry_at<=?))",
                       (now, now))

    def claim(self):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute("SELECT * FROM items WHERE state='queued' ORDER BY id LIMIT 1").fetchone()
            if row is None:
                return None
            db.execute("UPDATE items SET state='running', attempts=attempts+1,updated_at=? WHERE id=?",
                       (time.time(), row['id']))
            return self.decode(db.execute('SELECT * FROM items WHERE id=?', (row['id'],)).fetchone())

    def recover_running(self):
        """Caller MUST hold supervisor.lock: no live stage can then own these rows."""
        with self.connect() as db:
            db.execute("UPDATE items SET state='queued' WHERE state='running'")

    def for_signature(self, signature, state, incident_id=None):
        with self.connect() as db:
            sql = ("UPDATE items SET state=?,retry_at=NULL,updated_at=? "
                   "WHERE signature=? AND state IN ('parked','held')")
            args = [state, time.time(), signature]
            if incident_id is not None:
                sql += ' AND incident_id=?'
                args.append(incident_id)
            db.execute(sql, args)

    def counts(self):
        with self.connect() as db:
            return {state: count for state, count in db.execute('SELECT state,count(*) FROM items GROUP BY state')}

    def incidents(self, all_owners=False):
        with self.connect() as db:
            rows=[self.decode(r) for r in db.execute('SELECT * FROM incidents ORDER BY created_at DESC')]
        return rows if all_owners else [r for r in rows if self.incident_owner(r)==self.owner]

    @staticmethod
    def incident_owner(row):
        return row['metadata'].get('owner','r5' if row['metadata'].get('r5') else 'legacy')

    def incident(self, incident_id):
        with self.connect() as db:
            row=self.decode(db.execute('SELECT * FROM incidents WHERE id=?', (incident_id,)).fetchone())
        return row if row and self.incident_owner(row)==self.owner else None

    def update_incident(self, incident_id, status=None, **metadata):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = self.decode(db.execute('SELECT * FROM incidents WHERE id=?', (incident_id,)).fetchone())
            if not row or self.incident_owner(row)!=self.owner: raise ValueError('Incident belongs to another owner')
            row['metadata'].update(metadata)
            db.execute('UPDATE incidents SET status=?,metadata=? WHERE id=?',
                       (status or row['status'], redact(json.dumps(row['metadata'], default=str)), incident_id))

    def requeue(self, item_id):
        """Explicit operator recovery; never reset active or completed science."""
        from engine.pipeline_common import file_lock
        with file_lock(self.data / 'state/supervisor.lock'):
            with self.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                row=db.execute('SELECT * FROM items WHERE id=?',(item_id,)).fetchone()
                if row is None: raise ValueError('Unknown item id')
                if row['state'] not in ('held_config','held','failed_infra','waiting_data'):
                    raise ValueError('Only held/failed/waiting items can be requeued')
                db.execute("UPDATE items SET state='queued',retry_at=NULL,config_message=NULL,updated_at=? WHERE id=?",
                           (time.time(),item_id))
        return self.get(item_id)

    def insert_r5_checkpoints(self, snapshot, policies=None, now=None):
        """Thin protected-policy hook; caller holds supervisor.lock after schedule."""
        from engine.r5_state import R5State
        return R5State(self.data).reconcile(snapshot,policies=policies,now=now)
