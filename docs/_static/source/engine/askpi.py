"""Local approval queue. Search receipts are evidence, never inferred PI rulings."""
from datetime import datetime, timezone
from pathlib import Path
import re
from engine.pipeline_common import atomic_text, utcnow

PI_MEMORY = Path('/Users/salim/.claude/projects/-Users-salim-Desktop-Projects-LAT-Localization-Systematics/memory')


def search_records(repo, terms, memory=PI_MEMORY):
    """Return dated, line-addressed hits, newest first within each rung."""
    repo = Path(repo)
    rungs = [(1, [repo / 'skills', repo / 'notes']), (2, [Path(memory), repo / 'audits'])]
    hits = []
    for rung, roots in rungs:
        for root in roots:
            if not root.exists():
                continue
            for path in root.rglob('*.md'):
                if path.is_symlink() or path.stat().st_size > 2_000_000:
                    continue
                lines = path.read_text(errors='replace').splitlines()
                dates = re.findall(r'20\d\d-\d\d-\d\d', '\n'.join(lines[:40]) + path.name)
                date = max(dates) if dates else datetime.fromtimestamp(
                    path.stat().st_mtime, timezone.utc).date().isoformat() + ' (file mtime; ruling undated)'
                for number, line in enumerate(lines, 1):
                    if any(term.lower() in line.lower() for term in terms):
                        hits.append(dict(rung=rung, date=date, path=str(path), line=number, text=line))
    return sorted(hits, key=lambda h: (h['rung'], tuple(-ord(c) for c in h['date']), h['path'], h['line']))


def receipt(data, repo, incident, reason):
    incident_id = incident['id']
    hits = search_records(repo, ['auto approve', 'auto-approve', 'protected', 'held', 'autofix'])
    text = [f'# ASKPI_{incident_id}', '', f'Time: {utcnow()}',
            'Classification: PARTIALLY ANSWERED', '',
            'Question: What repair or disposition should be used for this held incident?',
            f'Incident: {incident_id}; signature: {incident["signature"]}',
            f'Hold reason: {reason}', '',
            'Settled part: automatic approval requires every verification check to pass. A failed check',
            'or protected-path change stays held. Approval cannot waive these mechanical checks.',
            'Scope: this incident only. No change to science settings or windows is proposed.', '',
            '## Search (read strong hits at their source before ruling)',
            'Rung 1: RubinLAT/skills/ and notes/. Rung 2: PI memory and audits/*/.',
            'Hits below are search evidence, not automatically treated as answers. Newest dated ruling wins;',
            'file-mtime ordering does not establish a ruling date. Do not infer rulings from silence.']
    for hit in hits[:40]:
        text.append(f'- Rung {hit["rung"]}, {hit["date"]}: {hit["path"]}:{hit["line"]}: {hit["text"]}')
    text += ['', '## Rung 3: proposed answer',
             'Keep this item held; correct the recorded verification failure in the isolated worktree,',
             'then run approve to repeat the supervisor checks. Reject if the repair would require a',
             'science-policy change. Evidence: the hold reason and incident verification logs.',
             'Falsifier: a candidate that passes the reproducer on base/patch, the complete suite,',
             'and the protected-path check. No claimed ruling authorizes a failing patch.', '',
             'Unanswered remainder: which concrete repair, if any, should replace the held candidate?',
             'After a PI ruling: record it verbatim in skills/ASK_PI.md with date, Why, How to apply,',
             'and add a test for any executable rule. CLI approval/rejection is a local disposition,',
             'not a new general science ruling. No Slack delivery is implemented.']
    path = Path(data) / 'askpi' / f'ASKPI_{incident_id}.md'
    atomic_text(path, '\n'.join(text) + '\n')
    return path
