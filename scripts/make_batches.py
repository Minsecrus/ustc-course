"""Split a group's plan into execution batches for worker agents.

Usage: python scripts/make_batches.py [--max-pages 14] [--max-units 8]
Writes .handoff/batches.json: [{batch, group, units:[{course,name}], est_pages}]
Units with action normalize (no transcription) are cheap (weight 1.5 pages); transcription weight = transcribe_pages.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-pages', type=float, default=14)
    ap.add_argument('--max-units', type=int, default=5)
    ap.add_argument('--groups', default='')
    ap.add_argument('--only-pending', action='store_true', help='skip units whose .tex already exists')
    ap.add_argument('--prefix', default='', help='batch id prefix, e.g. S -> G14S-01 (avoid clobbering old batches)')
    ap.add_argument('--units-file', default='', help='JSON list of "course/name" keys; only these units are batched')
    a = ap.parse_args()
    batches = []
    want = set(a.groups.split(',')) if a.groups else None
    only_units = set(json.load(open(a.units_file, encoding='utf-8'))) if a.units_file else None
    for pf in sorted((ROOT / '.handoff/plans').glob('*.json')):
        g = pf.stem
        if want and g not in want:
            continue
        plan = json.load(open(pf, encoding='utf-8'))
        units = sorted(plan['units'], key=lambda u: (u['course'], u['name']))
        if only_units is not None:
            units = [u for u in units if f"{u['course']}/{u['name']}" in only_units]
        if a.only_pending:
            units = [u for u in units if u['action'] != 'raw-only' and not (
                ROOT / 'courses' / u['course'] / 'latex' / u['name'] / f"{u['name']}.tex").exists()]
        cur, w = [], 0.0
        for u in units:
            if u['action'] == 'raw-only':
                uw = 0.2
            else:
                uw = float(u.get('transcribe_pages') or 0) + 1.5
            if cur and (w + uw > a.max_pages or len(cur) >= a.max_units):
                batches.append({'group': g, 'units': cur, 'est_pages': round(w, 1)})
                cur, w = [], 0.0
            cur.append({'course': u['course'], 'name': u['name']})
            w += uw
        if cur:
            batches.append({'group': g, 'units': cur, 'est_pages': round(w, 1)})
    for g in sorted({b['group'] for b in batches}):
        k = 0
        for b in batches:
            if b['group'] == g:
                k += 1
                b['batch'] = f'{g.split("-")[0]}{a.prefix}-{k:02d}'
    # merge with batches of other groups already on disk (stable ids per group)
    merged = batches
    # per-batch spec files with resolved targets + source records
    bdir = ROOT / '.handoff/batches'
    bdir.mkdir(parents=True, exist_ok=True)
    plans = {pf.stem: json.load(open(pf, encoding='utf-8')) for pf in (ROOT / '.handoff/plans').glob('*.json')}
    for b in batches:
        plan = plans[b['group']]
        inp = {r['id']: r for r in json.load(open(ROOT / f".handoff/plan_in/{b['group']}.json", encoding='utf-8'))}
        coll = {c['id']: c['raw_name'] for c in plan.get('collections', [])}
        want = {(u['course'], u['name']) for u in b['units']}
        specs = []
        for u in plan['units']:
            if (u['course'], u['name']) not in want:
                continue
            cd = ROOT / 'courses' / u['course']
            spec = dict(u)
            spec['target_tex'] = str(cd / 'latex' / u['name'] / f"{u['name']}.tex")
            spec['target_pdf'] = str(cd / 'pdf' / f"{u['name']}.pdf")
            spec['workdir'] = str(ROOT / '.handoff/work' / u['course'].replace('/', '__') / u['name'])
            srcs = []
            for s in u.get('sources', []):
                r = inp[s['id']]
                rr = {k: r.get(k) for k in ('id', 'path', 'abs', 'status', 'pages', 'scan_pages', 'text_dump',
                                            'docsrc', 'existing_tex', 'existing_tex_note', 'download_status',
                                            'download_compiled_pdf') if r.get(k) is not None}
                rr['use_pages'] = s.get('pages', 'all')
                rr['role'] = s.get('role', 'both')
                if s['id'] in coll:
                    rr['collection'] = True
                srcs.append(rr)
            spec['sources_resolved'] = srcs
            spec['raw_resolved'] = [inp[r]['path'] for r in u.get('raw', []) if r in inp]
            specs.append(spec)
        (bdir / f"{b['batch']}.json").write_text(json.dumps({'batch': b['batch'], 'group': b['group'], 'units': specs},
                                                            ensure_ascii=False, indent=1), encoding='utf-8')
    # per-group index (no shared global file -> safe when several groups are batched concurrently)
    for g in sorted({b['group'] for b in batches}):
        (ROOT / f'.handoff/batches/_index_{g}.json').write_text(
            json.dumps([b for b in batches if b['group'] == g], ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(batches), 'batches;', sum(len(b['units']) for b in batches), 'units;',
          round(sum(b['est_pages'] for b in batches)), 'weighted pages')
    # Longest-first: workflows run with a concurrency cap and start batches in list order,
    # so the heaviest batches must start first or they become the tail that delays everything.
    order = sorted(batches, key=lambda b: -b['est_pages'])
    print('BATCH_IDS=' + ','.join(b['batch'] for b in order))


if __name__ == '__main__':
    main()
