"""Generate the VitePress site from courses/*/*/meta.json.

Usage: python scripts/generate_vitepress_docs.py [--repo Minsecrus/ustc-course] [--branch main] [--jobs 12] [--only <slug>]

Outputs (all under docs/, never PDFs):
  docs/<disc>/index.md                         discipline index
  docs/<disc>/<course>/index.md                course page (table of exams)
  docs/<disc>/<course>/<name>.md               per-exam reading page (MathJax + TikZ SVG)
  docs/public/assets/<disc>/<course>/*.svg     TikZ figures (and copied raster figures)
  docs/.vitepress/sidebar.generated.json, repo.json, stats.json
"""
import argparse
import json
import shutil
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from course_map import DISCIPLINES  # noqa: E402

COURSES_DIR = ROOT / 'courses'
DOCS = ROOT / 'docs'
VP = DOCS / '.vitepress'
ASSETS = DOCS / 'public' / 'assets'
TIKZ_CACHE = ROOT / '.handoff' / 'tikz_cache'


def gh_blob(repo, branch, rel):
    return f'https://github.com/{repo}/blob/{branch}/{quote(rel, safe="/")}'


def gh_raw(repo, branch, rel):
    return f'https://raw.githubusercontent.com/{repo}/{branch}/{quote(rel, safe="/")}'


def gh_tree(repo, branch, rel):
    return f'https://github.com/{repo}/tree/{branch}/{quote(rel, safe="/")}'


def fmt_size(n):
    if n >= 1 << 20:
        return f'{n / (1 << 20):.2f} MB'
    if n >= 1 << 10:
        return f'{n / (1 << 10):.0f} KB'
    return f'{n} B'


VARIANTS = [
    # (mode, md suffix, pdf key, label)
    ('questions', '', 'pdf', '试题'),
    ('answers', '-answers', 'pdf_answers', '答案'),
    ('full', '-with-answers', 'pdf_with_answers', '试题+答案'),
]


def header_bar(repo, branch, disc, cslug, u, mode):
    parts = []
    if u.get('has_answers'):
        tabs = []
        for m, suf, _, lbl in VARIANTS:
            tabs.append(f'**{lbl}**' if m == mode else f'[{lbl}](/{disc}/{cslug}/{u["name"]}{suf})')
        parts.append('阅读：' + ' / '.join(tabs))
    pdfkey = next(k for m, _, k, _ in VARIANTS if m == mode)
    pdf = u.get(pdfkey) or u.get('pdf')
    if pdf:
        size = (ROOT / pdf).stat().st_size
        parts.append(f'[📄 查看 PDF]({gh_blob(repo, branch, pdf)})')
        parts.append(f'[⬇️ 下载 PDF（{fmt_size(size)}）]({gh_raw(repo, branch, pdf)})')
    if u.get('tex'):
        parts.append(f'[🧾 LaTeX 源码]({gh_blob(repo, branch, u["tex"])})')
    for i, r in enumerate(u.get('raw', []), 1):
        lbl = '原始文件' if len(u['raw']) == 1 else f'原始文件 {i}'
        parts.append(f'[🗂️ {lbl}]({gh_blob(repo, branch, r)})')
    for c in u.get('collection_raw', []):
        pg = c.get('pages', 'all')
        parts.append(f'[🗂️ 原合集（第 {pg} 页）]({gh_blob(repo, branch, c["file"])})' if pg not in ('all', '', None)
                     else f'[🗂️ 原合集]({gh_blob(repo, branch, c["file"])})')
    return '<div class="exam-links">\n\n' + ' · '.join(parts) + '\n\n</div>'


def build_unit_page(job):
    from tex_to_html import convert_tex_to_page
    repo, branch, disc, cslug, u = job
    res = {'name': u['name'], 'tikz_rendered': 0, 'tikz_failed': 0, 'img_copied': 0, 'error': None}
    if not u.get('tex'):
        out_md = DOCS / disc / cslug / f'{u["name"]}.md'
        out_md.parent.mkdir(parents=True, exist_ok=True)
        bar = header_bar(repo, branch, disc, cslug, u, 'questions')
        note = u.get('notes') or '本卷仅保留原始文件（无法转录）。'
        md = f'---\ntitle: "{u["title"]}"\n---\n\n# {u["title"]}\n\n{bar}\n\n::: warning 说明\n{note}\n:::\n'
        out_md.write_text(md, encoding='utf-8')
        return res
    assets = ASSETS / disc / cslug
    variants = VARIANTS if u.get('has_answers') else VARIANTS[:1]
    for mode, suf, _, _ in variants:
        out_md = DOCS / disc / cslug / f'{u["name"]}{suf}.md'
        out_md.parent.mkdir(parents=True, exist_ok=True)
        try:
            md, st = convert_tex_to_page(
                ROOT / u['tex'], mode=mode, assets_out_dir=assets, assets_url_prefix=f'/assets/{disc}/{cslug}',
                tikz_cache_dir=TIKZ_CACHE, fallback_title=u['title'],
                header_bar=header_bar(repo, branch, disc, cslug, u, mode), svg_prefix=f'{u["name"]}{suf}',
            )
        except Exception as e:  # noqa
            res['error'] = f'{mode}: {e}'[:300]
            bar = header_bar(repo, branch, disc, cslug, u, mode)
            md = (f'---\ntitle: "{u["title"]}"\n---\n\n# {u["title"]}\n\n{bar}\n\n'
                  '::: warning 说明\n本页在线版本生成失败，请查看 PDF。\n:::\n')
            st = {}
        out_md.write_text(md, encoding='utf-8')
        for k in ('tikz_rendered', 'tikz_failed', 'img_copied'):
            res[k] += st.get(k, 0)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='Minsecrus/ustc-course')
    ap.add_argument('--branch', default='main')
    ap.add_argument('--jobs', type=int, default=12)
    ap.add_argument('--only', default=None)
    ap.add_argument('--skip-pages', action='store_true')
    a = ap.parse_args()
    repo, branch = a.repo, a.branch
    VP.mkdir(parents=True, exist_ok=True)
    (VP / 'repo.json').write_text(json.dumps({'repo': repo, 'branch': branch}, indent=2) + '\n', encoding='utf-8')

    metas = []
    for mf in sorted(COURSES_DIR.glob('*/*/meta.json')):
        metas.append(json.loads(mf.read_text(encoding='utf-8')))
    if a.only:
        metas_pages = [m for m in metas if m['slug'] == a.only]
    else:
        metas_pages = metas
        # clean previously generated discipline dirs
        for disc in DISCIPLINES:
            d = DOCS / disc
            if d.exists():
                shutil.rmtree(d)
        if ASSETS.exists():
            shutil.rmtree(ASSETS)

    jobs = []
    for m in metas_pages:
        disc, cslug = m['slug'].split('/')
        for u in m['units']:
            jobs.append((repo, branch, disc, cslug, u))
    stats = {'tikz_rendered': 0, 'tikz_failed': 0, 'img_copied': 0}
    failed_pages = []
    errors = []
    if not a.skip_pages:
        with ProcessPoolExecutor(max_workers=a.jobs) as ex:
            for job, res in zip(jobs, ex.map(build_unit_page, jobs, chunksize=4)):
                for k in stats:
                    stats[k] += res.get(k, 0)
                if res.get('tikz_failed'):
                    failed_pages.append(f'{job[2]}/{job[3]}/{job[4]["name"]}')
                if res.get('error'):
                    errors.append(f'{job[2]}/{job[3]}/{job[4]["name"]}: {res["error"]}')

    # course pages, discipline indexes, sidebar
    sidebar = {}
    total_units = 0
    by_disc = {}
    for m in metas:
        by_disc.setdefault(m['discipline'], []).append(m)
    disc_cards = []
    for disc, (dtitle, dorder) in sorted(DISCIPLINES.items(), key=lambda kv: kv[1][1]):
        ms = by_disc.get(disc, [])
        if not ms:
            continue
        groups = {}
        for m in ms:
            groups.setdefault((m['group_order'], m['group']), []).append(m)
        sb = []
        idx = [f'# {dtitle}', '',
               f'> 共 **{len(ms)}** 门课程、**{sum(len(m["units"]) for m in ms)}** 份试卷。每份试卷提供在线阅读页，PDF / LaTeX 源码 / 原始文件均直链 GitHub 仓库 [`{repo}`](https://github.com/{repo})。', '']
        for (_, gname), gms in sorted(groups.items()):
            gms.sort(key=lambda m: m['slug'])
            idx += [f'## {gname}', '', '| 课程 | 试卷数 | 年份范围 |', '| :--- | :---: | :---: |']
            items = []
            for m in gms:
                cslug = m['slug'].split('/')[1]
                years = sorted({u['name'][:4] for u in m['units'] if u['name'][:4].isdigit()})
                yr = f'{years[0]}–{years[-1]}' if years else '—'
                idx.append(f'| [{m["title"]}](/{disc}/{cslug}/) | {len(m["units"])} | {yr} |')
                items.append({'text': f'{m["title"]}（{len(m["units"])}）', 'link': f'/{disc}/{cslug}/'})
                write_course_page(repo, branch, m)
                total_units += len(m['units'])
            idx.append('')
            sb.append({'text': gname, 'collapsed': False, 'items': items})
        (DOCS / disc).mkdir(parents=True, exist_ok=True)
        (DOCS / disc / 'index.md').write_text('\n'.join(idx) + '\n', encoding='utf-8')
        sidebar[f'/{disc}/'] = sb
        disc_cards.append({'disc': disc, 'title': dtitle, 'courses': len(ms), 'units': sum(len(m['units']) for m in ms)})
    (VP / 'sidebar.generated.json').write_text(json.dumps(sidebar, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (VP / 'stats.json').write_text(json.dumps({'disciplines': disc_cards, 'units': total_units,
                                               'courses': len(metas), **stats}, ensure_ascii=False, indent=1) + '\n',
                                   encoding='utf-8')
    pdfs_in_docs = [p for p in DOCS.rglob('*.pdf') if 'node_modules' not in p.parts]
    print(json.dumps({'courses': len(metas), 'units': total_units, **stats, 'pages_with_failed_tikz': failed_pages[:50],
                      'page_errors': errors[:50], 'pdfs_in_docs': len(pdfs_in_docs)}, ensure_ascii=False, indent=1))


def write_course_page(repo, branch, m):
    disc, cslug = m['slug'].split('/')
    d = DOCS / disc / cslug
    d.mkdir(parents=True, exist_ok=True)
    lines = [f'# {m["title"]}', '',
             f'> 仓库目录：[`courses/{m["slug"]}/`]({gh_tree(repo, branch, "courses/" + m["slug"])}) · 共 **{len(m["units"])}** 份试卷，其中 **{sum(1 for u in m["units"] if u.get("has_answers"))}** 份附参考解答', '',
             '| 试卷 | 在线阅读 | PDF | LaTeX | 原始文件 |', '| :--- | :--- | :--- | :---: | :---: |']
    for u in m['units']:
        base = f'/{disc}/{cslug}/{u["name"]}'
        if u.get('has_answers'):
            read = f'[试题]({base}) · [答案]({base}-answers) · [试题+答案]({base}-with-answers)'
            pdf = ' · '.join(f'[{lbl}]({gh_raw(repo, branch, u[k])})' for k, lbl in
                             (('pdf', '试题'), ('pdf_answers', '答案'), ('pdf_with_answers', '试题+答案')) if u.get(k))
        else:
            read = f'[试题]({base})'
            pdf = f'[试题]({gh_raw(repo, branch, u["pdf"])})' if u.get('pdf') else '—'
        tex = f'[`.tex`]({gh_blob(repo, branch, u["tex"])})' if u.get('tex') else '—'
        raws = [f'[{i}]({gh_blob(repo, branch, r)})' for i, r in enumerate(u.get('raw', []), 1)]
        raws += [f'[合集]({gh_blob(repo, branch, c["file"])})' for c in u.get('collection_raw', [])]
        raw = ' '.join(raws) if raws else '—'
        title = u['title'].replace('|', '\\|')
        lines.append(f'| {title} | {read} | {pdf} | {tex} | {raw} |')
    lines.append('')
    (d / 'index.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    main()
