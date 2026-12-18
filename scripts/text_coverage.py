"""Which exams currently lack ANY text version (searchable PDF / doc / tex)?

A source record "has text" if:
  - it is a TEXT pdf, DOC (word/md/html/txt), or download TEX; or
  - SCAN_MIXED with scanned pages <= 20% of pages; or
  - an earlier transcription exists (existing_tex with a compiled *_文字版.pdf); or
  - (planned groups) its unit is finished in courses/.
Reports per group: units/records lacking a text version.
"""
import glob
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from lint_unit import lint  # noqa: E402


def rec_has_text(r):
    st = r.get('status')
    if st in ('TEXT', 'DOC', 'TEX'):
        return True
    if st == 'SCAN_MIXED':
        sp = r.get('scan_pages')
        n = r.get('pages') or 1
        k = len(sp) if isinstance(sp, list) else n
        if k <= 0.2 * n:
            return True
    if r.get('existing_tex'):
        return True
    return False


def main():
    plans = {Path(p).stem: json.load(open(p, encoding='utf-8')) for p in glob.glob(str(ROOT / '.handoff/plans/*.json'))}
    total_missing = 0
    rows = []
    for pin in sorted(glob.glob(str(ROOT / '.handoff/plan_in/*.json'))):
        g = Path(pin).stem
        recs = {r['id']: r for r in json.load(open(pin, encoding='utf-8'))}
        missing = []
        if g in plans:
            for u in plans[g]['units']:
                t = ROOT / 'courses' / u['course'] / 'latex' / u['name'] / f"{u['name']}.tex"
                pdf = ROOT / 'courses' / u['course'] / 'pdf' / f"{u['name']}.pdf"
                if t.exists() and pdf.exists() and lint(t)['ok']:
                    continue
                srcs = [recs[s['id']] for s in u.get('sources', []) if s['id'] in recs]
                if u.get('base_tex'):
                    continue
                if srcs and all(rec_has_text(r) for r in srcs):
                    continue
                bad = [r for r in srcs if not rec_has_text(r)]
                missing.append(f"{u['course']}/{u['name']}  <- " + ', '.join(f"{r['status']}:{Path(r['path']).name}" for r in bad))
            n = len(plans[g]['units'])
            kind = 'units'
        else:
            for r in recs.values():
                if r.get('status') in ('ARCHIVE',):
                    continue
                if not rec_has_text(r):
                    missing.append(f"{r['status']}:{r['path']}")
            n = len(recs)
            kind = 'records (unplanned)'
        total_missing += len(missing)
        rows.append((g, len(missing), n, kind, missing))
    for g, m, n, kind, lst in rows:
        print(f'{g:22} 无文字版 {m:3} / {n} {kind}')
    print('TOTAL without any text version:', total_missing)
    out = ROOT / '.handoff/no_text_list.txt'
    with open(out, 'w', encoding='utf-8') as f:
        for g, m, n, kind, lst in rows:
            for x in lst:
                f.write(f'{g}\t{x}\n')
    print('list ->', out)


if __name__ == '__main__':
    main()
