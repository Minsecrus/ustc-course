"""Shared helpers for executing a group plan.

- load_plan(group) / unit_dir(unit) paths
- stage_raw(group): copy every raw original into courses/<course>/raw/<name>/... per plan
- status(group): which units have a tex/pdf in place and pass lint
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))

COURSES_DIR = ROOT / 'courses'


def load_inputs(group):
    inp = json.load(open(ROOT / f'.handoff/plan_in/{group}.json', encoding='utf-8'))
    return {r['id']: r for r in inp}


def load_plan(group):
    return json.load(open(ROOT / f'.handoff/plans/{group}.json', encoding='utf-8'))


def course_dir(slug):
    return COURSES_DIR / slug


def tex_path(u):
    return course_dir(u['course']) / 'latex' / u['name'] / f"{u['name']}.tex"


def pdf_path(u):
    return course_dir(u['course']) / 'pdf' / f"{u['name']}.pdf"


def raw_dir(u):
    return course_dir(u['course']) / 'raw'


def safe_ext(p: str):
    e = Path(p).suffix.lower()
    return e if e else '.bin'


def raw_target_names(u, recs):
    """Return list of (src_abs, target_name) for the raw originals of unit u (excluding collections)."""
    ids = []
    for s in u.get('sources', []):
        if s['id'] not in ids:
            ids.append(s['id'])
    for r in u.get('raw', []):
        if r not in ids:
            ids.append(r)
    return ids


def stage_raw(group, only=None):
    """Copy raw originals into courses/<course>/raw/. If `only` is a set of (course, name), restrict to those units."""
    plan = load_plan(group)
    recs = load_inputs(group)
    coll = {c['id']: c['raw_name'] for c in plan.get('collections', [])}
    units = [u for u in plan['units'] if only is None or (u['course'], u['name']) in only]
    coll_course = {}
    for u in units:
        for s in u.get('sources', []):
            if s['id'] in coll:
                coll_course.setdefault(s['id'], u['course'])
    written = []
    # collections (only those referenced by included units)
    for cid, course in coll_course.items():
        r = recs[cid]
        if r['src'] == 'download':
            continue
        dst = course_dir(course) / 'raw' / coll[cid]
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(r['abs'], dst)
        written.append(str(dst))
    for u in units:
        ids = raw_target_names(u, recs)
        ids = [i for i in ids if i not in coll and recs[i]['src'] != 'download']
        if not ids:
            continue
        multi = len(ids) > 1
        rd = raw_dir(u)
        rd.mkdir(parents=True, exist_ok=True)
        for k, i in enumerate(ids, 1):
            r = recs[i]
            ext = safe_ext(r['abs'])
            name = f"{u['name']}{('-' + str(k)) if multi else ''}{ext}"
            dst = rd / name
            if not dst.exists():
                shutil.copy2(r['abs'], dst)
            written.append(str(dst))
    return written


if __name__ == '__main__':
    cmd, g = sys.argv[1], sys.argv[2]
    if cmd == 'stage_raw':
        w = stage_raw(g)
        print(len(w), 'raw files staged')
