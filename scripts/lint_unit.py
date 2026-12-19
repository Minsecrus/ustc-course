"""Lint one or more unit .tex files against the unified conventions.

Usage: python scripts/lint_unit.py <unit.tex> [<unit.tex> ...] [--compile]
Prints JSON list: [{tex, ok, problems:[...], warnings:[...]}]; exit 1 if any problems.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
TEMPLATE = (ROOT / '_latex_unified_preamble.tex').read_text(encoding='utf-8').rstrip()

HEAD_BANNED = [
    (r'姓\s*名', '卷首含"姓名"栏'), (r'学\s*号', '卷首含"学号"栏'), (r'(?<!不)(?<!低)得\s*分(?!最高)', '卷首含"得分"栏'),
    (r'所在(?:院)?系', '卷首含"所在系"栏'), (r'考试须知|注意事项|考生须知', '卷首含考试须知/注意事项'),
    (r'文字版|LaTeX\s*重排|重排版', '标题含"文字版/LaTeX 重排"说明'), (r'\\section\*?\{\s*题目\s*\}', '含多余 \\section*{题目}'),
    (r'\\maketitle', '使用 \\maketitle'), (r'\\author\{', '使用 \\author'),
]
BANNED_ANYWHERE = [
    (r'fontset\s*=\s*fandol', 'fontset=fandol'), (r'\\usepackage(?:\[[^\]]*\])?\{[^}]*\bfancyhdr\b', 'fancyhdr'),
    (r'\\usepackage(?:\[[^\]]*\])?\{[^}]*\bgeometry\b', 'geometry 重复加载'), (r'\\input\{', '使用 \\input 拆分文件'),
    (r'\\pagestyle\{fancy\}', 'pagestyle fancy'), (r'\\geometry\{', '自定义 geometry'),
]


def lint(tex: Path, do_compile=False):
    res = {'tex': str(tex), 'ok': True, 'problems': [], 'warnings': []}
    if not tex.exists():
        res['problems'].append('tex missing')
        res['ok'] = False
        return res
    s = tex.read_text(encoding='utf-8', errors='replace')
    if not s.startswith(TEMPLATE):
        # find first differing line
        a, b = TEMPLATE.splitlines(), s.splitlines()
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y:
                res['problems'].append(f'preamble differs from template at line {i + 1}: {y[:80]!r}')
                break
        else:
            res['problems'].append('preamble shorter than template')
    m = re.search(r'\\begin\{document\}', s)
    if not m:
        res['problems'].append('no \\begin{document}')
        res['ok'] = False
        return res
    pre, body = s[:m.start()], s[m.end():]
    extra_pre = pre[len(TEMPLATE):] if pre.startswith(TEMPLATE) else pre
    for pat, msg in BANNED_ANYWHERE:
        if re.search(pat, extra_pre):
            res['problems'].append(msg)
    if r'\end{document}' not in body:
        res['problems'].append('no \\end{document}')
    b = body.lstrip()
    mt = re.match(r'\\ExamTitle\{([^{}\n]+)\}', b)
    if not mt:
        res['problems'].append('body must start with \\ExamTitle{<基础标题>}')
    else:
        title = mt.group(1)
        res['title'] = title
        if re.search(r'（[^）]*(?:LaTeX|文字版|重排|题目与)', title) or re.search(r'参考解答|答案$', title):
            res['problems'].append('title has redundant note or answer suffix (ExamTitle adds it automatically)')
    from build_unit import structure_problems, has_answers
    res['problems'] += structure_problems(s)
    res['has_answers'] = has_answers(s)
    if re.search(r'\\section\*?\{\s*(?:参考)?(?:解答|答案)', body):
        res['problems'].append('separate 参考解答/答案 section found: answers must be interleaved per question in examans')
    # look only before the first examq block (avoid matching legitimate question text)
    mq = re.search(r'^\\begin\{examq\}', b, re.M)
    head = b[:mq.start()] if mq else b[:1600]
    for pat, msg in HEAD_BANNED:
        if re.search(pat, head):
            if msg.startswith('卷首含"得分"') and not re.search(pat, head[:700]):
                continue
            res['problems'].append(msg)
    n_inc = len(re.findall(r'\\includegraphics', body))
    n_tikz = len(re.findall(r'\\begin\{(?:tikzpicture|circuitikz|tikzcd|axis)\}', body))
    res['includegraphics'] = n_inc
    res['tikz'] = n_tikz
    if n_inc:
        res['warnings'].append(f'{n_inc} \\includegraphics (raster figures) — redraw in TikZ unless photo/complex screenshot')
        for mm in re.finditer(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', body):
            f = mm.group(1)
            cand = [tex.parent / f] + [tex.parent / (f + e) for e in ('.png', '.jpg', '.jpeg', '.pdf')]
            if not any(c.exists() for c in cand):
                res['problems'].append(f'includegraphics target missing: {f}')
    n_illeg = body.count('原卷字迹不清') + len(re.findall(r'\\ExamIllegible(?![A-Za-z])', body))
    if n_illeg:
        res['warnings'].append('contains 原卷字迹不清 markers: %d' % n_illeg)
    if do_compile:
        sys.path.insert(0, str(ROOT / 'scripts'))
        from build_unit import build
        r = build(tex)
        res['compile'] = {'ok': r['ok'], 'outputs': [{k: o.get(k) for k in ('mode', 'ok', 'pages', 'errors',
                                                                            'missing_chars', 'severe_overfull')}
                                                     for o in r['outputs']]}
        for o in r['outputs']:
            if not o['ok']:
                res['problems'].append(f"build {o['mode']} failed: errors={o.get('errors', [])[:2]} "
                                       f"missing={o.get('missing_chars', [])[:5]} overfull={o.get('severe_overfull', [])[:3]}")
    res['ok'] = not res['problems']
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    do_c = '--compile' in sys.argv
    out = [lint(Path(a), do_c) for a in args]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(0 if all(o['ok'] for o in out) else 1)


if __name__ == '__main__':
    main()
