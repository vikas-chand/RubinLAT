"""Protected R5 state. Legacy items are never readied, claimed or updated here."""
from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import math
import sqlite3
import time
import copy
import tempfile
import shutil
from engine.ledger import Ledger
from engine.pipeline_common import file_lock, redact
from engine.product_store import digest
from engine.r5_policy import anchor_for, checkpoint_plan, wall_from_met, plan_cost


class ReadonlyConnection(sqlite3.Connection):
    scratch = None
    def close(self):
        super().close()
        if self.scratch: self.scratch.cleanup()


def readonly(data):
    path = Path(data)/'state/ledger.sqlite3'
    if not path.exists(): return None
    wal = path.with_name(path.name+'-wal')
    scratch = None
    if wal.exists() and wal.stat().st_size:
        # SQLite may create SHM even in mode=ro. Only the private copy may do so.
        scratch = tempfile.TemporaryDirectory(prefix='r5-readonly-')
        dest = Path(scratch.name)/path.name
        shutil.copyfile(path,dest)
        shutil.copyfile(wal,dest.with_name(dest.name+'-wal'))
        uri = dest.as_uri()+'?mode=ro'
    else: uri = path.resolve().as_uri()+'?mode=ro&immutable=1'
    db = sqlite3.connect(uri,uri=True,factory=ReadonlyConnection)
    db.scratch=scratch;db.row_factory=sqlite3.Row
    return db


def install(ledger):
    """Only the schedule entry point calls this, under supervisor.lock."""
    with ledger.connect() as db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS r5_snapshots (
            id INTEGER PRIMARY KEY, orcus_id TEXT NOT NULL, snapshot_met REAL NOT NULL,
            sha256 TEXT NOT NULL, payload TEXT NOT NULL, raw TEXT NOT NULL,
            UNIQUE(orcus_id,snapshot_met,sha256));
        CREATE TABLE IF NOT EXISTS r5_clocks (
            orcus_id TEXT NOT NULL, notice_key TEXT NOT NULL, resolution TEXT NOT NULL,
            PRIMARY KEY(orcus_id,notice_key));
        CREATE TABLE IF NOT EXISTS r5_events (
            orcus_id TEXT PRIMARY KEY, anchor_revision INTEGER, status TEXT NOT NULL,
            config_message TEXT, snapshot_id INTEGER, ever_triggered INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS r5_anchors (
            orcus_id TEXT NOT NULL, revision INTEGER NOT NULL, anchor TEXT NOT NULL,
            created_at REAL NOT NULL, PRIMARY KEY(orcus_id,revision));
        CREATE TABLE IF NOT EXISTS r5_items (
            id INTEGER PRIMARY KEY, orcus_id TEXT NOT NULL, channel TEXT NOT NULL,
            window_label TEXT NOT NULL, t_k INTEGER NOT NULL, state TEXT NOT NULL,
            payload TEXT NOT NULL, plan TEXT NOT NULL, result TEXT,
            finality TEXT NOT NULL DEFAULT 'WAITING_DATA', outcome TEXT,
            phase TEXT NOT NULL DEFAULT 'PROVISIONAL', retry_at REAL, attempts INTEGER NOT NULL DEFAULT 0,
            signature TEXT, incident_id TEXT, config_message TEXT,
            created_at REAL NOT NULL, updated_at REAL NOT NULL,
            UNIQUE(orcus_id,t_k));
        CREATE TABLE IF NOT EXISTS r5_plan_revisions (
            item_id INTEGER NOT NULL, fingerprint TEXT NOT NULL, plan TEXT NOT NULL,
            reason TEXT NOT NULL, created_at REAL NOT NULL, PRIMARY KEY(item_id,fingerprint));
        CREATE TABLE IF NOT EXISTS r5_plans (
            item_id INTEGER NOT NULL, anchor_revision INTEGER NOT NULL, plan TEXT NOT NULL,
            PRIMARY KEY(item_id,anchor_revision));
        ''')
        for table,name,declaration in (('r5_snapshots','last_seen_met','REAL'),
                ('r5_items','data_waits','INTEGER NOT NULL DEFAULT 0'),
                ('r5_items','rerun_pending','INTEGER NOT NULL DEFAULT 0'),
                ('r5_events','first_trigger_tk','INTEGER'),
                ('r5_events','coincidence_fingerprint','TEXT'),('r5_events','coincidence_trigger_tk','INTEGER'),
                ('r5_events','coincidence_matches','TEXT')):
            if name not in {r[1] for r in db.execute('PRAGMA table_info('+table+')')}:
                db.execute('ALTER TABLE '+table+' ADD COLUMN '+name+' '+declaration)
        db.execute('CREATE INDEX IF NOT EXISTS r5_snapshot_latest ON r5_snapshots(orcus_id,id DESC)')
        db.execute("UPDATE r5_items SET finality='FINAL' WHERE state='done' AND outcome IN ('merged','not_applicable') AND rerun_pending=0")
        db.execute("""UPDATE r5_items SET state=CASE WHEN finality='FINAL' OR outcome IN
            ('merged','not_applicable') THEN 'done' ELSE 'waiting_data' END,
            config_message=NULL,retry_at=COALESCE(retry_at,0)
            WHERE state='held_config' AND EXISTS (SELECT 1 FROM r5_events e WHERE
            e.orcus_id=r5_items.orcus_id AND e.config_message=r5_items.config_message)
            AND (config_message IN ('no_bracket','unmapped class','unmapped stream','trigger detail pending','t0_conflict')
                 OR config_message LIKE '%; %')""")


class R5State(Ledger):
    def __init__(self, data):
        # Never run legacy DDL or create R5 schema implicitly.
        self.data = Path(data).resolve()
        self.path = self.data/'state/ledger.sqlite3'

    def add(self, *args, **kwargs):
        raise TypeError('R5 uses reconcile; legacy add is forbidden')

    def snapshot(self, target, raw, snapshot_met):
        payload = copy.deepcopy(asdict(target) if is_dataclass(target) else target)
        raw = copy.deepcopy(raw)
        phot=payload.get('meta',{}).pop('photometry',None)
        if phot is not None:
            raw['photometry']=phot
            if isinstance(raw.get('meta'),dict): raw['meta'].pop('photometry',None)
        sha = digest(dict(raw=raw,payload=payload))
        with self.connect() as db:
            row=db.execute('SELECT * FROM r5_snapshots WHERE orcus_id=? ORDER BY id DESC LIMIT 1',
                           (payload['orcus_id'],)).fetchone()
            if row and row['sha256']==sha:
                db.execute('UPDATE r5_snapshots SET last_seen_met=? WHERE id=?',(snapshot_met,row['id']))
            else:
                db.execute('INSERT INTO r5_snapshots(orcus_id,snapshot_met,last_seen_met,sha256,payload,raw) VALUES (?,?,?,?,?,?)',
                           (payload['orcus_id'],snapshot_met,snapshot_met,sha,json.dumps(payload),json.dumps(raw)))
            row=dict(db.execute('SELECT * FROM r5_snapshots WHERE orcus_id=? ORDER BY id DESC LIMIT 1',
                                (payload['orcus_id'],)).fetchone())
        self.prune_snapshots(payload['orcus_id'])
        row['snapshot_met']=row['last_seen_met']
        row['payload']=self.hydrate(row['payload'],row['raw'])
        return row

    def snapshots(self):
        with self.connect() as db:
            rows = db.execute('SELECT s.* FROM r5_snapshots s WHERE s.id=(SELECT max(id) FROM r5_snapshots '
                              'WHERE orcus_id=s.orcus_id)').fetchall()
        return [{**dict(r),'snapshot_met':r['last_seen_met'] or r['snapshot_met'],
                 'payload':self.hydrate(r['payload'],r['raw']),'raw':json.loads(r['raw'])} for r in rows]

    @staticmethod
    def hydrate(payload, raw):
        payload=json.loads(payload) if isinstance(payload,str) else copy.deepcopy(payload)
        raw=json.loads(raw) if isinstance(raw,str) else raw
        if 'photometry' in raw: payload.setdefault('meta',{})['photometry']=raw['photometry']
        return payload

    def prune_snapshots(self,oid):
        with self.connect() as db:
            db.execute("""DELETE FROM r5_snapshots WHERE orcus_id=? AND id !=
                (SELECT max(id) FROM r5_snapshots WHERE orcus_id=?) AND sha256 NOT IN
                (SELECT json_extract(anchor,'$.input_snapshot_sha256') FROM r5_anchors WHERE orcus_id=?)""",(oid,oid,oid))

    def replan(self,item,reason='settings_changed',policies=None):
        """Append a plan revision using today's recipes; preserve every prior plan."""
        old=item['plan'];anchor=self.anchor(item['orcus_id'],old['anchor_revision'])
        previous=int(round(old['windows']['bin']['met_start']-old['t0_met']))
        from engine.r5_daemon import policy_config
        new=checkpoint_plan(anchor,item['t_k'],previous,old['anchor_revision'],
                            policy_config(self.data,policies,persist=False))
        if new==old: return item
        with self.connect() as db:
            for plan,why in ((old,'previous'),(new,reason)):
                db.execute('INSERT OR IGNORE INTO r5_plan_revisions VALUES (?,?,?,?,?)',
                           (item['id'],plan['fingerprint'],json.dumps(plan),why,time.time()))
            db.execute('UPDATE r5_items SET plan=? WHERE id=?',(json.dumps(new),item['id']))
        return self.get(item['id'])

    def anchor(self, oid, revision=None):
        with self.connect() as db:
            if revision is None:
                e = db.execute('SELECT * FROM r5_events WHERE orcus_id=?', (oid,)).fetchone()
                if not e or e['anchor_revision'] is None: return None
                revision = e['anchor_revision']
            r = db.execute('SELECT anchor FROM r5_anchors WHERE orcus_id=? AND revision=?', (oid,revision)).fetchone()
        return json.loads(r[0]) if r else None

    def reconcile(self, snapshot, policies=None, now=None):
        from engine.rubinlat_run import LATENCY_S
        now = time.time() if now is None else now
        t = snapshot['payload']; t = json.loads(t) if isinstance(t, str) else t
        oid = t['orcus_id']; new = anchor_for(t, snapshot['sha256'], policies)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            old_event = db.execute('SELECT * FROM r5_events WHERE orcus_id=?', (oid,)).fetchone()
            db.execute('INSERT OR IGNORE INTO r5_events(orcus_id,status) VALUES (?,?)', (oid,'ACTIVE'))
            db.execute('UPDATE r5_events SET snapshot_id=? WHERE orcus_id=?', (snapshot['id'],oid))
            if new.get('hold'):
                db.execute("UPDATE r5_events SET status='held_config',config_message=? WHERE orcus_id=?", (new['hold'],oid))
                return new
            old = None
            rev = old_event['anchor_revision'] if old_event else None
            if rev:
                old = json.loads(db.execute('SELECT anchor FROM r5_anchors WHERE orcus_id=? AND revision=?', (oid,rev)).fetchone()[0])
            moved = old and separation(old['ra'], old['dec'], new['ra'], new['dec']) > .05
            timing = old and (old['t0_met'] != new['t0_met'] or old['delta_s'] != new['delta_s'])
            if old and new['t_stop_s']>=old['t_stop_s'] and not timing:
                # Preserve appended off-grid endpoints on every poll, before comparison.
                new['ladder'] = old['ladder']+[tk for tk in new['ladder'] if tk>old['t_stop_s']]
                from engine.r5_policy import merge_for_bracket
                new.update(merge_for_bracket(new['ladder'],new['delta_s'],new['kind']=='source' and new['delta_s'] is not None))
            class_changed = old and old['class_row'] != new['class_row']
            policy_changed = old and (old['t_stop_s'] != new['t_stop_s'] or old['checkpoints'] != new['checkpoints'])
            changed = old is None or moved or timing or class_changed or policy_changed
            if not changed:
                pending=db.execute("SELECT count(*) FROM r5_items WHERE orcus_id=? AND finality!='FINAL' AND COALESCE(outcome,'') NOT IN ('merged','not_applicable')",(oid,)).fetchone()[0]
                db.execute("UPDATE r5_events SET config_message=NULL,status=CASE WHEN status='held_config' THEN ? ELSE status END WHERE orcus_id=?", ('ACTIVE' if pending else 'ENDED',oid))
                return old
            if old and not moved:
                new['ra'], new['dec'] = old['ra'], old['dec']
            rev = (rev or 0)+1
            new['revision'] = rev
            db.execute('INSERT INTO r5_anchors VALUES (?,?,?,?)', (oid,rev,json.dumps(new),now))
            db.execute("UPDATE r5_events SET anchor_revision=?,status='ACTIVE',config_message=NULL WHERE orcus_id=?", (rev,oid))
            if moved or timing:
                db.execute('UPDATE r5_events SET first_trigger_tk=NULL,ever_triggered=0,coincidence_fingerprint=NULL,coincidence_trigger_tk=NULL,coincidence_matches=NULL WHERE orcus_id=?',(oid,))
            t=copy.deepcopy(t);t.get('meta',{}).pop('photometry',None)
            existing = {r['t_k']: dict(r) for r in db.execute('SELECT * FROM r5_items WHERE orcus_id=?', (oid,))}
            previous = 0
            for tk in new['ladder']:
                plan = checkpoint_plan(new, tk, previous, rev, policies)
                outcome = 'merged' if str(tk) in new['merge_map'] else None
                if not outcome: previous = tk
                prior = existing.get(tk)
                prior_plan=json.loads(prior['plan']) if prior else None
                same_window = prior and not moved and not timing and all(
                    prior_plan['windows'][role][edge]==plan['windows'][role][edge]
                    for role in ('bin','cum') for edge in ('met_start','met_stop'))
                due = wall_from_met(new['t0_met']+tk+LATENCY_S)
                state = 'done' if outcome else 'waiting_data'
                if not prior:
                    db.execute('INSERT INTO r5_items(orcus_id,channel,window_label,t_k,state,payload,plan,retry_at,outcome,created_at,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                               (oid,t['channel'],f'r5:{tk}',tk,state,json.dumps(t),json.dumps(plan),due,outcome,now,now))
                    item_id = db.execute('SELECT last_insert_rowid()').fetchone()[0]
                else:
                    item_id = prior['id']
                    if same_window and prior['outcome'] != 'not_applicable':
                        # Class horizon changes do not refit unchanged earlier windows.
                        if prior_plan['windows']!=plan['windows']:
                            for revision,why in ((prior_plan,'previous'),(plan,'settings_changed')):
                                db.execute('INSERT OR IGNORE INTO r5_plan_revisions VALUES (?,?,?,?,?)',
                                           (item_id,revision['fingerprint'],json.dumps(revision),why,now))
                            db.execute("UPDATE r5_items SET plan=?,state='waiting_data',rerun_pending=1,retry_at=? WHERE id=?",
                                       (json.dumps(plan),max(now,prior['retry_at'] or 0) if prior['finality']!='FINAL' else now,item_id))
                        else: plan = prior_plan
                    else:
                        db.execute('UPDATE r5_items SET state=?,payload=?,plan=?,retry_at=?,outcome=?,finality=?,phase=?,result=NULL,rerun_pending=0,data_waits=0,attempts=0,updated_at=?,config_message=NULL WHERE id=?',
                                   (state,json.dumps(t),json.dumps(plan),due,outcome,'WAITING_DATA','PROVISIONAL',now,item_id))
                db.execute('INSERT OR IGNORE INTO r5_plans VALUES (?,?,?)', (item_id,plan['anchor_revision'],json.dumps(plan)))
            # Merged windows have no analysis to await; their disposition is final.
            db.execute("UPDATE r5_items SET finality='FINAL' WHERE orcus_id=? AND outcome='merged' AND state='done'", (oid,))
            for tk, prior in existing.items():
                if tk not in new['ladder']:
                    db.execute("UPDATE r5_items SET state='done',outcome='not_applicable',finality='FINAL',rerun_pending=0,updated_at=? WHERE id=?", (now,prior['id']))
        self.end_if_complete(oid)
        from engine.r5_products import reconcile_pointers
        reconcile_pointers(self.data,self,oid)
        from engine.r5_products import event_root,safe_render
        if (event_root(self.data,oid)/'history.json').exists(): safe_render(self.data,self,oid)
        self.prune_snapshots(oid)
        return new

    def get(self, item_id):
        with self.connect() as db:
            return self.decode(db.execute('SELECT * FROM r5_items WHERE id=?', (item_id,)).fetchone())

    def items(self, states=None, orcus_id=None):
        with self.connect() as db:
            query = 'SELECT * FROM r5_items'
            args = [];where=[]
            if states:
                where.append('state IN ('+','.join('?' for _ in states)+')'); args.extend(states)
            if orcus_id is not None: where.append('orcus_id=?');args.append(orcus_id)
            if where: query += ' WHERE '+' AND '.join(where)
            return [self.decode(r) for r in db.execute(query+' ORDER BY id', args)]

    def update(self, item_id, state=None, **values):
        allowed = {'payload','plan','result','signature','incident_id','retry_at','attempts','config_message',
                   'outcome','finality','phase','data_waits','rerun_pending'}
        if set(values)-allowed: raise ValueError('Invalid R5 update')
        if state is not None:
            if state not in ('waiting_data','queued','running','done','failed_infra','held_config','parked','held'): raise ValueError(state)
            values['state'] = state
        values['updated_at'] = time.time()
        for k in ('payload','plan','result'):
            if k in values: values[k] = json.dumps(values[k])
        with self.connect() as db:
            db.execute('UPDATE r5_items SET '+','.join(k+'=?' for k in values)+' WHERE id=?', [*values.values(),item_id])

    def ready(self, now=None):
        now = time.time() if now is None else now
        with self.connect() as db:
            db.execute("UPDATE r5_items SET state='queued' WHERE state IN ('waiting_data','failed_infra') AND retry_at<=? AND (orcus_id IN (SELECT orcus_id FROM r5_events WHERE status='ACTIVE') OR (rerun_pending=1 AND orcus_id IN (SELECT orcus_id FROM r5_events WHERE status='ENDED')))", (now,))

    def claim(self, exclude=(), exclude_orcus=()):
        exclude=list(exclude);exclude_orcus=list(exclude_orcus)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            exclusions=" AND i.id NOT IN ("+",".join("?" for _ in exclude)+")" if exclude else ""
            # Parallel coordinator: no second item of an event in flight or awaiting reconcile.
            if exclude_orcus: exclusions+=" AND i.orcus_id NOT IN ("+",".join("?" for _ in exclude_orcus)+")"
            r = db.execute("SELECT i.* FROM r5_items i JOIN r5_events e USING(orcus_id) WHERE i.state='queued' AND (e.status='ACTIVE' OR (i.rerun_pending=1 AND e.status='ENDED'))"+exclusions+" ORDER BY CASE WHEN outcome='query_pending' THEN 4 WHEN phase='FINAL' OR rerun_pending=1 THEN 3 WHEN json_extract(payload,'$.meta.kind')='gcn' THEN 0 ELSE 1 END,retry_at,i.id LIMIT 1",exclude+exclude_orcus).fetchone()
            if not r: return None
            # attempts increment only once data are ready, or a real infrastructure failure occurs.
            db.execute("UPDATE r5_items SET state='running',updated_at=? WHERE id=?", (time.time(),r['id']))
            return self.decode(db.execute('SELECT * FROM r5_items WHERE id=?', (r['id'],)).fetchone())

    def recover_running(self):
        with self.connect() as db: db.execute("UPDATE r5_items SET state='queued' WHERE state='running'")

    def release(self, item_id):
        """recover_running for one row whose parallel worker is gone; caller holds supervisor.lock."""
        with self.connect() as db:
            return db.execute("UPDATE r5_items SET state='queued' WHERE id=? AND state='running'",(item_id,)).rowcount

    def counts(self):
        with self.connect() as db: return dict(db.execute('SELECT state,count(*) FROM r5_items GROUP BY state'))

    def for_signature(self, signature, state, incident_id=None):
        with self.connect() as db:
            db.execute("UPDATE r5_items SET state=?,retry_at=NULL WHERE signature=? AND state IN ('parked','held')"+
                       (' AND incident_id=?' if incident_id else ''),
                       [state,signature]+([incident_id] if incident_id else []))

    owner = 'r5'

    def requeue(self,item_id):
        with file_lock(self.data/'state/supervisor.lock'):
            row=self.get(item_id)
            if not row: raise ValueError('Unknown R5 item id')
            if row['state'] not in ('held_config','held','failed_infra','waiting_data'):
                raise ValueError('Only held/failed/waiting R5 items can be requeued')
            self.update(item_id,'waiting_data',retry_at=time.time(),config_message=None)
        return self.get(item_id)

    def end_if_complete(self, oid):
        with self.connect() as db:
            pending = db.execute("SELECT count(*) FROM r5_items WHERE orcus_id=? AND finality!='FINAL' AND COALESCE(outcome,'') NOT IN ('merged','not_applicable')", (oid,)).fetchone()[0]
            if not pending:
                db.execute("UPDATE r5_events SET status='ENDED' WHERE orcus_id=? AND status='ACTIVE'", (oid,))

    def backlog(self):
        return sum(plan_cost(r['plan']) for r in self.items() if r['state']!='done')


def separation(ra1, dec1, ra2, dec2):
    a,b,c,d = map(math.radians,(ra1,dec1,ra2,dec2))
    return math.degrees(2*math.asin(min(1.,math.sqrt(math.sin((d-b)/2)**2+math.cos(b)*math.cos(d)*math.sin((c-a)/2)**2))))
