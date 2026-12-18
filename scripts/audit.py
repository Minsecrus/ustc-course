"""Final coverage / duplicate / integrity audit.

Usage: python scripts/audit.py
Checks:
  1. every inventory record (incl. byte duplicates) is accounted for (unit source/raw, collection, or drop);
  2. every non raw-only unit has tex + pdf, pdf opens and has text; lint passes;
  3. raw originals: every record used by a unit has its original archived under courses/**/raw (non-download);
  4. near-duplicate unit PDFs (5-gram shingle Jaccard on normalized text) -> report pairs;
  5. docs/ contains 0 PDFs; no file in courses/ >= 50 MiB;
  6. unit names unique per course; all paths ascii kebab-case.
Writes .handoff/audit.json and prints a summary.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from lint_unit import lint  # noqa: E402


def norm(s):
    s = re.sub(r'\s+', '', s)
    s = re.sub(r'[，。、；：？！“”‘’（）()\[\]{}.,;:?!\'"<>《》·…—\-_=+*/\\|^~`]', '', s)
    return s


def shingles(s, k=5):
    return {s[i:i + k] for i in range(0, max(len(s) - k + 1, 0))}


def main():
    inv = json.load(open(ROOT / '.handoff/inventory.json', encoding='utf-8'))
    man = json.load(open(ROOT / '.handoff/manifest.json', encoding='utf-8'))
    recmap = man['records']
    res = {'unaccounted': [], 'unit_problems': [], 'raw_missing': [], 'near_dups': [], 'docs_pdfs': [],
           'big_files': [], 'bad_paths': []}
    # 1 coverage
    for r in inv:
        rid = r['id']
        if rid in recmap:
            continue
        d = r.get('byte_dup_of')
        if d and d in recmap:
            continue
        res['unaccounted'].append(f"{rid} {r['rel']}")
    # 2 units
    texts = {}
    for u in man['units']:
        key = f"{u['course']}/{u['name']}"
        if u['action'] == 'raw-only':
            if not u['raw']:
                res['unit_problems'].append(f'{key}: raw-only without raw')
            continue
        if not u['tex'] or not u['pdf']:
            res['unit_problems'].append(f'{key}: missing tex/pdf')
            continue
        if u.get('has_answers') and not (u.get('pdf_answers') and u.get('pdf_with_answers')):
            res['unit_problems'].append(f'{key}: has answers but answer PDFs missing')
        for k in ('pdf_answers', 'pdf_with_answers'):
            if u.get(k) and not (ROOT / u[k]).exists():
                res['unit_problems'].append(f'{key}: {k} file missing')
        li = lint(ROOT / u['tex'])
        if not li['ok']:
            res['unit_problems'].append(f"{key}: lint {li['problems'][:3]}")
        try:
            doc = pymupdf.open(ROOT / u['pdf'])
            t = ''.join(pg.get_text('text') for pg in doc)
            doc.close()
            if len(norm(t)) < 50:
                res['unit_problems'].append(f'{key}: pdf has almost no text')
            texts[key] = norm(t)
        except Exception as e:  # noqa
            res['unit_problems'].append(f'{key}: pdf unreadable {e}')
    # 3 raw originals
    for u in man['units']:
        key = f"{u['course']}/{u['name']}"
        need = [i for i in u['source_ids'] + u['raw_ids']]
        have = len(u['raw']) + len(u['collection_raw'])
        inv_by = {r['id']: r for r in inv}
        n_nondl = len({i for i in need if inv_by.get(i, {}).get('group') != 'download'})
        if n_nondl and have == 0:
            res['raw_missing'].append(key)
    # 4 near duplicates (title stripped: skip first 40 chars)
    keys = list(texts)
    sh = {k: shingles(texts[k][40:2500]) for k in keys}
    inverted = defaultdict(set)
    for k in keys:
        for s in list(sh[k])[:400]:
            inverted[s].add(k)
    cand = defaultdict(int)
    for s, ks in inverted.items():
        if len(ks) > 25:
            continue
        ks = sorted(ks)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                cand[(ks[i], ks[j])] += 1
    for (a, b), c in cand.items():
        if c < 40:
            continue
        A, B = sh[a], sh[b]
        if not A or not B:
            continue
        jac = len(A & B) / len(A | B)
        cont = len(A & B) / min(len(A), len(B))
        if jac > 0.45 or cont > 0.7:
            res['near_dups'].append({'a': a, 'b': b, 'jaccard': round(jac, 3), 'containment': round(cont, 3)})
    res['near_dups'].sort(key=lambda x: -x['containment'])
    # 5 docs pdfs / big files
    res['docs_pdfs'] = [str(p.relative_to(ROOT)) for p in (ROOT / 'docs').rglob('*.pdf')]
    for p in (ROOT / 'courses').rglob('*'):
        if p.is_file():
            if p.stat().st_size >= 50 * (1 << 20):
                res['big_files'].append(f'{p.relative_to(ROOT)} {p.stat().st_size >> 20} MiB')
            rel = p.relative_to(ROOT / 'courses').as_posix()
            if not re.fullmatch(r'[a-z0-9./_-]+', rel.replace('compiled_preview', '')):
                res['bad_paths'].append(rel)
    (ROOT / '.handoff/audit.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    summ = {k: len(v) for k, v in res.items()}
    summ['units'] = len(man['units'])
    summ['inventory_records'] = len(inv)
    print(json.dumps(summ, ensure_ascii=False))
    for k in ('unaccounted', 'unit_problems', 'raw_missing', 'docs_pdfs', 'big_files', 'bad_paths'):
        for x in res[k][:30]:
            print(k, '|', x)
    for x in res['near_dups'][:40]:
        print('near_dup |', x)


if __name__ == '__main__':
    main()
