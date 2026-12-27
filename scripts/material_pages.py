"""Render non-exam LaTeX using the same HTML, TikZ and KaTeX pipeline as exams."""
import json
import re
import shutil
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

from build_materials import ROOT, KINDS
from tex_to_html import convert_tex_to_page
from tex_to_md import read_balanced_braces

THEOREMS = dict(theorem='定理', definition='定义', proposition='命题', lemma='引理',
                corollary='推论', example='例', remark='注', exercise='习题')
ENVS = '|'.join(THEOREMS)
DOCS = ROOT / 'docs'


def web_theorems(body):
    """Mirror the shared amsthm section counter, including references inside math."""
    section = number = 0
    labels = {}

    def heading(m):
        nonlocal section, number
        if m['start'] or m['section']:
            section = int(m['start']) if m['start'] else section + 1
            number = 0
            return m[0]
        number += 1
        title = THEOREMS[m['env']]
        if m['label']:
            labels[m['label']] = f'{section}.{number}'
            title += ' ' + labels[m['label']]
        if m['title']:
            title += f"（{m['title']}）"
        return '\n\n\\textbf{' + title + '}\\quad '

    body = re.sub(r'\\setcounter\{section\}\{(?P<start>\d+)\}|(?P<section>\\section\{)|'
                  r'\\begin\{(?P<env>' + ENVS + r')\}(?:\[(?P<title>[^\]\n]*)\])?'
                  r'(?:\s*\\label\{(?P<label>[^{}]+)\})?', heading, body)
    body = re.sub(r'\\end\{(?:' + ENVS + r')\}', '\n\n', body)
    return re.sub(r'\\ref\{([^{}]+)\}', lambda m: labels[m[1]], body)


def web_source(source):
    """Preserve annotation text which Pandoc would drop with its TeX layout boxes."""
    pre, body = source.split(r'\begin{document}', 1)
    body = web_theorems(body)
    # A diagram is already rendered as SVG. KaTeX would replace its node with empty text.
    body = re.sub(r'\\\[\s*(\\begin\{tikzcd\}.*?\\end\{tikzcd\})\s*\\\]',
                  r'\n\n\1\n\n', body, flags=re.S)
    body = re.sub(r'\\textcolor\{blue!65!black\}\{([^{}]*)\}', r'\1', body)
    body = re.sub(r'\\providecommand\{\\(?:pdecircled|circnum|cirnum)\}[^\n]*', '', body)

    def circ(m):
        return chr(9311 + int(m[1]))

    body = re.sub(r'\\(?:pdecircled|circnum|cirnum)\{(\d+)\}', circ, body)
    body = re.sub(r'\\tikz\[baseline=.*?\]\{\\node\[[^\]]+\] \(c\) \{(\d+)\};\}', circ, body)
    body = re.sub(r'\\textcircled\{\\raisebox\{[^}]+\}\{\\scriptsize (\d+)\}\}', circ, body)
    body = body.replace(r'($\arabic*^\circ$)', r'(\arabic*°)')
    body = body.replace(r'\tag*{\ensuremath{\square}}', r'\tag*{□}')
    body = body.replace(r'\phantom{\fbox{\textbf{Warning:}}}', '')
    body = re.sub(r'\\fbox\{(\\textbf\{[^{}]+\})\}', r'\1', body)
    body = re.sub(r'\\fcolorbox\{black!25\}\{black!3\}\{\\parbox\{[^{}\n]+\}\{%\s*([^\n]+?)\}\}',
                  r'\n\n\1\n\n', body)
    # Place the linked footnote immediately after a display or table, marking the cited cell.
    body = body.replace(r'\footnotemark', '※').replace(r'\footnotetext{', r' \footnote{※ ')
    while r'\cancelto{0}{' in body:
        start = body.index(r'\cancelto{0}{')
        inner, end = read_balanced_braces(body, start + len(r'\cancelto{0}'))
        body = body[:start] + r'\overset{0}{\cancel{' + inner + '}}' + body[end:]
    return pre + r'\begin{document}' + body


def web_markdown(md):
    md = md.replace('---\n', '---\npageClass: material-page\n', 1)

    def safe_math(m):
        if '<img ' in m[0]:
            raise ValueError('An image inside a math span would be lost during KaTeX rendering')
        t = m[0].replace('※', r'{}^{\ast}').replace(r'\tag*{□}', r'\tag*{$\square$}')
        return re.sub('[①-⑳]', lambda q: r'\textcircled{' + str(ord(q[0]) - 9311) + '}', t)

    md = re.sub(r'<span class="tex-math[^"]*">.*?</span>', safe_math, md, flags=re.S)
    md = re.sub(r'(<li id="fn[^"]*"[^>]*>\s*<p>)※ ', r'\1', md)
    md = re.sub(r'(<h[23][^>]*>|^#{2,3} )§(\d+(?:\.\d+)?)(?![\d.])', r'\1§\2　', md, flags=re.M)
    # PDF hyperlinks target the project site. HTML links also work on a custom base.
    md = md.replace('href="https://minsecrus.github.io/ustc-course/', 'href="../')
    return re.sub(r'[ \t]+$', '', md, flags=re.M)


def order_key(row):
    # Keep notes and exercises for a chapter next to each other.
    slug = row['slug']
    chapter = re.fullmatch(r'evans-(\d+)(-exercises)?', slug)
    if chapter:
        return (1, int(chapter[1]), bool(chapter[2]))
    return (KINDS.index(row['kind']), int('final' in slug), slug)


def group_materials(entries):
    groups = defaultdict(list)
    for row in entries.values():
        for course in row['courses']:
            groups[course].append(row)
    return {course: sorted(rows, key=order_key) for course, rows in groups.items()}


def generate_materials(entries, courses, download_links, jobs):
    """Render in a staging directory, so failed conversions leave the current site intact."""
    catalog, sidebar = [], []
    groups = defaultdict(list)
    for row in entries.values():
        groups[next(iter(row['courses']), '')].append(row)
    course_names = {**courses, '': '选课与学习'}
    for course in course_names:
        if course not in groups:
            continue
        items = []
        for row in sorted(groups[course], key=order_key):
            link = '/materials/' + row['slug']
            items.append({'text': row['title'], 'link': link})
            catalog.append(dict(title=row['title'], link=link, kind=row['kind'], summary=row['summary'],
                                group=course_names[course], courses=[courses[c] for c in row['courses']]))
        sidebar.append(dict(text=course_names[course], collapsed=True, items=items))

    def render(row):
        slug = row['slug']
        links = ['[全部资料](/materials/)'] + [f'[{courses[c]}](/{c}/)' for c in row['courses']]
        related = []
        if slug.startswith('evans-'):
            related.append(slug.removesuffix('-exercises') if slug.endswith('-exercises') else slug + '-exercises')
        if slug in ('limit-theory', 'limit-exercises'):
            related.append('limit-exercises' if slug == 'limit-theory' else 'limit-theory')
        links += [f"[配套{entries[s]['kind']}](/materials/{s})" for s in related if s in entries]
        bar = '<div class="exam-links">\n\n' + ' · '.join(links + download_links(row)) + '\n\n</div>'
        bar += f"\n\n> **{row['kind']}**　{row['summary']} {row['credit']}"
        tex = stage / (slug + '.tex')
        tex.write_text(web_source(row['tex'].read_text(encoding='utf-8-sig')), encoding='utf-8')
        md, stats = convert_tex_to_page(tex, 'full', stage / 'assets', '/assets/materials',
                                        ROOT / '.handoff' / 'tikz_cache', row['title'], bar, slug)
        md = web_markdown(md)
        if stats['tikz_failed'] or 'tikz-missing' in md or '<div class="exam-body"' not in md:
            raise ValueError(f'{slug}: missing figure or body')
        (stage / 'pages' / (slug + '.md')).write_text(md, encoding='utf-8')
        return slug, stats

    with TemporaryDirectory() as tmp:
        stage = Path(tmp)
        (stage / 'pages').mkdir()
        (stage / 'assets').mkdir()
        with ThreadPoolExecutor(max_workers=min(6, jobs)) as pool:
            reports = dict(pool.map(render, entries.values()))
        cache = ROOT / '.handoff'
        cache.mkdir(exist_ok=True)
        (cache / 'material_conversion.json').write_text(json.dumps(reports, ensure_ascii=False, indent=1), encoding='utf-8')
        for folder, target, pattern in [('pages', DOCS / 'materials', '*.md'),
                                        ('assets', DOCS / 'public/assets/materials', '*.svg')]:
            target.mkdir(parents=True, exist_ok=True)
            for old in target.glob(pattern):
                if old.name != 'index.md' and not (stage / folder / old.name).exists():
                    old.unlink()
            for src in (stage / folder).glob(pattern):
                shutil.copyfile(src, target / src.name)
    (DOCS / '.vitepress/materials.generated.json').write_text(
        json.dumps(catalog, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return sidebar, sum(r['tikz_rendered'] for r in reports.values())
