"""Finalize: from all executed plans, write courses/<disc>/<course>/meta.json and a global manifest.

Usage: python scripts/finalize_courses.py
- Verifies each unit's tex/pdf exist; raw-only units need raw files.
- Removes duplicate built PDFs and preview renders inside latex/<name>/.
- Writes .handoff/manifest.json (every unit + every source record mapping) used by the audit.
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from course_map import COURSES, DISCIPLINES  # noqa: E402
from plan_exec import load_inputs, load_plan, tex_path, pdf_path, raw_dir, course_dir  # noqa: E402

PLANS = ROOT / '.handoff/plans'


def sort_key(name):
    m = re.match(r'cmc-(\d+)', name)
    if m:
        return (1, int(m.group(1)), name)
    m = re.match(r'(\d{4})', name)
    if m:
        return (1, int(m.group(1)), name)
    return (0, 0, name)


def main():
    from lint_unit import lint
    from plan_exec import stage_raw
    courses = {}
    manifest = {'units': [], 'records': {}, 'pending_units': []}
    problems = []
    for pf in sorted(PLANS.glob('*.json')):
        g = pf.stem
        plan = load_plan(g)
        recs = load_inputs(g)
        coll = {c['id']: c['raw_name'] for c in plan.get('collections', [])}
        finished = set()
        for u in plan['units']:
            tp, pp = tex_path(u), pdf_path(u)
            if u['action'] != 'raw-only' and tp.exists() and pp.exists() and lint(tp)['ok']:
                finished.add((u['course'], u['name']))
            elif u['action'] != 'raw-only':
                manifest['pending_units'].append({'group': g, 'course': u['course'], 'name': u['name']})
        stage_raw(g, only=finished)
        for u in plan['units']:
            if (u['course'], u['name']) not in finished:
                continue
            slug = u['course']
            tp, pp = tex_path(u), pdf_path(u)
            rd = raw_dir(u)
            raws = sorted(p for p in rd.glob(f"{u['name']}.*")) + sorted(p for p in rd.glob(f"{u['name']}-[0-9]*.*"))
            raws = [p for p in raws if re.fullmatch(re.escape(u['name']) + r'(-\d+)?\.[A-Za-z0-9]+', p.name)]
            coll_raw = []
            for s in u.get('sources', []):
                if s['id'] in coll:
                    cp = None
                    for cand in course_dir(slug).parent.parent.glob(f"*/*/raw/{coll[s['id']]}"):
                        cp = cand
                    if cp:
                        coll_raw.append({'file': cp.relative_to(ROOT).as_posix(), 'pages': s.get('pages', 'all')})
            has_tex = tp.exists()
            has_pdf = pp.exists()
            ans = False
            if has_tex:
                from build_unit import has_answers as _ha
                ans = _ha(tp.read_text(encoding='utf-8', errors='replace'))
            pdf_ans = pp.with_name(pp.stem + '-answers.pdf')
            pdf_full = pp.with_name(pp.stem + '-with-answers.pdf')
            if ans and not (pdf_ans.exists() and pdf_full.exists()):
                problems.append(f'{slug}/{u["name"]}: has answers but answer PDFs missing')
            if u.get('has_answers') and has_tex and not ans:
                problems.append(f'{slug}/{u["name"]}: plan has_answers=true but tex has no answers')
            if u['action'] != 'raw-only' and not (has_tex and has_pdf):
                problems.append(f'{slug}/{u["name"]}: tex={has_tex} pdf={has_pdf}')
            if u['action'] == 'raw-only' and not raws:
                problems.append(f'{slug}/{u["name"]}: raw-only but no raw file')
            # cleanup intermediates that duplicate deliverables (keep only .tex + figure assets)
            ld = tp.parent
            if ld.exists():
                for x in ld.glob('compiled_preview_*'):
                    shutil.rmtree(x, ignore_errors=True)
                for pat in ('*.pdf', '*.cut', '*.log', '*.aux', '*.out', '*.toc', '*.part', '*.synctex.gz', '*.xdv'):
                    for x in ld.glob(pat):
                        x.unlink()
            entry = {
                'name': u['name'], 'title': u['title'], 'action': u['action'], 'has_answers': ans,
                'tex': tp.relative_to(ROOT).as_posix() if has_tex else None,
                'pdf': pp.relative_to(ROOT).as_posix() if has_pdf else None,
                'pdf_answers': pdf_ans.relative_to(ROOT).as_posix() if ans and pdf_ans.exists() else None,
                'pdf_with_answers': pdf_full.relative_to(ROOT).as_posix() if ans and pdf_full.exists() else None,
                'raw': [p.relative_to(ROOT).as_posix() for p in raws],
                'collection_raw': coll_raw,
                'sources': [recs[s['id']]['path'] for s in u.get('sources', [])],
                'notes': u.get('notes', '') if u['action'] == 'raw-only' else '',
            }
            courses.setdefault(slug, []).append(entry)
            manifest['units'].append({'group': g, 'course': slug, **entry,
                                      'source_ids': [s['id'] for s in u.get('sources', [])],
                                      'raw_ids': list(u.get('raw', []))})
            for s in u.get('sources', []):
                manifest['records'].setdefault(s['id'], []).append({'use': 'source', 'unit': f'{slug}/{u["name"]}'})
            for r in u.get('raw', []):
                manifest['records'].setdefault(r, []).append({'use': 'raw', 'unit': f'{slug}/{u["name"]}'})
        for d in plan.get('drops', []):
            manifest['records'].setdefault(d['id'], []).append({'use': 'drop', 'category': d['category'],
                                                                'reason': d['reason'], 'dup_of': d.get('dup_of', '')})
    for slug, units in courses.items():
        title, group, order = COURSES[slug]
        disc = slug.split('/')[0]
        units.sort(key=lambda e: sort_key(e['name']), reverse=True)
        meta = {
            'slug': slug, 'title': title, 'discipline': disc, 'discipline_title': DISCIPLINES[disc][0],
            'group': group, 'group_order': order, 'units': units,
        }
        cd = course_dir(slug)
        cd.mkdir(parents=True, exist_ok=True)
        (cd / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (ROOT / '.handoff/manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'courses={len(courses)} units={len(manifest["units"])} problems={len(problems)}')
    for p in problems:
        print('  -', p)


if __name__ == '__main__':
    main()
