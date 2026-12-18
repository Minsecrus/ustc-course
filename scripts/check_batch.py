"""Check the deliverables of a batch (or a group / everything).

Usage: python scripts/check_batch.py B012 [--compile]
       python scripts/check_batch.py --group G05-complex
       python scripts/check_batch.py --all
For each unit: tex + pdf exist, lint passes, pdf newer than tex, raw staged. Prints a JSON summary.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from lint_unit import lint  # noqa: E402
from plan_exec import tex_path, pdf_path, raw_dir  # noqa: E402


def units_for(sel):
    plans = {pf.stem: json.load(open(pf, encoding='utf-8')) for pf in (ROOT / '.handoff/plans').glob('*.json')}
    if (ROOT / f'.handoff/batches/{sel}.json').exists():
        b = json.load(open(ROOT / f'.handoff/batches/{sel}.json', encoding='utf-8'))
        want = {(u['course'], u['name']) for u in b['units']}
        plan = plans[b['group']]
        return [u for u in plan['units'] if (u['course'], u['name']) in want]
    if sel == '--all':
        return [u for p in plans.values() for u in p['units']]
    return plans[sel]['units']


def main():
    args = sys.argv[1:]
    do_c = '--compile' in args
    args = [a for a in args if a != '--compile']
    sel = args[1] if args[0] == '--group' else args[0]
    us = units_for(sel)
    out = []
    for u in us:
        tp, pp = tex_path(u), pdf_path(u)
        r = {'unit': f"{u['course']}/{u['name']}", 'action': u['action'], 'problems': []}
        if u['action'] == 'raw-only':
            rd = raw_dir(u)
            if not list(rd.glob(f"{u['name']}*")):
                r['problems'].append('raw-only unit has no raw file')
        else:
            li = lint(tp, do_c)
            r['problems'] += li['problems']
            r['warnings'] = li['warnings']
            outs = [pp]
            if li.get('has_answers'):
                outs += [pp.with_name(pp.stem + '-answers.pdf'), pp.with_name(pp.stem + '-with-answers.pdf')]
            if u.get('has_answers') and not li.get('has_answers'):
                r['problems'].append('plan says has_answers=true but tex has no examans/\\ExamHasAnswerstrue')
            for o in outs:
                if not o.exists():
                    r['problems'].append(f'missing output {o.name} (run build_unit.py)')
                elif tp.exists() and o.stat().st_mtime + 1 < tp.stat().st_mtime:
                    r['problems'].append(f'{o.name} older than tex (rebuild)')
        r['ok'] = not r['problems']
        out.append(r)
    bad = [r for r in out if not r['ok']]
    print(json.dumps({'units': len(out), 'ok': len(out) - len(bad), 'bad': bad}, ensure_ascii=False, indent=1))
    sys.exit(0 if not bad else 1)


if __name__ == '__main__':
    main()
