"""Check the non-exam catalog, PDF outputs, internal links and course associations."""
import json
import re
from collections import Counter
from urllib.parse import urljoin, urlsplit

import pymupdf

from build_materials import ROOT, MATERIALS, load_materials

DOCS = ROOT / 'docs'


def read(path):
    return path.read_text(encoding='utf-8-sig')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    courses = {p.parent.relative_to(ROOT / 'courses').as_posix(): json.loads(read(p))
               for p in (ROOT / 'courses').glob('*/*/meta.json')}
    rows = load_materials(courses)
    catalog = json.loads(read(DOCS / '.vitepress/materials.generated.json'))
    stats = json.loads(read(DOCS / '.vitepress/stats.json'))
    pages = {p.stem for p in (DOCS / 'materials').glob('*.md')} - {'index'}
    require(pages == rows.keys(), f'Unlisted or missing pages: {pages ^ rows.keys()}')
    require(set(MATERIALS.glob('*/*.tex')) == {r['tex'] for r in rows.values()}, 'Unlisted LaTeX sources')
    require(set(MATERIALS.glob('*/pdf/*.pdf')) == {r['pdf'] for r in rows.values()}, 'Unlisted PDFs')
    require(len(rows) == len(catalog) == stats['materials'], 'Catalog count mismatch')
    require({r['link'] for r in catalog} == {'/materials/' + slug for slug in rows}, 'Catalog link mismatch')
    require(stats['units'] == sum(len(c['units']) for c in courses.values()), 'Exam count mismatch')
    associations = {c for row in rows.values() for c in row['courses']}
    require(stats['material_courses'] == len(associations), 'Course count mismatch')
    for course in courses:
        text = read(DOCS / course / 'index.md')
        linked = re.findall(r'\]\(/materials/([a-z0-9-]+)\)', text)
        expected = sorted(s for s, row in rows.items() if course in row['courses'])
        require(sorted(linked) == expected, f'{course}: course links disagree with manifests')
    figures, pdf_pages, formulas = set(), 0, 0
    for slug, row in rows.items():
        md = read(DOCS / 'materials' / (slug + '.md'))
        require(f"# {row['title']}\n" in md and row['credit'] in md, f'{slug}: stale title or credit')
        require('tikz-missing' not in md and '<div class="exam-body"' in md, f'{slug}: incomplete body')
        for key in ('pdf', 'tex'):
            path = row[key].relative_to(ROOT).as_posix()
            require('/' + path + ')' in md, f'{slug}: missing {key} download')
        for course in row['courses']:
            require(f'](/{course}/)' in md, f'{slug}: missing course backlink')
        header = md.split('<div class="exam-body"', 1)[0]
        for href in re.findall(r'href="([^"]+)"', md) + re.findall(r'\]\(([^)]+)\)', header):
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = urljoin('/materials/' + slug, url.path).lstrip('/')
            page = DOCS / (target + ('index.md' if target.endswith('/') else '.md'))
            require(page.is_file(), f'{slug}: invalid internal link {href}')
        for src in re.findall(r'<img [^>]*src="([^"]+)"', md):
            fig = DOCS / 'public' / src.lstrip('/')
            require(src.startswith('/assets/materials/') and fig.is_file(), f'{slug}: missing image {src}')
            figures.add(fig)
        formulas += md.count('class="tex-math')
        with pymupdf.open(row['pdf']) as doc:
            require(len(doc) and all(p.get_text().strip() for p in doc), f'{slug}: empty PDF or page')
            pdf_pages += len(doc)
    require(len(figures) == stats['material_figures'] and
            figures == set((DOCS / 'public/assets/materials').glob('*.svg')), 'Figure count mismatch')
    print(f'{len(rows)} materials, {len(associations)} courses, {pdf_pages} PDF pages, '
          f'{len(figures)} figures, {formulas} math spans')
    print(dict(Counter(r['kind'] for r in rows.values())))


if __name__ == '__main__':
    main()
