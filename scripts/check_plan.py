"""Validate a group plan: python scripts/check_plan.py <group>

Reads .handoff/plan_in/<group>.json and .handoff/plans/<group>.json. Prints problems; exit 1 if any.

Plan format (.handoff/plans/<group>.json):
{
  "group": "G05-complex",
  "units": [
    {
      "name": "2019-fall-final-b",                 # kebab-case ascii, unique within course
      "course": "math/complex-functions",          # slug from scripts/course_map.py COURSES
      "title": "2019 年秋季学期复变函数（B）期末试卷",   # BASE title; never contains 参考解答/答案
      "has_answers": true,                         # true if ANY source provides answers/solutions for this sitting
      "action": "normalize" | "transcribe" | "normalize+transcribe" | "raw-only",
      "base_tex": "<abs path of existing .tex to start from, or empty>",
      "base_tex_scope": "full | only exam X inside multi-exam tex (how to locate) | questions only ...",
      "sources": [ {"id": "S1010", "pages": "all" | "3-7,9", "role": "questions|solutions|both"} ],
      "transcribe_pages": 3,                       # pages that need fresh transcription (0 for pure normalize)
      "raw": ["S1010", "S0502"],                   # source records whose ORIGINAL file is archived in raw/
      "notes": "..."
    }
  ],
  "collections": [ {"id": "S0502", "raw_name": "complex-functions-collection-2009-2021.pdf"} ],
  "drops": [ {"id": "S1016", "category": "nonexam|semantic-dup|archive-extracted|empty|derived", "reason": "...", "dup_of": "<course>/<name> (for semantic-dup)"} ]
}
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from course_map import COURSES  # noqa: E402

NAME_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
ACTIONS = {'normalize', 'transcribe', 'normalize+transcribe', 'raw-only'}
DROP_CATS = {'nonexam', 'semantic-dup', 'archive-extracted', 'empty', 'derived'}


def parse_pages(spec, n):
    if spec in (None, '', 'all'):
        return list(range(1, max(n, 1) + 1))
    out = []
    for part in str(spec).split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-', 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def main():
    g = sys.argv[1]
    inp = json.load(open(ROOT / f'.handoff/plan_in/{g}.json', encoding='utf-8'))
    plan_p = ROOT / f'.handoff/plans/{g}.json'
    if not plan_p.exists():
        print('plan file missing:', plan_p)
        sys.exit(1)
    try:
        plan = json.load(open(plan_p, encoding='utf-8'))
    except Exception as e:  # noqa
        print('invalid JSON:', e)
        sys.exit(1)
    recs = {r['id']: r for r in inp}
    probs = []
    used = Counter()
    raw_used = Counter()
    names = Counter()
    units = plan.get('units', [])
    for u in units:
        tag = f"[{u.get('course')}/{u.get('name')}]"
        for k in ('name', 'course', 'title', 'action', 'sources', 'raw'):
            if k not in u:
                probs.append(f'{tag} missing key {k}')
        if not NAME_RE.match(u.get('name', '')):
            probs.append(f'{tag} bad name')
        if u.get('course') not in COURSES:
            probs.append(f'{tag} unknown course slug')
        if u.get('action') not in ACTIONS:
            probs.append(f'{tag} bad action {u.get("action")}')
        names[(u.get('course'), u.get('name'))] += 1
        bt = u.get('base_tex') or ''
        if u.get('action') in ('normalize', 'normalize+transcribe') and not bt:
            probs.append(f'{tag} action needs base_tex')
        if bt and not Path(bt).exists():
            probs.append(f'{tag} base_tex not found: {bt}')
        if u.get('action') in ('transcribe', 'normalize+transcribe') and not u.get('transcribe_pages'):
            probs.append(f'{tag} transcribe action but transcribe_pages=0')
        if not u.get('title') or re.search(r'姓名|学号|文字版|LaTeX|参考解答|答案|解答', u.get('title', '')):
            probs.append(f'{tag} bad/missing title (base title only; no 参考解答/答案 suffix)')
        if not isinstance(u.get('has_answers'), bool):
            probs.append(f'{tag} has_answers must be true/false')
        for s in u.get('sources', []):
            sid = s.get('id')
            if sid not in recs:
                probs.append(f'{tag} unknown source id {sid}')
                continue
            used[sid] += 1
            n = recs[sid].get('pages') or 1
            try:
                pg = parse_pages(s.get('pages', 'all'), n)
                if pg and (min(pg) < 1 or max(pg) > max(n, 1)):
                    probs.append(f'{tag} {sid} pages {s.get("pages")} out of range 1..{n}')
            except Exception:
                probs.append(f'{tag} {sid} bad pages spec {s.get("pages")}')
        for rid in u.get('raw', []):
            if rid not in recs:
                probs.append(f'{tag} unknown raw id {rid}')
            raw_used[rid] += 1
    for k, v in names.items():
        if v > 1:
            probs.append(f'duplicate unit name {k}')
    coll = {c['id']: c.get('raw_name', '') for c in plan.get('collections', [])}
    for rid, cnt in raw_used.items():
        if cnt > 1 and rid not in coll:
            probs.append(f'{rid} is raw for {cnt} units -> must be listed in "collections" with raw_name')
    for cid, rn in coll.items():
        if not re.match(r'^[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+$', rn or ''):
            probs.append(f'collection {cid} bad raw_name {rn!r}')
    dropped = Counter()
    for d in plan.get('drops', []):
        did = d.get('id')
        if did not in recs:
            probs.append(f'drop unknown id {did}')
            continue
        dropped[did] += 1
        if d.get('category') not in DROP_CATS:
            probs.append(f'drop {did} bad category {d.get("category")}')
        if not d.get('reason'):
            probs.append(f'drop {did} missing reason')
        if did in used or did in raw_used:
            probs.append(f'{did} is both dropped and used by a unit')
    for rid in recs:
        if rid not in used and rid not in raw_used and rid not in dropped:
            probs.append(f'UNCOVERED record {rid}: {recs[rid]["path"]}')
    tp = sum(int(u.get('transcribe_pages') or 0) for u in units)
    acts = Counter(u.get('action') for u in units)
    print(f'{g}: units={len(units)} actions={dict(acts)} transcribe_pages={tp} drops={len(plan.get("drops", []))}')
    if probs:
        print(f'{len(probs)} PROBLEMS:')
        for p in probs:
            print('  -', p)
        sys.exit(1)
    print('OK')


if __name__ == '__main__':
    main()
