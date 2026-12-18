"""Build a master inventory of every source file across all four sources.

Output: .handoff/inventory.json (list of records) + .handoff/inventory_summary.txt
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from course_map import map_dir  # noqa: E402

DOWNLOAD = Path(r'D:\Download\数学分析试卷-现行版-LaTeX与PDF')
SRC_TOPS = [
    ('mathsite', 'ustcmathexam_数学课程往年试卷'),
    ('physite', 'ustcphyexam_物理课程往年试卷'),
    ('orig', '数学类'), ('orig', '物理类'), ('orig', '计算机类'), ('orig', '政治类'),
    ('orig', '入学考&校规校纪'), ('orig', '其他'),
]
SKIP_NAMES = {'README_目录索引.md', 'Thumbs.db', '.DS_Store'}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def norm_text(s: str) -> str:
    return re.sub(r'\s+', '', s)


def pdf_info(p: Path):
    info = {'pages': 0, 'text_chars': 0, 'scan_pages': [], 'toc': [], 'status': 'TEXT', 'sample': ''}
    try:
        doc = pymupdf.open(p)
    except Exception as e:  # noqa
        info['status'] = 'CORRUPT'
        info['error'] = str(e)[:200]
        return info
    if doc.needs_pass:
        info['status'] = 'ENCRYPTED'
        info['pages'] = len(doc)
        return info
    info['pages'] = len(doc)
    sample_parts = []
    for i, pg in enumerate(doc):
        try:
            t = pg.get_text('text')
        except Exception:
            t = ''
        n = len(norm_text(t))
        info['text_chars'] += n
        if n < 40:
            try:
                has_img = bool(pg.get_images()) or bool(pg.get_drawings())
            except Exception:
                has_img = True
            if has_img:
                info['scan_pages'].append(i + 1)
        if len(''.join(sample_parts)) < 700:
            sample_parts.append(' '.join(t.split()))
    try:
        info['toc'] = [[lvl, title, page] for lvl, title, page in doc.get_toc()][:300]
    except Exception:
        info['toc'] = []
    doc.close()
    ns = len(info['scan_pages'])
    if info['pages'] == 0:
        info['status'] = 'CORRUPT'
    elif ns == info['pages']:
        info['status'] = 'SCAN_FULL'
    elif ns > 0:
        info['status'] = 'SCAN_MIXED'
    info['sample'] = ' '.join(sample_parts)[:700]
    return info


def load_existing_tex():
    """Map source rel path (posix) -> existing transcription .tex path."""
    mp = {}
    jobs = json.load(open(ROOT / '.handoff/latex_jobs.json', encoding='utf-8'))
    for j in jobs:
        rel = j['rel'].replace('\\', '/')
        if rel.startswith('zhangjy'):
            continue
        tf = Path(j['tex_file'])
        if not tf.exists():
            alt = Path(j['tex_dir']) / f"{tf.stem}_scan_pages.tex"
            if alt.exists():
                tf = alt
            else:
                continue
        mp[rel] = {'tex': str(tf), 'job': j['id'], 'mode': j['mode'], 'orig_status': j['orig_status'],
                   'out_pdf': j['out_pdf'] if Path(j['out_pdf']).exists() else None}
    # CMC new 5
    cmc = ROOT / '数学类/大学生数学竞赛/_latex_src'
    if cmc.exists():
        for d in cmc.iterdir():
            t = d / f'{d.name}.tex'
            if t.exists():
                rel = f'数学类/大学生数学竞赛/{d.name}_原卷.pdf'
                mp[rel] = {'tex': str(t), 'job': 'CMC', 'mode': 'full', 'orig_status': 'SCAN',
                           'out_pdf': str(ROOT / f'数学类/大学生数学竞赛/{d.name}_文字版.pdf')}
    return mp


def main():
    existing = load_existing_tex()
    recs = []
    idx = 0

    def add(rec):
        nonlocal idx
        idx += 1
        rec['id'] = f'S{idx:04d}'
        recs.append(rec)

    for group, top in SRC_TOPS:
        for dp, dn, fn in os.walk(ROOT / top):
            dn[:] = sorted(d for d in dn if d != '_latex_src' and not d.startswith('compiled_preview'))
            for f in sorted(fn):
                if f in SKIP_NAMES:
                    continue
                p = Path(dp) / f
                rel = p.relative_to(ROOT).as_posix()
                if f.endswith('_文字版.pdf'):
                    continue  # generated output of an existing transcription
                ext = p.suffix.lower()
                rec = {'group': group, 'rel': rel, 'abs': str(p), 'ext': ext, 'size': p.stat().st_size}
                rec['sha256'] = sha256(p)
                slug, mixed = map_dir(Path(rel).parent.as_posix())
                rec['course_guess'] = slug
                rec['course_mixed'] = mixed
                if ext == '.pdf':
                    rec.update(pdf_info(p))
                elif ext in ('.jpg', '.jpeg', '.png'):
                    rec['status'] = 'IMAGE'
                    rec['pages'] = 1
                elif ext in ('.doc', '.docx', '.pptx', '.xlsx', '.md', '.txt', '.html'):
                    rec['status'] = 'DOC'
                    rec['pages'] = 0
                    if ext in ('.md', '.txt', '.html'):
                        try:
                            rec['sample'] = ' '.join(p.read_text(encoding='utf-8', errors='replace').split())[:700]
                        except Exception:
                            pass
                elif ext == '.zip':
                    rec['status'] = 'ARCHIVE'
                    rec['pages'] = 0
                else:
                    rec['status'] = 'OTHER'
                    rec['pages'] = 0
                ex = existing.get(rel)
                if ex:
                    rec['existing_tex'] = ex['tex']
                    rec['existing_job'] = ex['job']
                    rec['existing_mode'] = ex['mode']
                    txt = Path(ex['tex']).read_text(encoding='utf-8', errors='replace')
                    rec['existing_unified'] = 'USTC 历年真题与课程笔记' in txt
                add(rec)

    # Download 150 tex (source of truth; paired compiled pdf)
    for tex in sorted((DOWNLOAD / 'LaTeX').rglob('*.tex')):
        relp = tex.relative_to(DOWNLOAD / 'LaTeX')
        verified, course = relp.parts[0], relp.parts[1]
        pdf = DOWNLOAD / 'PDF' / relp.with_suffix('.pdf')
        rec = {'group': 'download', 'rel': f'DOWNLOAD:{course}/{verified}/{tex.name}', 'abs': str(tex),
               'ext': '.tex', 'size': tex.stat().st_size, 'sha256': sha256(tex), 'status': 'TEX',
               'download_verified': verified, 'download_pdf': str(pdf) if pdf.exists() else None}
        slug, mixed = map_dir(f'DOWNLOAD:{course}')
        rec['course_guess'] = slug
        rec['course_mixed'] = False
        rec['existing_tex'] = str(tex)
        rec['existing_job'] = 'DOWNLOAD'
        rec['existing_unified'] = False
        if pdf.exists():
            pi = pdf_info(pdf)
            rec['pages'] = pi['pages']
            rec['sample'] = pi['sample']
        add(rec)

    # byte duplicates
    first = {}
    for r in recs:
        h = r['sha256']
        if h in first:
            r['byte_dup_of'] = first[h]
        else:
            first[h] = r['id']

    out = ROOT / '.handoff/inventory.json'
    out.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding='utf-8')

    from collections import Counter
    c = Counter((r['group'], r['status']) for r in recs)
    pages = Counter()
    for r in recs:
        if 'byte_dup_of' in r:
            continue
        key = (r['group'], 'has_tex' if r.get('existing_tex') else r['status'])
        pages[key] += r.get('pages', 0) or 0
    lines = [f'total records: {len(recs)}', f"byte dups: {sum(1 for r in recs if 'byte_dup_of' in r)}"]
    lines += [f'{k}: {v}' for k, v in sorted(c.items())]
    lines += ['--- pages (non-dup) ---'] + [f'{k}: {v}' for k, v in sorted(pages.items())]
    lines += ['--- unmapped course ---'] + [r['rel'] for r in recs if not r.get('course_guess')]
    (ROOT / '.handoff/inventory_summary.txt').write_text('\n'.join(lines), encoding='utf-8')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
