"""Render selected pages of a PDF/image source to JPGs and dump the text layer.

Usage:
  python scripts/render_pages.py <source> <out_dir> [--pages 1-3,5] [--dpi 110] [--text]

- <source> may be a .pdf or an image (.jpg/.png); images are copied/resized.
- Prints JSON: {"pages": N, "images": [...], "text_file": "..."}
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)


def parse_pages(spec: str, n: int):
    if not spec:
        return list(range(1, n + 1))
    out = []
    for part in spec.split(','):
        part = part.strip()
        if not part:
            continue
        if '-' in part:
            a, b = part.split('-', 1)
            a = int(a) if a else 1
            b = int(b) if b else n
            out.extend(range(a, b + 1))
        else:
            out.append(int(part))
    return [p for p in out if 1 <= p <= n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source')
    ap.add_argument('out_dir')
    ap.add_argument('--pages', default='')
    ap.add_argument('--dpi', type=int, default=110)
    ap.add_argument('--text', action='store_true', help='also dump text layer to text.txt')
    ap.add_argument('--prefix', default='page')
    a = ap.parse_args()

    src = Path(a.source)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    res = {'source': str(src), 'images': []}

    if src.suffix.lower() in ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp'):
        from PIL import Image
        im = Image.open(src)
        im = im.convert('RGB')
        max_side = 1800
        if max(im.size) > max_side:
            r = max_side / max(im.size)
            im = im.resize((int(im.size[0] * r), int(im.size[1] * r)))
        p = out / f'{a.prefix}_001.jpg'
        im.save(p, quality=85)
        res['pages'] = 1
        res['images'].append(str(p))
        print(json.dumps(res, ensure_ascii=False))
        return

    doc = pymupdf.open(src)
    n = len(doc)
    res['pages'] = n
    pages = parse_pages(a.pages, n)
    texts = []
    for p in pages:
        pg = doc[p - 1]
        mat = pymupdf.Matrix(a.dpi / 72.0, a.dpi / 72.0)
        pix = pg.get_pixmap(matrix=mat, alpha=False)
        ip = out / f'{a.prefix}_{p:03d}.jpg'
        pix.save(str(ip), jpg_quality=82)
        res['images'].append(str(ip))
        if a.text:
            texts.append(f'===== PAGE {p} =====\n' + pg.get_text('text'))
    if a.text:
        tp = out / f'{a.prefix}_text.txt'
        tp.write_text('\n'.join(texts), encoding='utf-8')
        res['text_file'] = str(tp)
    doc.close()
    print(json.dumps(res, ensure_ascii=False))


if __name__ == '__main__':
    main()
