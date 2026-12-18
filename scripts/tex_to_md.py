import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
import pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)

STANDALONE_HEADER = r"""\documentclass[border=4pt]{standalone}
\usepackage{ctex}
\usepackage{amsmath,amssymb,amsthm,mathtools,bm,mathrsfs,esint}
\usepackage{enumitem,booktabs,multirow,array,graphicx,xcolor,siunitx,mhchem,cancel,cases,extarrows,diagbox,comment}
\usepackage{tikz,circuitikz,pgfplots,tikz-cd}
\pgfplotsset{compat=1.18}
\usetikzlibrary{arrows.meta,calc,positioning,decorations.pathmorphing,decorations.markings,patterns,angles,quotes}
\providecommand{\dd}{\,\mathrm{d}}
\providecommand{\R}{\mathbb{R}}
\providecommand{\N}{\mathbb{N}}
\providecommand{\Z}{\mathbb{Z}}
\providecommand{\Q}{\mathbb{Q}}
\providecommand{\C}{\mathbb{C}}
\providecommand{\e}{\mathrm{e}}
\providecommand{\ii}{\mathrm{i}}
\providecommand{\eps}{\varepsilon}
\providecommand{\sgn}{\operatorname{sgn}}
\providecommand{\arccot}{\operatorname{arccot}}
\providecommand{\diag}{\operatorname{diag}}
\providecommand{\rank}{\operatorname{rank}}
\providecommand{\supp}{\operatorname{supp}}
\providecommand{\Span}{\operatorname{span}}
\providecommand{\Tr}{\operatorname{Tr}}
\begin{document}
"""

MACRO_EXPANSIONS = [
    (r'\\dd(?![A-Za-z])', r'\\,\\mathrm{d}'),
    (r'\\R(?![A-Za-z])', r'\\mathbb{R}'),
    (r'\\N(?![A-Za-z])', r'\\mathbb{N}'),
    (r'\\Z(?![A-Za-z])', r'\\mathbb{Z}'),
    (r'\\Q(?![A-Za-z])', r'\\mathbb{Q}'),
    (r'\\C(?![A-Za-z])', r'\\mathbb{C}'),
    (r'\\e(?![A-Za-z])', r'\\mathrm{e}'),
    (r'\\ii(?![A-Za-z])', r'\\mathrm{i}'),
    (r'\\eps(?![A-Za-z])', r'\\varepsilon'),
    (r'\\sgn(?![A-Za-z])', r'\\operatorname{sgn}'),
    (r'\\arccot(?![A-Za-z])', r'\\operatorname{arccot}'),
    (r'\\diag(?![A-Za-z])', r'\\operatorname{diag}'),
    (r'\\rank(?![A-Za-z])', r'\\operatorname{rank}'),
    (r'\\supp(?![A-Za-z])', r'\\operatorname{supp}'),
    (r'\\Span(?![A-Za-z])', r'\\operatorname{span}'),
    (r'\\Tr(?![A-Za-z])', r'\\operatorname{Tr}'),
]

def expand_math_macros(s: str) -> str:
    # Fill-in blanks inside math -> a fixed-width underline KaTeX can draw
    s = re.sub(r'\\underline\{\s*(?:\\hspace\*?\{[^{}]*\}|\\makebox\[[^\]]*\](?:\[[^\]]*\])?\{\s*\}|\\qquad|\\quad|~+|\s)+\s*\}',
               r'\\underline{\\hspace{4em}}', s)
    s = re.sub(r'\\rule(?:\[[^\]]*\])?\{[^{}]*\}\{[^{}]*\}', r'\\underline{\\hspace{4em}}', s)
    s = re.sub(r'\\hspace\*?\{(?!4em\})[^{}]*\}', r'\\quad ', s)
    s = re.sub(r'\\(?:mbox|textnormal)\{', r'\\text{', s)
    for pat, rep in MACRO_EXPANSIONS:
        s = re.sub(pat, rep, s)
    # Vue's template compiler treats "{{" / "}}" as interpolation even inside rendered math source;
    # a space between braces is invisible to TeX/MathJax.
    while '{{' in s or '}}' in s:
        s = s.replace('{{', '{ {').replace('}}', '} }')
    return s

def strip_comments(tex: str) -> str:
    """Drop % comments. A line that is only a comment is removed entirely (in TeX it produces
    no blank line), so that e.g. a brace-less \\foreach body is not cut off by a \\par."""
    out_lines = []
    for ln in tex.splitlines():
        # Strip unescaped %
        i = 0
        res = []
        had_comment = False
        while i < len(ln):
            if ln[i] == '\\' and i + 1 < len(ln):
                res.append(ln[i:i+2])
                i += 2
            elif ln[i] == '%':
                had_comment = True
                break
            else:
                res.append(ln[i])
                i += 1
        s = ''.join(res).rstrip()
        if had_comment and not s.strip():
            continue
        out_lines.append(s)
    return '\n'.join(out_lines)

def render_tikz_to_svg(tikz_code: str, out_svg: Path, cache_dir: Path | None = None, extra_preamble: str = '') -> bool:
    h = hashlib.sha256((extra_preamble + tikz_code).encode('utf-8')).hexdigest()[:16]
    if cache_dir:
        cache_dir.mkdir(parents=True, exist_ok=True)
        cached = cache_dir / f'{h}.svg'
        if cached.exists() and cached.stat().st_size > 200:
            out_svg.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cached, out_svg)
            return True

    for attempt in range(2):
        td = Path(tempfile.mkdtemp(prefix='tikz2svg_'))
        try:
            header = STANDALONE_HEADER.replace('\\begin{document}\n', extra_preamble + '\n\\begin{document}\n')
            (td / 'fig.tex').write_text(header + tikz_code + '\n\\end{document}\n', encoding='utf-8')
            res = subprocess.run(
                ['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'fig.tex'],
                cwd=td, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120
            )
            pdf_p = td / 'fig.pdf'
            if res.returncode != 0 or not pdf_p.exists():
                continue
            doc = pymupdf.open(pdf_p)
            svg = doc[0].get_svg_image(text_as_path=True)
            doc.close()
            out_svg.parent.mkdir(parents=True, exist_ok=True)
            out_svg.write_text(svg, encoding='utf-8')
            if cache_dir:
                shutil.copy2(out_svg, cache_dir / f'{h}.svg')
            return True
        except Exception:
            continue
        finally:
            shutil.rmtree(td, ignore_errors=True)
    return False


def unit_extra_preamble(raw: str) -> str:
    """Definitions a unit appended after the unified template (macros, tikzset styles, extra packages)."""
    i = raw.find('\\begin{document}')
    pre = raw[:i] if i >= 0 else ''
    k = pre.find('\\newcommand{\\ExamTitle}')
    if k >= 0:
        # skip past the ExamTitle definition block (ends with \vspace{4pt}})
        e = pre.find('\\vspace{4pt}}', k)
        tail = pre[e + len('\\vspace{4pt}}'):] if e >= 0 else ''
    else:
        m = pre.find('本卷追加定义')
        tail = pre[m:] if m >= 0 else ''
    tail = re.sub(r'^\s*\\ExamHasAnswerstrue\s*$', '', tail, flags=re.M)
    # drop packages that clash in standalone
    tail = re.sub(r'\\usepackage(\[[^\]]*\])?\{(?:geometry|fancyhdr|hyperref|titlesec|lastpage)\}', '', tail)
    return tail

def read_balanced_braces(s: str, start: int) -> tuple[str, int]:
    """Given s[start] == '{', return (inner_content, index_after_closing_brace)."""
    assert s[start] == '{'
    depth = 0
    i = start
    while i < len(s):
        ch = s[i]
        if ch == '\\' and i + 1 < len(s):
            i += 2
            continue
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                return s[start + 1:i], i + 1
        i += 1
    return s[start + 1:], len(s)

def replace_command_1arg(s: str, cmd: str, fn) -> str:
    """Replace \\cmd{...} with fn(inner), handling nested braces safely."""
    pat = re.compile(r'\\' + re.escape(cmd) + r'(?:\*?)(\s*)\{')
    out = []
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            break
        out.append(s[pos:m.start()])
        brace_idx = m.end() - 1
        inner, end_idx = read_balanced_braces(s, brace_idx)
        out.append(fn(inner))
        pos = end_idx
    return ''.join(out)

def convert_tabular_to_md(body: str) -> str:
    # Remove column spec {c|c|c}
    s = body.strip()
    if s.startswith('['):
        end_opt = s.find(']')
        if end_opt != -1:
            s = s[end_opt+1:].strip()
    if s.startswith('{'):
        _, idx = read_balanced_braces(s, 0)
        s = s[idx:]
    s = re.sub(r'\\(toprule|midrule|bottomrule|hline|cline\{[^}]*\})', '', s)
    rows = []
    for raw_row in re.split(r'\\\\(?:\s*\[[^\]]*\])?', s):
        raw_row = raw_row.strip()
        if not raw_row:
            continue
        cells = [c.strip().replace('\n', ' ') for c in raw_row.split('&')]
        rows.append(cells)
    if not rows:
        return ''
    ncols = max(len(r) for r in rows)
    norm = [r + [''] * (ncols - len(r)) for r in rows]
    lines = [
        '| ' + ' | '.join(norm[0]) + ' |',
        '| ' + ' | '.join(['---'] * ncols) + ' |',
    ]
    for r in norm[1:]:
        lines.append('| ' + ' | '.join(r) + ' |')
    return '\n\n' + '\n'.join(lines) + '\n\n'

def apply_exam_mode(body: str, mode: str, has_answers: bool) -> str:
    """Resolve examq/examans environments for questions | answers | full output."""
    q_pat = re.compile(r'^[ \t]*\\begin\{examq\}[ \t]*\n(.*?)^[ \t]*\\end\{examq\}[ \t]*$', re.S | re.M)
    a_pat = re.compile(r'^[ \t]*\\begin\{examans\}[ \t]*\n(.*?)^[ \t]*\\end\{examans\}[ \t]*$', re.S | re.M)
    if mode == 'questions':
        body = a_pat.sub('', body)
        body = q_pat.sub(lambda m: m.group(1), body)
    elif mode == 'answers':
        body = q_pat.sub('', body)
        body = a_pat.sub(lambda m: m.group(1), body)
    else:
        body = q_pat.sub(lambda m: m.group(1), body)
        body = a_pat.sub(lambda m: '\n\n\\textbf{【解答】} ' + m.group(1) + '\n\n', body)
    return body


def extract_exam_title(body: str):
    m = re.search(r'\\ExamTitle\{', body)
    if not m:
        return None, body
    inner, end = read_balanced_braces(body, m.end() - 1)
    return inner.strip(), body[:m.start()] + body[end:]


def parse_unit_macros(extra_pre: str) -> dict:
    """Parse \\newcommand / \\renewcommand / \\providecommand / \\DeclareMathOperator definitions
    from a unit's extra preamble. Returns name -> (nargs, default_opt_or_None, body)."""
    macros = {}
    s = strip_comments(extra_pre)
    pat = re.compile(r'\\(newcommand|renewcommand|providecommand|DeclareMathOperator)(\*?)\s*')
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            break
        i = m.end()
        # name: {\foo} or \foo
        if i < len(s) and s[i] == '{':
            name_raw, i = read_balanced_braces(s, i)
            name = name_raw.strip().lstrip('\\')
        else:
            mm = re.match(r'\\([A-Za-z@]+)', s[i:])
            if not mm:
                pos = i
                continue
            name = mm.group(1)
            i += mm.end()
        if m.group(1) == 'DeclareMathOperator':
            while i < len(s) and s[i] in ' \t\n':
                i += 1
            if i < len(s) and s[i] == '{':
                op, i = read_balanced_braces(s, i)
                star = m.group(2) == '*'
                macros[name] = (0, None, f'\\operatorname{"*" if star else ""}{{{op}}}')
            pos = i
            continue
        nargs, default = 0, None
        while i < len(s) and s[i] in ' \t\n':
            i += 1
        if i < len(s) and s[i] == '[':
            j = s.find(']', i)
            nargs = int(s[i + 1:j].strip() or 0)
            i = j + 1
            while i < len(s) and s[i] in ' \t\n':
                i += 1
            if i < len(s) and s[i] == '[':
                # balanced [...] for default value
                depth, j = 0, i
                while j < len(s):
                    if s[j] == '[':
                        depth += 1
                    elif s[j] == ']':
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                default = s[i + 1:j]
                i = j + 1
        while i < len(s) and s[i] in ' \t\n':
            i += 1
        if i < len(s) and s[i] == '{':
            body, i = read_balanced_braces(s, i)
            if name not in macros or m.group(1) != 'providecommand':
                macros[name] = (nargs, default, body)
        pos = i
    return macros


_DRAWING = re.compile(r'\\(?:draw|fill|node|path|begin\{(?:tikzpicture|circuitikz|scope)\}|pic|foreach|coordinate|shade|clip)\b')


def expand_unit_macros(text: str, macros: dict, max_passes: int = 4) -> str:
    """Expand the unit's own macros in body text. Drawing macros (TikZ code) are skipped —
    they only occur inside TikZ blocks, which are rendered with the unit preamble."""
    usable = {k: v for k, v in macros.items() if not _DRAWING.search(v[2]) and k not in ('score', 'thefootnote')}
    if not usable:
        return text
    names = sorted(usable, key=len, reverse=True)
    pat = re.compile(r'\\(' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z@])')
    for _ in range(max_passes):
        changed = False
        out, pos = [], 0
        for m in pat.finditer(text):
            if m.start() < pos:
                continue
            nargs, default, body = usable[m.group(1)]
            i = m.end()
            args = []
            if default is not None:
                k = i
                while k < len(text) and text[k] in ' \t':
                    k += 1
                if k < len(text) and text[k] == '[':
                    e = text.find(']', k)
                    if e == -1:
                        continue
                    args.append(text[k + 1:e])
                    i = e + 1
                else:
                    args.append(default)
            ok = True
            while len(args) < nargs:
                k = i
                while k < len(text) and text[k] in ' \t\n':
                    k += 1
                if k < len(text) and text[k] == '{':
                    a, i = read_balanced_braces(text, k)
                    args.append(a)
                elif k < len(text) and text[k] not in '}':
                    args.append(text[k])  # single-token argument
                    i = k + 1
                else:
                    ok = False
                    break
            if not ok:
                continue
            rep = body
            for n in range(len(args), 0, -1):
                rep = rep.replace(f'#{n}', args[n - 1])
            out.append(text[pos:m.start()])
            out.append(rep)
            pos = i
            changed = True
        out.append(text[pos:])
        text = ''.join(out)
        if not changed:
            break
    return text


def convert_tex_to_markdown(
    tex_path: Path,
    assets_out_dir: Path | None = None,
    assets_url_prefix: str = '/assets',
    tikz_cache_dir: Path | None = None,
    fallback_title: str | None = None,
    header_bar: str | None = None,
    mode: str = 'questions',
    svg_prefix: str | None = None,
) -> tuple[str, dict]:
    raw = tex_path.read_text(encoding='utf-8', errors='replace')
    # Resolve \input{...} recursively (e.g. for chunked notes)
    def resolve_inputs(text: str, base_dir: Path) -> str:
        def repl(m):
            inc = m.group(1).strip()
            p = base_dir / inc
            if not p.exists() and not inc.endswith('.tex'):
                p = base_dir / (inc + '.tex')
            if p.exists():
                return '\n' + resolve_inputs(p.read_text(encoding='utf-8', errors='replace'), p.parent) + '\n'
            return ''
        return re.sub(r'\\input\{([^}]+)\}', repl, text)

    raw = resolve_inputs(raw, tex_path.parent)
    extra_pre = unit_extra_preamble(raw)
    m_doc = re.search(r'\\begin\{document\}(.*)\\end\{document\}', raw, re.S)
    body = m_doc.group(1) if m_doc else raw
    body = strip_comments(body)
    has_ans = bool(re.search(r'^\s*\\ExamHasAnswerstrue', raw, re.M))
    body = apply_exam_mode(body, mode, has_ans)
    exam_title, body = extract_exam_title(body)
    svg_stem = svg_prefix or tex_path.stem

    stats = {'tikz_rendered': 0, 'tikz_failed': 0, 'img_copied': 0}

    # 1. Extract TikZ / circuitikz / tikzcd blocks FIRST before any text transforms!
    placeholders = {}
    fig_idx = 0

    def stash(md_snippet: str) -> str:
        key = f'@@MDPH{len(placeholders):05d}@@'
        placeholders[key] = md_snippet
        return key

    tikz_pat = re.compile(
        r'\\begin\{(tikzpicture|circuitikz|tikzcd)\}(.*?)\\end\{\1\}',
        re.S
    )
    def handle_tikz(m):
        nonlocal fig_idx
        fig_idx += 1
        code = m.group(0)
        if assets_out_dir is not None:
            svg_name = f'{svg_stem}-fig-{fig_idx:02d}.svg'
            out_svg = assets_out_dir / svg_name
            ok = render_tikz_to_svg(code, out_svg, cache_dir=tikz_cache_dir, extra_preamble=extra_pre)
            if ok:
                stats['tikz_rendered'] += 1
                url = f'{assets_url_prefix.rstrip("/")}/{svg_name}'
                return stash(f'\n\n<div class="tikz-fig"><img src="{url}" alt="图 {fig_idx}" /></div>\n\n')
            else:
                stats['tikz_failed'] += 1
                return stash(f'\n\n> [图 {fig_idx}：TikZ 矢量图，请查看原 PDF 或 `.tex` 源码]\n\n')
        return stash(f'\n\n> [图 {fig_idx}：TikZ 矢量图]\n\n')

    body = tikz_pat.sub(handle_tikz, body)

    # 1b. Expand the unit's own macros (\blank, \pts, \ket, \Ric, ...) everywhere outside TikZ,
    # so neither KaTeX nor the text pass ever sees an unknown command.
    unit_macros = parse_unit_macros(extra_pre)
    body = expand_unit_macros(body, unit_macros)
    # Macros that expand to TikZ drawings used directly in the body (e.g. \FigTwo) -> render as figure
    for name, (nargs, default, mbody) in unit_macros.items():
        if nargs == 0 and _DRAWING.search(mbody) and re.search(r'\\begin\{(?:tikzpicture|circuitikz)\}', mbody):
            body = re.sub(r'\\' + re.escape(name) + r'(?![A-Za-z@])',
                          lambda m, b=mbody: tikz_pat.sub(handle_tikz, b), body)

    # 2. Handle \includegraphics[...]{path}
    inc_pat = re.compile(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}')
    def handle_inc(m):
        nonlocal fig_idx
        fig_idx += 1
        rel = m.group(1).strip()
        cand = tex_path.parent / rel
        if not cand.exists():
            for ext in ('.png', '.jpg', '.jpeg', '.svg'):
                if (tex_path.parent / (rel + ext)).exists():
                    cand = tex_path.parent / (rel + ext)
                    break
        if assets_out_dir is not None and cand.exists():
            assets_out_dir.mkdir(parents=True, exist_ok=True)
            img_name = f'{svg_stem}-img-{fig_idx:02d}{cand.suffix.lower()}'
            shutil.copy2(cand, assets_out_dir / img_name)
            stats['img_copied'] += 1
            url = f'{assets_url_prefix.rstrip("/")}/{img_name}'
            return stash(f'\n\n![图 {fig_idx}]({url})\n\n')
        return stash(f'\n\n> [插图 {fig_idx}]\n\n')

    body = inc_pat.sub(handle_inc, body)

    # 3. Title: \ExamTitle{...} (mode-aware suffix) or leading \begin{center}...\end{center}
    title = fallback_title or tex_path.stem
    if exam_title:
        title = exam_title
        if mode == 'answers':
            title += '参考解答'
        elif mode == 'full' and has_ans:
            title += '及参考解答'
    m_title = None if exam_title else re.match(r'\s*\\begin\{center\}(.*?)\\end\{center\}', body, re.S)
    if m_title:
        t_raw = m_title.group(1)
        # Clean LaTeX font switches
        t_clean = re.sub(r'\\(?:Large|large|LARGE|huge|Huge|bfseries|bf|textbf|sffamily|rmfamily|small|normalsize)\b', '', t_raw)
        t_clean = t_clean.replace(r'\\', ' ').replace('{', '').replace('}', '').replace(r'\_', '_')
        t_clean = ' '.join(t_clean.split()).strip()
        if t_clean and len(t_clean) < 120 and '@@MDPH' not in t_clean:
            title = t_clean
            body = body[m_title.end():]

    # Remove bare \maketitle, \tableofcontents, \thispagestyle{...}, \pagestyle{...}
    body = re.sub(r'\\(?:maketitle|tableofcontents|noindent|centering|par|medskip|bigskip|smallskip)\b', ' ', body)
    body = re.sub(r'\\(?:vspace|hspace)\*?\{[^}]*\}', ' ', body)
    body = re.sub(r'\\(?:thispagestyle|pagestyle)\{[^}]*\}', '', body)
    body = re.sub(r'\\(?:clearpage|newpage|pagebreak)\b', '\n\n---\n\n', body)
    body = re.sub(r'\\hrule\b', '\n\n---\n\n', body)

    # 4. Protect display math environments into $$ ... $$ placeholders!
    def stash_display_math(math_inner: str, wrap_env: str | None = None) -> str:
        inner = expand_math_macros(math_inner.strip())
        # Strip \label{...} inside math for clean display
        inner = re.sub(r'\\label\{[^}]*\}', '', inner).strip()
        inner = re.sub(r'\\(?:nonumber|notag)\b', '', inner)
        if wrap_env:
            # KaTeX allows only one \tag per display: per-row tags inside aligned/gathered become
            # a right-aligned text column instead.
            tags = re.findall(r'\\tag\*?\{([^{}]*)\}', inner)
            if len(tags) > 1 or (tags and wrap_env):
                inner = re.sub(r'\\tag(\*?)\{([^{}]*)\}',
                               lambda m: r'\qquad\text{' + (m.group(2) if m.group(1) else f'({m.group(2)})') + '}', inner)
            inner = f'\\begin{{{wrap_env}}}\n{inner}\n\\end{{{wrap_env}}}'
        return stash(f'\n\n$$\n{inner}\n$$\n\n')

    # \[ ... \]  (not the "\\[3mm]" row-spacing of a line break)
    body = re.sub(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]', lambda m: stash_display_math(m.group(1)), body, flags=re.S)
    # $$ ... $$
    body = re.sub(r'\$\$(.*?)\$\$', lambda m: stash_display_math(m.group(1)), body, flags=re.S)
    # equation / equation* (keep \tag{...})
    body = re.sub(r'\\begin\{equation\*?\}(.*?)\\end\{equation\*?\}', lambda m: stash_display_math(m.group(1)), body, flags=re.S)
    # align / align* / flalign* / alignat*
    body = re.sub(r'\\begin\{(?:fl)?align\*?\}(.*?)\\end\{(?:fl)?align\*?\}', lambda m: stash_display_math(m.group(1), 'aligned'), body, flags=re.S)
    body = re.sub(r'\\begin\{alignat\*?\}\{\d+\}(.*?)\\end\{alignat\*?\}', lambda m: stash_display_math(m.group(1), 'aligned'), body, flags=re.S)
    # gather / gather* / multline / multline*
    body = re.sub(r'\\begin\{(?:gather|multline)\*?\}(.*?)\\end\{(?:gather|multline)\*?\}', lambda m: stash_display_math(m.group(1), 'gathered'), body, flags=re.S)
    # displaymath / math
    body = re.sub(r'\\begin\{displaymath\}(.*?)\\end\{displaymath\}', lambda m: stash_display_math(m.group(1)), body, flags=re.S)

    # 5. Protect inline math $ ... $ and \( ... \)!
    def stash_inline_math(m):
        inner = expand_math_macros(m.group(1).strip())
        # Remove \displaystyle inside inline math if desired? Actually keep \displaystyle — MathJax handles it nicely!
        return stash(f'${inner}$')

    body = re.sub(r'\\\((.*?)\\\)', stash_inline_math, body, flags=re.S)
    # Single-dollar inline math (avoid escaped \$)
    body = re.sub(r'(?<!\\)\$(?!\$)((?:\\.|[^$\\])+?)(?<!\\)\$', stash_inline_math, body, flags=re.S)

    # 6. Handle tabular environments
    body = re.sub(r'\\begin\{tabular\}(.*?)\\end\{tabular\}', lambda m: stash(convert_tabular_to_md(m.group(1))), body, flags=re.S)
    # Strip figure / table / center / minipage / begingroup wrappers
    body = re.sub(r'\\begin\{(?:center|figure|table|flushleft|flushright|quote|minipage)\}(?:\[[^\]]*\])?(?:\{[^}]*\})?', '\n', body)
    body = re.sub(r'\\end\{(?:center|figure|table|flushleft|flushright|quote|minipage)\}', '\n', body)
    body = re.sub(r'\\(?:begingroup|endgroup)\b', '', body)

    # 7. Handle theorem-like & proof environments
    thm_labels = {
        'theorem': '定理', 'lemma': '引理', 'proposition': '命题',
        'corollary': '推论', 'definition': '定义', 'remark': '注',
        'example': '例', 'exercise': '习题', 'proof': '证明',
    }
    for env, zh in thm_labels.items():
        body = re.sub(
            r'\\begin\{' + env + r'\}(?:\[([^\]]*)\])?',
            lambda m, z=zh: f'\n\n**{z}' + (f'（{m.group(1)}）' if m.group(1) else '') + '：** ',
            body
        )
        body = re.sub(r'\\end\{' + env + r'\}', '\n\n', body)

    # 8. Handle section headings
    body = replace_command_1arg(body, 'section', lambda x: f'\n\n## {x.strip()}\n\n')
    body = replace_command_1arg(body, 'subsection', lambda x: f'\n\n### {x.strip()}\n\n')
    body = replace_command_1arg(body, 'subsubsection', lambda x: f'\n\n#### {x.strip()}\n\n')
    body = replace_command_1arg(body, 'paragraph', lambda x: f'\n\n**{x.strip()}** ')

    # 9. Handle common text formatting macros & custom blank/answer macros
    # Expand simple zero-arg \newcommand/\providecommand from preamble if present
    preamble = raw[:m_doc.start()] if m_doc else ''
    for m_cmd in re.finditer(r'\\(?:re)?(?:new|provide)command\*?\{\\([A-Za-z]+)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', preamble):
        cname, cval = m_cmd.group(1), m_cmd.group(2)
        if cname in ('dd','R','N','Z','Q','C','e','ii','eps','sgn','arccot','diag','rank','supp','Span','Tr','score','headrulewidth','footrulewidth','thefootnote'):
            continue
        if 'hspace' in cval or 'underline' in cval or 'quad' in cval:
            repl_txt = '（　　）' if ('（' in cval or '(' in cval) else ' ______ '
            body = re.sub(r'\\' + re.escape(cname) + r'(?:\{\})?(?![A-Za-z])', repl_txt, body)

    body = re.sub(r'\\underline\{\s*\\hspace\*?\{[^}]*\}\s*\}', ' ______ ', body)
    body = re.sub(r'\\underline\{\s*\}', ' ______ ', body)
    body = re.sub(r'\\ansbox(?:\{\})?(?![A-Za-z])', '（　　）', body)
    # fill-in blanks: \underline{\hspace{..}}, \underline{\makebox[..]{}}, \rule{..}{..}
    body = re.sub(r'\\underline\{\s*(?:\\hspace\*?\{[^{}]*\}|\\makebox\[[^\]]*\](?:\[[^\]]*\])?\{\s*\}|\\qquad|\\quad|~+|\s)+\s*\}', ' ______ ', body)
    body = re.sub(r'\\rule(?:\[[^\]]*\])?\{[^{}]*\}\{[^{}]*\}', ' ______ ', body)
    body = re.sub(r'\\(?:hspace|vspace)\*?\{[^{}]*\}', ' ', body)
    body = replace_command_1arg(body, 'score', lambda x: f'（{x.strip()}分）')
    body = replace_command_1arg(body, 'textbf', lambda x: f'**{x.strip()}**')
    body = replace_command_1arg(body, 'emph', lambda x: f'*{x.strip()}*')
    body = replace_command_1arg(body, 'textit', lambda x: f'*{x.strip()}*')
    body = replace_command_1arg(body, 'texttt', lambda x: f'`{x.strip()}`')
    body = replace_command_1arg(body, 'mbox', lambda x: x)
    body = replace_command_1arg(body, 'textnormal', lambda x: x)
    body = replace_command_1arg(body, 'underline', lambda x: f'<u>{x}</u>')
    body = replace_command_1arg(body, 'caption', lambda x: f'\n\n*{x.strip()}*\n\n')
    body = replace_command_1arg(body, 'footnote', lambda x: f'（注：{x.strip()}）')
    body = re.sub(r'\\(?:quad|qquad|,|;|!)\b', ' ', body)
    body = re.sub(r'\\LaTeX\{\}|\\LaTeX\b', 'LaTeX', body)
    body = re.sub(r'\\TeX\{\}|\\TeX\b', 'TeX', body)

    # 10. Convert enumerate / itemize (nested-aware!)
    lines = body.splitlines()
    out_lines = []
    list_stack = []  # each entry: [kind, counter, opt, content_indent_width]
    pending_bullet = None  # bullet of an \item whose text starts on a later line

    def cur_indent():
        return ' ' * (list_stack[-1][3] if list_stack else 0)

    def emit_text(txt):
        nonlocal pending_bullet
        if pending_bullet is not None:
            out_lines.append(pending_bullet + txt)
            pending_bullet = None
        else:
            out_lines.append(cur_indent() + txt)

    for raw_ln in lines:
        ln = raw_ln
        m_beg = re.search(r'\\begin\{(enumerate|itemize)\}(?:\[([^\]]*)\])?', ln)
        if m_beg:
            pre = ln[:m_beg.start()].strip()
            if pre:
                emit_text(pre)
            if pending_bullet is not None:
                out_lines.append(pending_bullet.rstrip())
                pending_bullet = None
            parent = list_stack[-1][3] if list_stack else 0
            list_stack.append([m_beg.group(1), 0, m_beg.group(2) or '', parent, parent])
            post = ln[m_beg.end():].strip()
            if post:
                ln = post
            else:
                out_lines.append('')
                continue
        m_end = re.search(r'\\end\{(enumerate|itemize)\}', ln)
        if m_end:
            pre = ln[:m_end.start()].strip()
            if pre:
                emit_text(pre)
            if pending_bullet is not None:
                out_lines.append(pending_bullet.rstrip())
                pending_bullet = None
            if list_stack:
                list_stack.pop()
            post = ln[m_end.end():].strip()
            out_lines.append('')
            if post:
                emit_text(post)
            continue

        m_item = re.match(r'\s*\\item(?:\[([^\]]*)\])?\s*(.*)', ln)
        if m_item:
            if pending_bullet is not None:
                out_lines.append(pending_bullet.rstrip())
                pending_bullet = None
            base = ' ' * (list_stack[-1][4] if list_stack else 0)
            custom_lbl = m_item.group(1)
            rest = m_item.group(2)
            if list_stack:
                kind, cnt, opt = list_stack[-1][0], list_stack[-1][1], list_stack[-1][2]
                cnt += 1
                list_stack[-1][1] = cnt
                if custom_lbl:
                    bullet = f'- **{custom_lbl}** '
                elif kind == 'itemize':
                    bullet = '- '
                else:
                    if '(\\arabic*)' in opt or '（\\arabic*）' in opt:
                        bullet = f'- ({cnt}) '
                    elif '(\\alph*)' in opt or '\\alph*)' in opt:
                        bullet = f'- ({chr(96 + min(cnt, 26))}) '
                    elif '\\Alph*' in opt:
                        bullet = f'- ({chr(64 + min(cnt, 26))}) '
                    elif '\\roman*' in opt:
                        romans = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x']
                        r_lbl = romans[cnt - 1] if cnt <= len(romans) else str(cnt)
                        bullet = f'- ({r_lbl}) '
                    else:
                        bullet = f'{cnt}. '
                # continuation lines of this item align with its content
                list_stack[-1][3] = list_stack[-1][4] + (len(bullet) if not bullet.startswith('- ') else 2)
            else:
                bullet = '- '
            if rest.strip():
                out_lines.append(f'{base}{bullet}{rest}')
            else:
                pending_bullet = f'{base}{bullet}'
        else:
            stripped = ln.strip()
            if stripped:
                emit_text(stripped)
            else:
                if pending_bullet is None:
                    out_lines.append('')
    if pending_bullet is not None:
        out_lines.append(pending_bullet.rstrip())

    md = '\n'.join(out_lines)

    # Clean leftover LaTeX escapes & linebreaks outside math
    md = md.replace(r'\\', '  \n')
    md = re.sub(r'\\ ', ' ', md)
    md = md.replace(r'\%', '%').replace(r'\_', '_').replace(r'\&', '&').replace(r'\#', '#').replace(r'\$', '$')
    md = re.sub(r'\\(?:hfill|vfill|smallskip|medskip|bigskip|Large|large|small|normalsize|bfseries|itshape|rmfamily|sffamily)\b', '', md)
    # Any remaining unknown text-mode macro: \cmd{arg} -> arg, bare \cmd -> removed.
    # (Leftover "{...}" next to a backslash-word otherwise reaches Vue and can break the build.)
    for _ in range(3):
        md = re.sub(r'\\[A-Za-z@]+\*?(?:\[[^\]\n]*\])?\{([^{}\n]*)\}', r'\1', md)
    md = re.sub(r'\\[A-Za-z@]+\*?(?![A-Za-z])', '', md)
    # Unwrap simple brace-wrapped standalone lines like { 一、选择题 }
    md = re.sub(r'(?m)^\s*\{\s*([^{}\n]+?)\s*\}\s*$', r'**\1**', md)
    # Remove stray empty braces {}
    md = re.sub(r'\{\s*\}', '', md)
    # Escape raw < > in prose that could break VitePress Vue template parser (placeholders protect math & html tags!)
    md = md.replace('<', '&lt;').replace('>', '&gt;')
    # Restore allowed <u> and </u>
    md = md.replace('&lt;u&gt;', '<u>').replace('&lt;/u&gt;', '</u>')

    # Restore placeholders (iterative in case of nesting); multi-line snippets inherit the line indent
    ph_re = re.compile(r'@@MDPH\d{5}@@')
    for _ in range(3):
        if '@@MDPH' not in md:
            break
        new_lines = []
        for ln in md.split('\n'):
            if '@@MDPH' not in ln:
                new_lines.append(ln)
                continue
            indent = re.match(r'[ \t]*', ln).group(0)
            if not indent:
                ind_m = re.match(r'(\s*(?:\d+\.|-)\s+)', ln)
                indent = ' ' * len(ind_m.group(1)) if ind_m else ''
            rep = ph_re.sub(lambda m: placeholders.get(m.group(0), m.group(0)).replace('\n', '\n' + indent), ln)
            new_lines.append(rep)
        md = '\n'.join(new_lines)
    md = '\n'.join(l if l.strip() else '' for l in md.split('\n'))

    # Normalize excessive blank lines
    md = re.sub(r'\n{3,}', '\n\n', md).strip()
    # Final guard against Vue interpolation outside math (prose / tables)
    md = re.sub(r'\{\{', '{ {', md)
    md = re.sub(r'\}\}', '} }', md)

    # Assemble final Markdown with frontmatter + title + GitHub header bar
    title_yaml = title.replace('"', r'\"')
    parts = [
        '---',
        f'title: "{title_yaml}"',
        '---',
        '',
        f'# {title}',
        '',
    ]
    if header_bar:
        parts.extend([header_bar, ''])
    parts.append(md)
    parts.append('')
    return '\n'.join(parts), stats

if __name__ == '__main__':
    import sys, json
    tex_p = Path(sys.argv[1])
    out_md = Path(sys.argv[2])
    assets_d = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    md_mode = sys.argv[4] if len(sys.argv) > 4 else 'questions'
    md_text, st = convert_tex_to_markdown(tex_p, assets_out_dir=assets_d, mode=md_mode)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(md_text, encoding='utf-8')
    print(json.dumps({"out": str(out_md), "len": len(md_text), **st}, ensure_ascii=False))
