"""List exam units / source records that have NO text layer and are not yet transcribed.

Usage: python scripts/list_scan_pending.py [--json out.json]
Planned groups: units whose sources are all scans/photos and that have no base_tex and no finished .tex.
Unplanned groups: individual source records that are scans/photos.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def textish(r):
    st = r.get('status')
    if st in ('TEXT', 'DOC', 'TEX'):
        return True
    if st == 'SCAN_MIXED':
        sp = r.get('scan_pages')
        n = r.get('pages') or 1
        k = len(sp) if isinstance(sp, list) else n
        return k <= 0.2 * n
    return False


def main():
    planned, unplanned = [], []
    for pin in sorted((ROOT / '.handoff/plan_in').glob('*.json')):
        g = pin.stem
        inp = {r['id']: r for r in json.load(open(pin, encoding='utf-8'))}
        pf = ROOT / '.handoff/plans' / f'{g}.json'
        if pf.exists():
            plan = json.load(open(pf, encoding='utf-8'))
            for u in plan['units']:
                t = ROOT / 'courses' / u['course'] / 'latex' / u['name'] / f"{u['name']}.tex"
                if t.exists() or u.get('base_tex') or u['action'] == 'raw-only':
                    continue
                srcs = [inp[s['id']] for s in u.get('sources', []) if s['id'] in inp]
                if srcs and all(textish(r) for r in srcs):
                    continue
                planned.append({'group': g, 'course': u['course'], 'name': u['name'], 'title': u['title'],
                                'pages': u.get('transcribe_pages', 0),
                                'sources': [f"{r['status']}:{r['path']}" for r in srcs]})
        else:
            for r in inp.values():
                if r['status'] in ('ARCHIVE',) or textish(r) or r.get('existing_tex'):
                    continue
                unplanned.append({'group': g, 'id': r['id'], 'status': r['status'], 'pages': r.get('pages', 0),
                                  'path': r['path']})
    print(f'planned scan-only units: {len(planned)} ({sum(int(u["pages"] or 0) for u in planned)} pages)')
    for u in planned:
        print(f"  {u['group']:20} {u['course']}/{u['name']:28} p={u['pages']:<3} {u['sources']}")
    print(f'unplanned scan/photo records: {len(unplanned)} ({sum(int(r["pages"] or 0) for r in unplanned)} pages)')
    for r in unplanned:
        print(f"  {r['group']:20} {r['id']} {r['status']:10} p={r['pages']:<3} {r['path']}")
    if '--json' in sys.argv:
        out = Path(sys.argv[sys.argv.index('--json') + 1])
        out.write_text(json.dumps({'planned': planned, 'unplanned': unplanned}, ensure_ascii=False, indent=1),
                       encoding='utf-8')


if __name__ == '__main__':
    main()
