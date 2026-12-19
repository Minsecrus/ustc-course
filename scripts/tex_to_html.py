"""Unit .tex -> VitePress page body, using pandoc as the LaTeX parser.

convert_tex_to_page(tex_path, mode, assets_out_dir, assets_url_prefix, tikz_cache_dir, title_fallback, header_bar)
  -> (markdown_text, stats)

Pipeline
  1. read unit .tex, keep body; resolve exam mode (questions | answers | full) on examq/examans;
  2. stash verbatim-like blocks, strip comments;
  3. render TikZ / circuitikz / tikzcd blocks (and macros that expand to them) to SVG -> placeholders;
  4. stash math (so text-only rewrites never touch it);
  5. text rewrites pandoc does not handle well (list labels, resizebox, diagbox, proof, \\ce, ...);
  6. pandoc -f latex -t html5 with the unit's own macro definitions;
  7. post-process HTML: math -> <span class="tex-math"> (rendered by KaTeX in the browser),
     blanks, circled numbers, placeholders; split top-level headings into markdown headings;
     wrap HTML in <div class="exam-body" v-pre> blocks (no blank lines inside).
"""
import html as htmlmod
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from tex_to_md import (STANDALONE_HEADER, apply_exam_mode, expand_unit_macros, extract_exam_title,  # noqa: F401
                       parse_unit_macros, read_balanced_braces, render_tikz_to_svg, strip_comments,
                       unit_extra_preamble, _DRAWING)

PANDOC = shutil.which('pandoc') or r'C:\Users\29728\AppData\Local\Microsoft\WinGet\Packages\JohnMacFarlane.Pandoc_Microsoft.Winget.Source_8wekyb3d8bbwe\pandoc-3.10\pandoc.exe'
ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / '_latex_unified_preamble.tex').read_text(encoding='utf-8')

# template macro / theorem definitions handed to pandoc
TEMPLATE_DEFS = '\n'.join(
    ln for ln in TEMPLATE.splitlines()
    if (ln.startswith('\\providecommand') or ln.startswith('\\newtheorem'))
    and not ln.startswith('\\providecommand{\\Exam')
).replace('\\providecommand{\\score}[1]{\\hfill\\mbox{\\textnormal{（#1分）}}}', '\\newcommand{\\score}[1]{（#1分）}')

VERB_ENVS = ('verbatim', 'verbatim*', 'lstlisting', 'Verbatim', 'minted', 'alltt')
MATH_ENVS = ('equation', 'equation*', 'align', 'align*', 'gather', 'gather*', 'multline', 'multline*',
             'flalign', 'flalign*', 'alignat', 'alignat*', 'eqnarray', 'eqnarray*', 'displaymath', 'math')

CIRCLED = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳'
CN_NUM = '零一二三四五六七八九十'


def cn_number(n: int) -> str:
    if n <= 10:
        return CN_NUM[n]
    if n < 20:
        return '十' + (CN_NUM[n - 10] if n > 10 else '')
    if n >= 100:
        return str(n)
    t, u = divmod(n, 10)
    return CN_NUM[t] + '十' + (CN_NUM[u] if u else '')


def roman(n: int) -> str:
    vals = [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'),
            (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    out = ''
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


class Stash:
    def __init__(self, tag):
        self.tag = tag
        self.items = []

    def put(self, s):
        self.items.append(s)
        return f'{self.tag}{len(self.items) - 1:05d}X'

    def restore(self, text, fn=None):
        pat = re.compile(re.escape(self.tag) + r'(\d{5})X')
        for _ in range(3):
            text = pat.sub(lambda m: (fn(self.items[int(m.group(1))]) if fn else self.items[int(m.group(1))]), text)
        return text


# ---------------------------------------------------------------- list labels
def _split_opts(opts: str):
    parts, depth, cur = [], 0, ''
    for ch in opts:
        if ch in '{[':
            depth += 1
        elif ch in '}]':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    kv = {}
    for p in parts:
        if '=' in p:
            k, v = p.split('=', 1)
            v = v.strip()
            if v.startswith('{') and v.endswith('}'):
                v = v[1:-1]
            kv[k.strip()] = v
        else:
            kv.setdefault('_short', p.strip())
    return kv


def _short_label(short: str):
    # enumerate-package style: (a)  i.  A)  1.  (I)
    m = re.match(r'^(.*?)([aAiI1])(.*)$', short)
    if not m:
        return None
    ctr = {'a': r'\alph*', 'A': r'\Alph*', 'i': r'\roman*', 'I': r'\Roman*', '1': r'\arabic*'}[m.group(2)]
    return m.group(1) + ctr + m.group(3)


def _fmt_label(fmt: str, n: int) -> str:
    rep = {
        r'\arabic*': str(n), r'\alph*': chr(96 + n) if n <= 26 else str(n),
        r'\Alph*': chr(64 + n) if n <= 26 else str(n), r'\roman*': roman(n), r'\Roman*': roman(n).upper(),
        r'\chinese*': cn_number(n), r'\cnum*': CIRCLED[n - 1] if 0 < n <= 20 else f'({n})',
    }
    s = fmt
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r'\\textcircled\{\s*(?:\\(?:small|footnotesize|scriptsize)\s*)?(\d{1,2})\s*\}',
               lambda m: CIRCLED[int(m.group(1)) - 1] if 0 < int(m.group(1)) <= 20 else m.group(1), s)
    s = re.sub(r'\\(?:bfseries|upshape|normalfont|itshape|rmfamily|sffamily|mdseries|small|footnotesize|large|Large)\b\s*', '', s)
    s = re.sub(r'\\(?:hspace|hskip)\*?\{[^{}]*\}', '', s)
    s = re.sub(r'\\(?:textbf|textrm|textup|textnormal|mbox)\{([^{}]*)\}', r'\1', s)
    return s.strip()


def convert_lists(text: str, setlist_defaults: dict) -> str:
    """enumerate/itemize -> description with explicit labels (pandoc drops custom labels)."""
    tok = re.compile(r'\\begin\{(enumerate|itemize)\}(\s*\[[^\[\]]*(?:\[[^\]]*\][^\[\]]*)*\])?|\\end\{(enumerate|itemize)\}|\\item(?![A-Za-z@])(\s*\[)?')
    out, pos = [], 0
    stack = []
    last_counter = {}
    while True:
        m = tok.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        if m.group(1):
            kind = m.group(1)
            opts = (m.group(2) or '').strip()[1:-1] if m.group(2) else ''
            kv = _split_opts(opts) if opts else {}
            depth = sum(1 for f in stack if f['kind'] == 'enumerate') + 1 if kind == 'enumerate' else len(stack) + 1
            if kind == 'enumerate':
                fmt = kv.get('label') or (_short_label(kv['_short']) if '_short' in kv else None) \
                    or setlist_defaults.get(depth) or setlist_defaults.get(0) \
                    or {1: r'\arabic*.', 2: r'(\alph*)', 3: r'\roman*.', 4: r'\Alph*.'}.get(depth, r'\arabic*.')
                start = int(kv['start']) - 1 if kv.get('start', '').strip().lstrip('-').isdigit() else 0
                if 'resume' in kv or kv.get('_short') == 'resume':
                    start = last_counter.get(depth, 0)
            else:
                fmt = kv.get('label') or '•'
                start = 0
            stack.append({'kind': kind, 'fmt': fmt, 'n': start, 'depth': depth})
            out.append('\\begin{description}')
            pos = m.end()
        elif m.group(3):
            if stack:
                f = stack.pop()
                if f['kind'] == 'enumerate':
                    last_counter[f['depth']] = f['n']
            out.append('\\end{description}')
            pos = m.end()
        else:
            if not stack:
                out.append(m.group(0))
                pos = m.end()
                continue
            f = stack[-1]
            if m.group(4):  # explicit \item[label]
                k = m.end() - 1
                depth, j = 0, k
                while j < len(text):
                    if text[j] == '[':
                        depth += 1
                    elif text[j] == ']':
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                lbl = text[k + 1:j]
                pos = j + 1
            else:
                f['n'] += 1
                lbl = _fmt_label(f['fmt'], f['n']) if f['kind'] == 'enumerate' else _fmt_label(f['fmt'], f['n'])
                pos = m.end()
            out.append('\\item[{' + lbl + '}] ')
    return ''.join(out)


def setlist_defaults_from(pre: str) -> dict:
    d = {}
    for m in re.finditer(r'\\setlist\[enumerate(?:,(\d))?\]\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', pre):
        kv = _split_opts(m.group(2))
        if 'label' in kv:
            d[int(m.group(1)) if m.group(1) else 0] = kv['label']
    return d


# ---------------------------------------------------------------- text rewrites
def unwrap_cmd(text: str, cmd: str, n_skip: int, opt_ok=True) -> str:
    """\\cmd[opt]{a1}..{a_nskip}{BODY} -> BODY"""
    pat = re.compile(r'\\' + cmd + r'(?![A-Za-z@])')
    out, pos = [], 0
    while True:
        m = pat.search(text, pos)
        if not m:
            out.append(text[pos:])
            return ''.join(out)
        out.append(text[pos:m.start()])
        i = m.end()
        ok = True
        while opt_ok and i < len(text) and text[i] in ' [':
            if text[i] == ' ':
                i += 1
                continue
            j = text.find(']', i)
            if j == -1:
                ok = False
                break
            i = j + 1
        args = []
        for _ in range(n_skip + 1):
            while i < len(text) and text[i] in ' \n':
                i += 1
            if i < len(text) and text[i] == '{':
                a, i = read_balanced_braces(text, i)
                args.append(a)
            else:
                ok = False
                break
        if not ok:
            out.append(text[m.start():m.end()])
            pos = m.end()
            continue
        out.append(args[-1])
        pos = i


def replace_macro_calls(text: str, specs: dict, fn) -> str:
    """specs: name -> (n_braced_args, has_optional). Replace each complete call \\name[opt]{a1}..{an} by fn(call)."""
    if not specs:
        return text
    pat = re.compile(r'\\(' + '|'.join(re.escape(n) for n in sorted(specs, key=len, reverse=True)) + r')(?![A-Za-z@])')
    out, pos = [], 0
    while True:
        m = pat.search(text, pos)
        if not m:
            out.append(text[pos:])
            return ''.join(out)
        nargs, has_opt = specs[m.group(1)]
        i = m.end()
        if has_opt:
            k = i
            while k < len(text) and text[k] in ' \t':
                k += 1
            if k < len(text) and text[k] == '[':
                e = text.find(']', k)
                if e != -1:
                    i = e + 1
        ok = True
        for _ in range(nargs):
            k = i
            while k < len(text) and text[k] in ' \t\n':
                k += 1
            if k < len(text) and text[k] == '{':
                _, i = read_balanced_braces(text, k)
            else:
                ok = False
                break
        out.append(text[pos:m.start()])
        if ok:
            out.append(fn(text[m.start():i]))
            pos = i
        else:
            out.append(text[m.start():m.end()])
            pos = m.end()


def simplify_colspec(spec: str) -> str:
    """Reduce a tabular column spec to plain l/c/r (+ |), expanding *{n}{...}. Widths are irrelevant on the web."""
    s = spec
    for _ in range(4):
        s = re.sub(r'\*\{(\d+)\}\{((?:[^{}]|\{[^{}]*\})*)\}', lambda m: m.group(2) * int(m.group(1)), s)
    s = re.sub(r'[<>@!]\{(?:[^{}]|\{[^{}]*\})*\}', '', s)
    s = re.sub(r'[pmbXw]\{[^{}]*\}(?:\{[^{}]*\})?', 'l', s)
    s = re.sub(r'X\b', 'l', s)
    s = re.sub(r'[^lcr|]', '', s)
    return s or 'l'


def simplify_tables(t: str) -> str:
    out, pos = [], 0
    pat = re.compile(r'\\begin\{(tabular\*?|tabularx|longtable|array)\}')
    while True:
        m = pat.search(t, pos)
        if not m:
            out.append(t[pos:])
            break
        out.append(t[pos:m.start()])
        env = m.group(1)
        i = m.end()
        if env in ('tabular*', 'tabularx'):  # width argument
            while i < len(t) and t[i] in ' \n':
                i += 1
            if i < len(t) and t[i] == '{':
                _, i = read_balanced_braces(t, i)
        while i < len(t) and t[i] in ' \n':
            i += 1
        if i < len(t) and t[i] == '[':
            i = t.find(']', i) + 1
        while i < len(t) and t[i] in ' \n':
            i += 1
        if i < len(t) and t[i] == '{':
            spec, i = read_balanced_braces(t, i)
            new_env = 'array' if env == 'array' else 'tabular'
            out.append(f'\\begin{{{new_env}}}{{{simplify_colspec(spec)}}}')
            # rename matching end
            end_pat = f'\\end{{{env}}}'
            j = t.find(end_pat, i)
            if j != -1 and new_env != env:
                t = t[:j] + f'\\end{{{new_env}}}' + t[j + len(end_pat):]
        else:
            out.append(t[m.start():i])
        pos = i
    t = ''.join(out)
    # cells: drop \arraybackslash etc.; multicolumn specs -> plain
    t = re.sub(r'\\(?:arraybackslash|centering|raggedright|raggedleft)(?![A-Za-z])', '', t)
    t = re.sub(r'\\multicolumn\{(\d+)\}\{([^{}]*)\}', lambda m: f'\\multicolumn{{{m.group(1)}}}{{{simplify_colspec(m.group(2))[:1] if simplify_colspec(m.group(2)).strip("|") else "c"}}}', t)
    t = re.sub(r'\\(?:toprule|midrule|bottomrule)(?:\[[^\]]*\])?', r'\\hline', t)
    t = re.sub(r'\\(?:cline|cmidrule(?:\([^)]*\))?)\{[^{}]*\}', '', t)
    t = re.sub(r'\\hhline\{[^{}]*\}', r'\\hline', t)
    t = re.sub(r'\\(?:specialrule|arrayrulecolor|rowcolor|cellcolor)\{[^{}]*\}(?:\{[^{}]*\}\{[^{}]*\})?', '', t)
    return t


def text_rewrites(t: str) -> str:
    t = re.sub(r'^\s*\\ExamHasAnswerstrue\s*$', '', t, flags=re.M)
    # unified annotation / errata macros -> markers that survive pandoc (with inner math converted)
    for macro, tag in (('ExamErrata', 'EXAMERRATA'), ('ExamNote', 'EXAMNOTE'), ('ExamRecallNote', 'EXAMRECALL')):
        out, pos = [], 0
        pat_m = re.compile(r'\\' + macro + r'\s*\{')
        while True:
            mm = pat_m.search(t, pos)
            if not mm:
                out.append(t[pos:])
                break
            inner, end = read_balanced_braces(t, mm.end() - 1)
            out.append(t[pos:mm.start()] + f'{tag}S {inner} {tag}E')
            pos = end
        t = ''.join(out)
    t = re.sub(r'\\ExamIllegible(?:\s*\[([^\]]*)\])?(?![A-Za-z])',
               lambda m: f'EXAMILLEGIBLES {m.group(1)} EXAMILLEGIBLEE' if m.group(1) else 'EXAMILLEGIBLEZERO', t)
    t = re.sub(r'\\ExamNoAns(?![A-Za-z])', 'EXAMNOANSMARK', t)
    # \shortstack{a\\b} inside a table cell: pandoc's row splitter breaks on the inner \\ -> keep both lines in one cell
    t = _brace_cmd(t, r'shortstack(?:\[[^\]]*\])?', lambda x: re.sub(r'\\\\(?:\[[^\]]*\])?', ' / ', x))
    t = simplify_tables(t)
    t = re.sub(r'\\fontsize\{[^{}]*\}\{[^{}]*\}\s*\\selectfont', '', t)
    t = re.sub(r'\\selectfont\b', '', t)
    # fixed-width option boxes (\makebox[0.23\linewidth][l]{A. ...}) -> aligned option cells; marker survives pandoc
    def _optbox(m):
        k = m.end() - 1
        inner, end = read_balanced_braces(t, k)
        return ('OPTBOX' + m.group(1).replace('.', 'D') + 'S', inner, end)
    out, pos = [], 0
    pat = re.compile(r'\\makebox\[\s*(0?\.\d+)\s*\\(?:line|text|column)width\s*\](?:\[[lcr]\])?\s*\{')
    while True:
        m = pat.search(t, pos)
        if not m:
            out.append(t[pos:])
            break
        tag, inner, end = _optbox(m)
        out.append(t[pos:m.start()] + tag + ' ' + inner + ' OPTBOXEND')
        pos = end
    t = ''.join(out)
    for cmd, n in (('resizebox', 2), ('scalebox', 1), ('adjustbox', 1), ('raisebox', 1), ('makebox', 0),
                   ('framebox', 0), ('parbox', 1), ('colorbox', 1), ('mbox', 0), ('hbox', 0), ('textnormal', 0)):
        t = unwrap_cmd(t, cmd, n)
    t = re.sub(r'\\begin\{adjustbox\}\{[^{}]*\}|\\end\{adjustbox\}', '', t)
    t = re.sub(r'\\begin\{(?:multicols)\*?\}\{\d+\}|\\end\{multicols\*?\}', '', t)
    # diagonal header cells
    t = re.sub(r'\\diagbox(?:\[[^\]]*\])?\{([^{}]*)\}\{([^{}]*)\}(?:\{([^{}]*)\})?',
               lambda m: ' / '.join(x for x in m.groups() if x), t)
    t = re.sub(r'\\backslashbox\{([^{}]*)\}\{([^{}]*)\}', r'\1 / \2', t)
    # proof
    t = re.sub(r'\\begin\{proof\}(?:\[([^\]]*)\])?', lambda m: '\n\n\\textbf{' + (m.group(1) or '证明') + '：}', t)
    t = re.sub(r'\\end\{proof\}', lambda m: '\n\n', t)
    # blanks / rules / boxes
    t = re.sub(r'\\rule(?:\[[^\]]*\])?\{[^{}]*\}\{[^{}]*\}', r'\\underline{\\hspace{2cm}}', t)
    t = re.sub(r'\\fbox\{([^{}]*)\}', r'［\1］', t)
    t = re.sub(r'\\(?:checkmark|ding\{51\}|ding\{52\})', '✓', t)
    t = re.sub(r'\\ding\{5[56]\}', '✗', t)
    t = re.sub(r'\\ding\{4[23]\}', '☞', t)
    t = re.sub(r'\\ding\{\d+\}', '', t)
    t = re.sub(r'\\textcircled\{\s*(?:\\(?:small|footnotesize|scriptsize)\s*)?(\d{1,2})\s*\}',
               lambda m: CIRCLED[int(m.group(1)) - 1] if 0 < int(m.group(1)) <= 20 else f'({m.group(1)})', t)
    t = re.sub(r'\\circled\{\s*(\d{1,2})\s*\}', lambda m: CIRCLED[int(m.group(1)) - 1] if 0 < int(m.group(1)) <= 20 else f'({m.group(1)})', t)
    t = re.sub(r'\\circled\{\$([^${}]*)\$\}', r'\\(\\circled{\1}\\)', t)
    # chemistry in text -> math
    t = re.sub(r'\\ce\{', r'\\ensuremath{\\ce{', t)
    t = re.sub(r'(\\ensuremath\{\\ce\{)([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', r'\1\2}}', t)
    # layout noise
    t = re.sub(r'\\(?:renewcommand|setlength|addtolength)\s*\{?\\(?:arraystretch|tabcolsep|baselinestretch|parskip|parindent|columnsep)\}?\s*\{[^{}]*\}', '', t)
    t = re.sub(r'\\(?:linespread|setcounter)\{[^{}]*\}(?:\{[^{}]*\})?', '', t)
    t = re.sub(r'\\(?:centering|raggedright|raggedleft|noindent|par(?![A-Za-z])|allowbreak|smallskip|medskip|bigskip|vfill|hfill|null|relax|newpage|clearpage|pagebreak|nopagebreak|enlargethispage\{[^{}]*\})', lambda m: '\n\n' if m.group(0) == '\\par' else ' ', t)
    t = re.sub(r'\\\\\*\[[^\]]*\]', r'\\\\', t)
    return t


# ---------------------------------------------------------------- math
def stash_math(t: str, st: Stash) -> str:
    envs = '|'.join(re.escape(e) for e in MATH_ENVS)
    pat = re.compile(
        r'\\begin\{(' + envs + r')\}.*?\\end\{\1\}'
        r'|\$\$.*?\$\$'
        r'|(?<!\\)\\\[.*?\\\]'
        r'|(?<!\\)\\\(.*?\\\)'
        r'|(?<!(?<!\\)\\)\$(?:\\.|[^$\\])+?\$', re.S)
    return pat.sub(lambda m: st.put(m.group(0)), t)


XCOLOR_BASE = {'red': '#c00', 'blue': '#1f4fbf', 'green': '#2a8a2a', 'black': '#000', 'gray': '#777', 'grey': '#777',
               'orange': '#d2691e', 'purple': '#7b2d8b', 'brown': '#8b4513', 'cyan': '#0aa', 'magenta': '#b0b',
               'teal': '#088', 'olive': '#880', 'violet': '#7f00ff', 'darkgray': '#555', 'lightgray': '#bbb'}


def _xcolor(spec: str) -> str:
    """'red!75!black' -> a plain CSS color KaTeX accepts."""
    name = spec.split('!')[0].strip()
    return XCOLOR_BASE.get(name, name if re.fullmatch(r'#?[0-9A-Fa-f]{3,6}|[a-z]+', name) else '#c00')


def _brace_cmd(s: str, cmd: str, fn) -> str:
    """Rewrite \\cmd{a} (balanced) via fn(a)."""
    pat = re.compile(r'\\' + cmd + r'(?![A-Za-z@])\s*\{')
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            return ''.join(out)
        out.append(s[pos:m.start()])
        inner, end = read_balanced_braces(s, m.end() - 1)
        out.append(fn(inner))
        pos = end


def fix_math(tex: str) -> str:
    """Make pandoc-emitted TeX friendlier to KaTeX."""
    s = tex
    s = re.sub(r'\\label\{[^{}]*\}', '', s)
    s = re.sub(r'\\(?:hfill|allowbreak|nobreak|displaybreak)(?![A-Za-z])(?:\[\d\])?', '', s)
    s = re.sub(r'\\(?:mbox|textnormal|hbox|textup)\{', r'\\text{', s)
    s = re.sub(r'\\intertext\{', r'\\text{', s)
    s = re.sub(r'\\ensuremath\{', '{', s)
    # KaTeX arrays don't support @{..} / !{..} column glue
    s = re.sub(r'(\\begin\{(?:array|tabular)\}\{)([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}',
               lambda m: m.group(1) + re.sub(r'[@!]\{[^{}]*\}', '', m.group(2)) + '}', s)
    s = s.replace('\\textcelsius', '^\\circ\\mathrm{C}')
    # xcolor mixes ("red!75!black") are not valid KaTeX colors
    s = re.sub(r'\\(textcolor|color)\{([^{}]*)\}', lambda m: f'\\{m.group(1)}{{{_xcolor(m.group(2))}}}', s)
    # font switches inside \text{...}
    s = re.sub(r'\\(?:itshape|upshape|bfseries|mdseries|normalfont|rmfamily|sffamily|ttfamily|small|footnotesize|scriptsize|large|Large)(?![A-Za-z])\s*', '', s)
    # \tilde\mathbf{n} etc.: KaTeX needs braces around a multi-token accent argument
    s = re.sub(r'\\(tilde|hat|bar|vec|dot|ddot|check|breve|acute|grave|widetilde|widehat|overline|underline|mathring)'
               r'\s*(\\(?:mathbf|mathrm|mathit|mathsf|mathcal|mathbb|mathfrak|mathscr|boldsymbol|bm)\s*\{[^{}]*\})',
               r'\\\1{\2}', s)
    # multline -> gathered; flalign -> align; unsupported layout commands
    s = re.sub(r'\\begin\{multline(?:d|\*)?\}(?:\[[^\]]*\])?', r'\\begin{gathered}', s)
    s = re.sub(r'\\end\{multline(?:d|\*)?\}', r'\\end{gathered}', s)
    s = re.sub(r'\\begin\{flalign(\*?)\}', r'\\begin{align\1}', s)
    s = re.sub(r'\\end\{flalign(\*?)\}', r'\\end{align\1}', s)
    s = re.sub(r'\\footnotemark(?:\[[^\]]*\])?', '', s)
    s = re.sub(r'\\reflectbox\{\s*\$?\\ddots\$?\s*\}',
               r'\\mathinner{\\raisebox{1pt}{.}\\mkern2mu\\raisebox{4pt}{.}\\mkern2mu\\raisebox{7pt}{.}}', s)
    # KaTeX lacks \bordermatrix: convert to a labeled array with a vertical/horizontal rule
    while '\\bordermatrix' in s:
        mb = re.search(r'\\bordermatrix\s*\{', s)
        if not mb:
            break
        inner, end = read_balanced_braces(s, mb.end() - 1)
        rows = [r.strip() for r in re.split(r'\\cr\b|\\\\', inner) if r.strip()]
        ncols = max((r.count('&') for r in rows), default=0)
        spec = 'c|' + 'c' * ncols
        out_rows = []
        for idx, r in enumerate(rows):
            out_rows.append(r + r' \\')
            if idx == 0:
                out_rows.append(r'\hline')
        s = s[:mb.start()] + f'\\begin{{array}}{{{spec}}}\n' + '\n'.join(out_rows) + '\n\\end{array}' + s[end:]
    # KaTeX lacks \multicolumn / \multirow inside math arrays: expand into plain cells
    def _expand_mc(src):
        pat = re.compile(r'\\multicolumn\{(\d+)\}\{[^{}]*\}\s*\{')
        while True:
            mm = pat.search(src)
            if not mm:
                return src
            n = int(mm.group(1))
            inner, end = read_balanced_braces(src, mm.end() - 1)
            inner = re.sub(r'\\multirow\{[^{}]*\}\{[^{}]*\}\s*\{((?:[^{}]|\{[^{}]*\})*)\}', r'\1', inner).replace('$', '').strip()
            cells = [''] * n
            if inner:
                cells[n // 2] = inner
            src = src[:mm.start()] + ' & '.join(cells) + src[end:]
    s = _expand_mc(s)
    # \frac1\mathrm{e} -> \frac1{\mathrm{e}} (KaTeX needs a braced multi-token argument)
    s = re.sub(r'\\(d?frac|tfrac)\s*(\d|[A-Za-z]|\{[^{}]*\})\s*(\\(?:mathrm|mathbf|mathit|mathcal|mathbb|operatorname)\s*\{[^{}]*\})',
               r'\\\1\2{\3}', s)
    # prime directly after \, inside a group ("\vec{s}\,'") trips KaTeX
    s = re.sub(r"\\,\s*'", "'", s)
    s = re.sub(r'\\(?:renewcommand|setlength)\s*\{?\\(?:arraystretch|arraycolsep|tabcolsep|CancelColor)\}?\s*\{(?:[^{}]|\{[^{}]*\})*\}', '', s)
    s = re.sub(r'\\sideset\{\}\{([^{}]*)\}\s*\\(sum|prod)', r'\\\2\1', s)
    s = re.sub(r'\\x(Long|long)(rightarrow|leftarrow|leftrightarrow)', lambda m: '\\x' + {'rightarrow': 'Rightarrow', 'leftarrow': 'Leftarrow', 'leftrightarrow': 'Leftrightarrow'}[m.group(2)] if m.group(1) == 'Long' else '\\x' + m.group(2), s)
    s = re.sub(r'\\vec\s*s\\,\'', r"\\vec{s}\\,'", s)
    # siunitx inside math
    s = _brace_cmd(s, 'si', lambda u: r'\mathrm{' + u.replace('\\micro', 'μ').replace('\\ohm', 'Ω').replace('\\kilo', 'k').replace('\\milli', 'm').replace('\\mega', 'M').replace('\\per', '/').replace('\\', '') + '}')
    # hand-made "đ" (inexact differential) built from \mathchoice{\raisebox{..}{\rule..}}...
    m = re.search(r'\\mathord\{\\mathrm\{d\}\\mkern-?[\d.]+mu\\mathchoice', s)
    while m:
        j = m.end()
        for _ in range(4):
            while j < len(s) and s[j] in ' \n':
                j += 1
            if j < len(s) and s[j] == '{':
                _, j = read_balanced_braces(s, j)
        if j < len(s) and s[j] == '}':
            j += 1
        s = s[:m.start()] + r'\text{đ}' + s[j:]
        m = re.search(r'\\mathord\{\\mathrm\{d\}\\mkern-?[\d.]+mu\\mathchoice', s)
    s = re.sub(r'\\text\{đ\}\\mkern\s*-?[\d.]+mu\s*\}', r'\\text{đ}', s)
    # "\,^\circ" (superscript on a spacing command) -> attach to an empty group
    s = re.sub(r'\\([,;:! ])\s*\^', r'\\\1{}^', s)
    # KaTeX allows one \tag per display: per-row tags in multi-row envs become a right column
    if re.search(r'\\begin\{(?:align|gather|multline|flalign|alignat|eqnarray|gathered|aligned)', s) and len(re.findall(r'\\tag\*?\{', s)) > 1:
        s = _brace_cmd(s, 'tag\\*', lambda x: r'\qquad\text{' + x + '}')
        s = _brace_cmd(s, 'tag', lambda x: r'\qquad\text{(' + x + ')}')
    s = re.sub(r'\\(?:nonumber|notag)(?![A-Za-z])', '', s)
    s = re.sub(r'\\qedhere(?![A-Za-z])', '', s)
    # mhchem: \\ce is math-only in KaTeX; wrapping keeps it valid inside \\text{..} too
    s = _brace_cmd(s, 'ce', lambda x: r'\text{$\ce{' + x + '}$}')
    return s


# ---------------------------------------------------------------- HTML post-processing
class _Depth(HTMLParser):
    VOID = {'br', 'img', 'hr', 'meta', 'input', 'col', 'wbr', 'source', 'area', 'base', 'link', 'param', 'track', 'embed'}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.top_headings = []  # (line, col, level)

    def handle_starttag(self, tag, attrs):
        if tag in ('h2', 'h3') and self.depth == 0:
            self.top_headings.append((*self.getpos(), tag))
        if tag not in self.VOID:
            self.depth += 1

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            self.depth = max(0, self.depth - 1)


BLOCK_TAGS = ('div', 'table', 'dl', 'ol', 'ul', 'pre', 'blockquote', 'figure', 'section', 'h1', 'h2', 'h3', 'h4', 'hr')


def fix_block_in_p(h: str) -> str:
    """HTML forbids block elements inside <p>; browsers auto-close the <p>, but Vue's template
    compiler errors on the resulting stray </p>. Close/reopen paragraphs around block elements,
    and turn the tex-display math span into a div when it sits alone."""
    tok = re.compile(r'<(/?)([a-zA-Z0-9]+)\b[^>]*?(/?)>')
    out, stack = [], []
    pos = 0
    for m in tok.finditer(h):
        out.append(h[pos:m.start()])
        pos = m.end()
        closing, tag, selfclose = m.group(1) == '/', m.group(2).lower(), m.group(3) == '/'
        if tag in ('br', 'img', 'hr', 'col', 'wbr', 'input', 'source') or selfclose:
            if tag == 'hr' and 'p' in stack:
                while stack and stack[-1] != 'p':
                    out.append(f'</{stack.pop()}>')
                stack.pop()
                out.append('</p>' + m.group(0) + '<p>')
                stack.append('p')
                continue
            out.append(m.group(0))
            continue
        if not closing:
            if tag in BLOCK_TAGS and 'p' in stack:
                # close inline elements and the paragraph, emit block, reopen nothing
                reopen = []
                while stack and stack[-1] != 'p':
                    t = stack.pop()
                    out.append(f'</{t}>')
                    reopen.append(t)
                stack.pop()
                out.append('</p>')
                stack.append(('reopen-p', reopen))
            if tag == 'p' and any(isinstance(x, str) and x == 'p' for x in stack):
                while stack and stack[-1] != 'p':
                    out.append(f'</{stack.pop()}>')
                stack.pop()
                out.append('</p>')
            out.append(m.group(0))
            stack.append(tag)
            continue
        # closing tag
        if tag == 'p' and 'p' not in [x for x in stack if isinstance(x, str)]:
            continue  # stray </p> after we already closed it
        while stack:
            top = stack.pop()
            if isinstance(top, tuple):
                continue
            out.append(f'</{top}>')
            if top == tag:
                break
        if tag in BLOCK_TAGS and stack and isinstance(stack[-1], tuple):
            _, reopen = stack.pop()
            out.append('<p>')
            stack.append('p')
            for t in reversed(reopen):
                out.append(f'<{t}>')
                stack.append(t)
    out.append(h[pos:])
    res = ''.join(out)
    res = re.sub(r'<p>\s*</p>', '', res)
    return res


def html_to_blocks(h: str):
    """Split pandoc HTML into ('html', chunk) and ('heading', level, text) at top-level simple headings."""
    p = _Depth()
    p.feed(h)
    lines = h.split('\n')
    # map (line, col) to absolute offsets
    offs = [0]
    for ln in lines:
        offs.append(offs[-1] + len(ln) + 1)
    blocks, last = [], 0
    for (line, col, tag) in p.top_headings:
        start = offs[line - 1] + col
        m = re.compile(r'<' + tag + r'\b[^>]*>(.*?)</' + tag + r'>', re.S).match(h, start)
        if not m:
            continue
        inner = m.group(1)
        plain = re.sub(r'<(/?)(strong|em|span)(?:\s[^>]*)?>', '', inner)
        if '<' in plain or re.search(r'[\\*_`\[\]$]', htmlmod.unescape(plain)) or 'tex-math' in inner:
            continue  # keep complex headings as HTML
        blocks.append(('html', h[last:start]))
        blocks.append(('heading', 2 if tag == 'h2' else 3, htmlmod.unescape(plain).strip()))
        last = m.end()
    blocks.append(('html', h[last:]))
    return blocks


def no_blank_lines(chunk: str) -> str:
    out = []
    in_pre = False
    for ln in chunk.split('\n'):
        if '<pre' in ln:
            in_pre = True
        if not ln.strip():
            if in_pre:
                out.append('\u200b')
            continue
        out.append(ln)
        if '</pre>' in ln:
            in_pre = False
    return '\n'.join(out)


# ---------------------------------------------------------------- main entry
def convert_tex_to_page(tex_path: Path, mode: str = 'questions', assets_out_dir: Path | None = None,
                        assets_url_prefix: str = '/assets', tikz_cache_dir: Path | None = None,
                        fallback_title: str | None = None, header_bar: str | None = None,
                        svg_prefix: str | None = None):
    raw = tex_path.read_text(encoding='utf-8', errors='replace')
    extra_pre = unit_extra_preamble(raw)
    i0 = raw.find('\\begin{document}')
    i1 = raw.rfind('\\end{document}')
    body = raw[i0 + len('\\begin{document}'):i1 if i1 > 0 else None]
    has_ans = bool(re.search(r'^\s*\\ExamHasAnswerstrue', raw, re.M))
    stats = {'tikz_rendered': 0, 'tikz_failed': 0, 'img_copied': 0, 'pandoc_warnings': []}
    svg_stem = svg_prefix or tex_path.stem

    # verbatim first (comments inside must survive)
    vst = Stash('VERBPH')
    venv = '|'.join(re.escape(e) for e in VERB_ENVS)
    body = re.sub(r'\\begin\{(' + venv + r')\}(?:\[[^\]]*\])?.*?\\end\{\1\}', lambda m: vst.put(m.group(0)), body, flags=re.S)
    body = re.sub(r'\\verb(\S)(.*?)\1', lambda m: vst.put(m.group(0)), body)
    body = strip_comments(body)
    # unit-defined list wrappers: \newenvironment{stmts}{\begin{enumerate}[...]}{\end{enumerate}}
    for en, bopen, bclose in re.findall(
            r'\\newenvironment\{(\w+)\}\{(\\begin\{(?:enumerate|itemize)\}(?:\[[^\]]*\])?)\}\{(\\end\{(?:enumerate|itemize)\})\}',
            extra_pre):
        body = body.replace('\\begin{' + en + '}', bopen).replace('\\end{' + en + '}', bclose)
    body = apply_exam_mode(body, mode, has_ans)
    if mode == 'full':
        body = body.replace('\\textbf{【解答】}', '\\textbf{【解答】}\\ ')
    exam_title, body = extract_exam_title(body)

    # figures
    fst = Stash('FIGPH')
    fig_idx = 0
    tikz_pat = re.compile(r'\\begin\{(tikzpicture|circuitikz|tikzcd)\}(.*?)\\end\{\1\}', re.S)

    def render_fig(code, cls='tikz-fig'):
        nonlocal fig_idx
        fig_idx += 1
        if assets_out_dir is not None:
            svg_name = f'{svg_stem}-fig-{fig_idx:02d}.svg'
            ok = render_tikz_to_svg(code, assets_out_dir / svg_name, cache_dir=tikz_cache_dir, extra_preamble=extra_pre)
            if ok:
                stats['tikz_rendered'] += 1
                url = f'{assets_url_prefix.rstrip("/")}/{svg_name}'
                return fst.put(f'<span class="{cls}"><img src="{url}" alt="图 {fig_idx}" loading="lazy" /></span>')
            stats['tikz_failed'] += 1
        return fst.put(f'<span class="tikz-missing">［图 {fig_idx}：见 PDF］</span>')

    def handle_tikz(m):
        return render_fig(m.group(0))

    unit_macros = parse_unit_macros(extra_pre)
    for name, (nargs, default, mbody) in unit_macros.items():
        if nargs == 0 and _DRAWING.search(mbody) and re.search(r'\\begin\{(?:tikzpicture|circuitikz)\}', mbody):
            body = re.sub(r'\\' + re.escape(name) + r'(?![A-Za-z@])', lambda m, b=mbody: b, body)
    body = tikz_pat.sub(handle_tikz, body)

    # chemfig structures outside tikzpicture (bare \\chemfig or unit macros wrapping it) -> inline SVG
    if '\\chemfig' in body or any('\\chemfig' in v[2] for v in unit_macros.values()):
        # box wrappers (\\fitw{..} = \\adjustbox{max width=..}{#1}): pandoc drops \\adjustbox, so expand them here
        boxm = {k: v for k, v in unit_macros.items()
                if re.search(r'\\(?:adjustbox|resizebox|scalebox)(?![A-Za-z])', v[2]) and not _DRAWING.search(v[2])}
        if boxm:
            body = expand_unit_macros(body, boxm)
        chem = {k: (v[0] - (v[1] is not None), v[1] is not None) for k, v in unit_macros.items() if '\\chemfig' in v[2]}
        chem['chemfig'] = (1, True)
        chem_re = re.compile(r'\\(?:' + '|'.join(re.escape(n) for n in sorted(chem, key=len, reverse=True)) + r')(?![A-Za-z@])')
        # a math macro (reaction arrow etc.) with a structure in its arguments -> render the whole call
        wrap = {k: (v[0] - (v[1] is not None), v[1] is not None) for k, v in unit_macros.items()
                if k not in chem and k not in boxm and not _DRAWING.search(v[2]) and v[0] - (v[1] is not None) > 0}
        body = replace_macro_calls(body, wrap, lambda c: render_fig(c, 'tikz-fig chem') if chem_re.search(c) else c)
        body = replace_macro_calls(body, chem, lambda c: render_fig(c, 'tikz-fig chem'))

    def handle_inc(m):
        nonlocal fig_idx
        fig_idx += 1
        rel = m.group(1).strip()
        cand = tex_path.parent / rel
        if not cand.exists():
            for ext in ('.png', '.jpg', '.jpeg', '.svg', '.pdf'):
                if (tex_path.parent / (rel + ext)).exists():
                    cand = tex_path.parent / (rel + ext)
                    break
        if assets_out_dir is not None and cand.exists() and cand.suffix.lower() in ('.png', '.jpg', '.jpeg', '.svg'):
            assets_out_dir.mkdir(parents=True, exist_ok=True)
            img_name = f'{svg_stem}-img-{fig_idx:02d}{cand.suffix.lower()}'
            shutil.copy2(cand, assets_out_dir / img_name)
            stats['img_copied'] += 1
            url = f'{assets_url_prefix.rstrip("/")}/{img_name}'
            return fst.put(f'<span class="tikz-fig"><img src="{url}" alt="图 {fig_idx}" loading="lazy" /></span>')
        return fst.put(f'<span class="tikz-missing">［插图 {fig_idx}：见 PDF］</span>')

    body = re.sub(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', handle_inc, body)

    # unit macros that wrap a tabular (option grids like \opts{..}{..}): expand so simplify_tables sees them
    tabm = {k: v for k, v in unit_macros.items() if '\\begin{tabular' in v[2] and not _DRAWING.search(v[2])}
    if tabm:
        body = expand_unit_macros(body, tabm)

    # math out of the way, then text rewrites + list labels
    mst = Stash('MATHPH')
    body = stash_math(body, mst)
    body = text_rewrites(body)
    body = convert_lists(body, setlist_defaults_from(extra_pre))
    body = mst.restore(body)
    body = vst.restore(body)

    # unit macro definitions for pandoc (skip drawing macros)
    defs = []
    for name, (nargs, default, mbody) in unit_macros.items():
        if _DRAWING.search(mbody) or name in ('score', 'thefootnote', 'ExamTitle'):
            continue
        mbody = re.sub(r'\\\\\*?(?:\[[^\]]*\])?', r'\\newline ', mbody)  # "\\*[2pt]" -> line break
        sig = f'[{nargs}]' if nargs else ''
        if default is not None:
            sig += f'[{default}]'
        defs.append(f'\\newcommand{{\\{name}}}{sig}{{{mbody}}}')
    doc = ('\\documentclass{article}\n' + TEMPLATE_DEFS + '\n' + '\n'.join(defs) +
           '\n\\begin{document}\n' + body + '\n\\end{document}\n')
    r = subprocess.run([PANDOC, '-f', 'latex', '-t', 'html5', '--wrap=none', '--mathjax',
                        '--shift-heading-level-by=1', '--verbose'],
                       input=doc, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
    if r.returncode != 0:
        raise RuntimeError(f'pandoc failed: {r.stderr[-500:]}')
    stats['pandoc_warnings'] = [ln for ln in r.stderr.splitlines() if 'Skipped' in ln or 'WARNING' in ln][:50]
    # pandoc silently drops a whole environment it cannot parse (e.g. unbalanced \begin/\end): fail loudly
    # (a skipped multi-line '\begin{env}\n...' means the whole block was lost, not just one token)
    dropped = re.findall(r"Skipped '\\begin\{(description|center|tabular|minipage|figure|quote)\}[^'\n]*\n", r.stderr)
    if dropped:
        raise RuntimeError(f'pandoc dropped a \\begin{{{dropped[0]}}} block (unparsable input)')
    h = r.stdout

    # ---- HTML post-processing
    def math_span(m):
        disp = m.group(1) == 'display'
        tex = htmlmod.unescape(m.group(2))
        tex = tex[2:-2] if (tex.startswith('\\(') or tex.startswith('\\[')) else tex
        tex = fix_math(tex)
        cls = 'tex-math tex-display' if disp else 'tex-math'
        return f'<span class="{cls}">{htmlmod.escape(tex, quote=False)}</span>'

    h = re.sub(r'<span class="math (inline|display)">(.*?)</span>', math_span, h, flags=re.S)
    # blanks: pandoc drops \hspace inside \underline -> empty <u>
    h = re.sub(r'<u>\s*</u>', '<span class="blank"></span>', h)
    h = re.sub(r'(\d{1,2})\u20dd', lambda m: CIRCLED[int(m.group(1)) - 1] if 0 < int(m.group(1)) <= 20 else m.group(0), h)
    h = h.replace('<dl>', '<dl class="exam-list">')
    h = fst.restore(h)
    # option cells: width as a fraction of the line, min-width so they wrap on phones
    h = re.sub(r'OPTBOX0?D(\d+)S\s*(.*?)\s*OPTBOXEND',
               lambda m: f'<span class="opt" style="width:{float("0." + m.group(1)) * 100:.0f}%">{m.group(2)}</span>',
               h, flags=re.S)
    h = re.sub(r'(</span>)\s+(<span class="opt")', r'\1\2', h)  # no gap between cells (widths add up to ~100%)
    # unified annotation / errata macros
    h = re.sub(r'EXAMERRATAS\s*(.*?)\s*EXAMERRATAE', r'<span class="exam-errata">（勘误：\1）</span>', h, flags=re.S)
    h = re.sub(r'EXAMNOTES\s*(.*?)\s*EXAMNOTEE', r'<span class="exam-note">（注：\1）</span>', h, flags=re.S)
    h = re.sub(r'EXAMRECALLS\s*(.*?)\s*EXAMRECALLE', r'<span class="exam-recall-note">（回忆版注：\1）</span>', h, flags=re.S)
    h = re.sub(r'EXAMILLEGIBLES\s*(.*?)\s*EXAMILLEGIBLEE', r'<span class="exam-illegible">[原卷字迹不清：\1]</span>', h, flags=re.S)
    h = h.replace('EXAMILLEGIBLEZERO', '<span class="exam-illegible">[原卷字迹不清]</span>')
    h = h.replace('EXAMNOANSMARK', '<span class="exam-no-ans">（暂无对应参考解答。）</span>')
    # a figure alone in a paragraph -> block figure
    h = re.sub(r'<p>\s*(<span class="tikz-fig[^"]*"><img [^<>]*/></span>)\s*</p>', r'<div class="tikz-fig-block">\1</div>', h)
    h = fix_block_in_p(h)

    # ---- title
    title = fallback_title or tex_path.stem
    if exam_title:
        title = exam_title + ('参考解答' if mode == 'answers' else ('及参考解答' if (mode == 'full' and has_ans) else ''))

    parts = ['---', f'title: "{title}"', '---', '', f'# {title}', '']
    if header_bar:
        parts += [header_bar, '']
    for b in html_to_blocks(h):
        if b[0] == 'heading':
            parts += ['#' * b[1] + ' ' + b[2], '']
        else:
            chunk = no_blank_lines(b[1].strip())
            if chunk:
                parts += ['<div class="exam-body" v-pre>', chunk, '</div>', '']
    md = '\n'.join(parts)
    return md, stats
