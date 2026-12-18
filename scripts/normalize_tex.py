"""Rewrite an existing .tex onto the unified preamble, preserving needed custom definitions.

Usage: python scripts/normalize_tex.py <in.tex> <out.tex> [--title "统一标题"]

- Body (\\begin{document}..\\end{document}) is kept verbatim (only page-style commands removed).
- From the old preamble we keep: custom macro/environment definitions, \\usetikzlibrary, \\tikzset,
  \\pgfplotsset, \\DeclareMathOperator, \\newtheorem (if not already in template), \\usepackage of
  packages not in the template and not banned.
- If --title is given, a leading title block is replaced by the unified one-line title
  (best-effort; the caller must still review the head of the body).
Prints a JSON report of what was kept/dropped.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / '_latex_unified_preamble.tex').read_text(encoding='utf-8').rstrip() + '\n'

TEMPLATE_PKGS = set()
for m in re.finditer(r'\\usepackage(?:\[[^\]]*\])?\{([^}]*)\}', TEMPLATE):
    TEMPLATE_PKGS.update(p.strip() for p in m.group(1).split(','))
TEMPLATE_PKGS.update({'ctex', 'ctexart'})
BANNED_PKGS = {'geometry', 'fancyhdr', 'xeCJK', 'fontspec', 'ctex', 'hyperref', 'titlesec', 'lastpage',
               'setspace', 'times', 'mathptmx', 'newtxtext', 'newtxmath', 'CJKutf8', 'CJK', 'fontenc',
               'inputenc', 'microtype', 'zhnumber', 'indentfirst', 'parskip', 'titling', 'sectsty',
               'unicode-math', 'lmodern', 'palatino', 'mathpazo', 'charter', 'fourier', 'kpfonts', 'libertine'}
TEMPLATE_CMDS = set(re.findall(r'\\providecommand\{\\([A-Za-z]+)\}', TEMPLATE))
TEMPLATE_THMS = set(re.findall(r'\\newtheorem\{([A-Za-z*]+)\}', TEMPLATE))


def read_group(s: str, i: int):
    """s[i] must be '{' or '['; return end index (exclusive) of the balanced group."""
    open_c = s[i]
    close_c = '}' if open_c == '{' else ']'
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == open_c:
            depth += 1
        elif c == close_c:
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def strip_comments(s: str) -> str:
    out = []
    for ln in s.splitlines():
        res = []
        i = 0
        while i < len(ln):
            if ln[i] == '\\' and i + 1 < len(ln):
                res.append(ln[i:i + 2])
                i += 2
                continue
            if ln[i] == '%':
                break
            res.append(ln[i])
            i += 1
        out.append(''.join(res))
    return '\n'.join(out)


KEEP_CMDS = ['newcommand', 'renewcommand', 'providecommand', 'DeclareMathOperator', 'newenvironment',
             'renewenvironment', 'newtheorem', 'theoremstyle', 'usetikzlibrary', 'tikzset', 'pgfplotsset',
             'def', 'let', 'newcounter', 'DeclarePairedDelimiter', 'newcolumntype', 'circuitikzset',
             'ctikzset', 'usepackage', 'RequirePackage', 'newlength', 'tcbuselibrary', 'newtcolorbox',
             'definecolor', 'lstset', 'lstdefinestyle', 'NewDocumentCommand', 'DeclareDocumentCommand',
             'newif', 'makeatletter', 'makeatother', 'SetLabelAlign', 'newlist', 'setlist', 'DeclareSIUnit',
             'sisetup', 'everymath', 'newsavebox']


def extract_statements(pre: str):
    """Yield (cmd, text) for top-level preamble statements we care about."""
    pre = strip_comments(pre)
    i = 0
    n = len(pre)
    while i < n:
        m = re.compile(r'\\([A-Za-z@]+)\*?').match(pre, i)
        if not m:
            i += 1
            continue
        cmd = m.group(1)
        j = m.end()
        if cmd not in KEEP_CMDS:
            i = j
            continue
        if cmd in ('makeatletter', 'makeatother', 'theoremstyle'):
            if cmd == 'theoremstyle':
                while j < n and pre[j] in ' \t':
                    j += 1
                if j < n and pre[j] == '{':
                    j = read_group(pre, j)
            yield cmd, pre[i:j]
            i = j
            continue
        if cmd in ('def',):
            # \def\name#1#2{...}
            k = j
            while k < n and pre[k] != '{':
                k += 1
            if k < n:
                k = read_group(pre, k)
            yield cmd, pre[i:k]
            i = k
            continue
        if cmd == 'let':
            k = pre.find('\n', j)
            k = n if k == -1 else k
            yield cmd, pre[i:k]
            i = k
            continue
        if cmd in ('newif', 'newlength', 'newsavebox', 'newcounter') and j < n and pre[j] == '\\':
            k = j + 1
            while k < n and pre[k].isalpha():
                k += 1
            yield cmd, pre[i:k]
            i = k
            continue
        # consume a sequence of {..} / [..] groups (with whitespace between)
        k = j
        groups = 0
        while True:
            t = k
            while t < n and pre[t] in ' \t\r\n':
                t += 1
            if t < n and pre[t] in '{[':
                if pre[t] == '{':
                    groups += 1
                k = read_group(pre, t)
                if cmd in ('usepackage', 'RequirePackage', 'usetikzlibrary', 'tikzset', 'pgfplotsset',
                           'sisetup', 'lstset', 'tcbuselibrary', 'definecolor', 'setlist', 'circuitikzset',
                           'ctikzset', 'DeclareSIUnit', 'newcolumntype', 'newlist', 'SetLabelAlign',
                           'DeclarePairedDelimiter', 'newtheorem', 'DeclareMathOperator',
                           'newtcolorbox', 'lstdefinestyle', 'everymath', 'counter') and pre[t] == '{':
                    pass
                continue
            if t < n and pre[t] == '\\' and groups == 0 and cmd in ('newcommand', 'renewcommand', 'providecommand',
                                                                     'DeclareMathOperator', 'NewDocumentCommand',
                                                                     'DeclareDocumentCommand'):
                # \newcommand\foo{...}
                u = t + 1
                while u < n and pre[u].isalpha():
                    u += 1
                k = u
                groups += 1
                continue
            break
        yield cmd, pre[i:k]
        i = k


def squash(s: str) -> str:
    return re.sub(r'\s+', '', s)


def def_body(t: str) -> str:
    """Return the replacement text of a \\newcommand-like statement (last balanced {...})."""
    t = t.strip()
    if not t.endswith('}'):
        return t
    depth = 0
    for i in range(len(t) - 1, -1, -1):
        c = t[i]
        if c == '}' and (i == 0 or t[i - 1] != '\\'):
            depth += 1
        elif c == '{' and (i == 0 or t[i - 1] != '\\'):
            depth -= 1
            if depth == 0:
                return t[i + 1:-1]
    return t


TEMPLATE_DEFS = {}
for _m in re.finditer(r'^\\providecommand\{\\([A-Za-z]+)\}(?:\[\d\])?(.*)$', TEMPLATE, re.M):
    TEMPLATE_DEFS[_m.group(1)] = def_body('x' + _m.group(2))
TEMPLATE_SQUASHED = {squash(ln) for ln in TEMPLATE.splitlines() if ln.strip() and not ln.strip().startswith('%')}


def cmd_name(text: str):
    m = re.match(r'\\[A-Za-z]+\*?\s*\{?\s*\\([A-Za-z@]+)', text)
    return m.group(1) if m else None


def normalize(old: str, title: str | None = None):
    rep = {'kept': [], 'dropped': [], 'title_replaced': False}
    m = re.search(r'\\begin\{document\}', old)
    if not m:
        raise SystemExit('no \\begin{document}')
    pre, body = old[:m.start()], old[m.end():]
    me = body.rfind('\\end{document}')
    if me != -1:
        body = body[:me]
    extra = []
    for cmd, text in extract_statements(pre):
        t = text.strip()
        if cmd in ('usepackage', 'RequirePackage'):
            pk = re.search(r'\{([^}]*)\}', t)
            if not pk:
                continue
            pkgs = [p.strip() for p in pk.group(1).split(',') if p.strip()]
            opts = re.match(r'\\(?:usepackage|RequirePackage)\s*(\[[^\]]*\])?', t).group(1) or ''
            keep = [p for p in pkgs if p not in TEMPLATE_PKGS and p not in BANNED_PKGS]
            drop = [p for p in pkgs if p not in keep]
            if drop:
                rep['dropped'].append('pkg:' + ','.join(drop))
            if keep:
                if len(keep) == len(pkgs) and opts:
                    extra.append(f'\\usepackage{opts}{{{",".join(keep)}}}')
                else:
                    extra.append(f'\\usepackage{{{",".join(keep)}}}')
            continue
        if cmd == 'usetikzlibrary':
            libs = re.search(r'\{([^}]*)\}', t)
            have = {'arrows.meta', 'calc', 'positioning', 'decorations.pathmorphing', 'decorations.markings',
                    'patterns', 'angles', 'quotes'}
            new = [x.strip() for x in libs.group(1).split(',') if x.strip() and x.strip() not in have] if libs else []
            if new:
                extra.append(f'\\usetikzlibrary{{{",".join(new)}}}')
            continue
        if cmd == 'pgfplotsset' and 'compat' in t and t.count('=') == 1:
            continue
        if cmd == 'newtheorem':
            nm = re.match(r'\\newtheorem\*?\s*\{([^}]*)\}', t)
            if nm and nm.group(1) in TEMPLATE_THMS:
                rep['dropped'].append('thm:' + nm.group(1))
                continue
        if squash(t) in TEMPLATE_SQUASHED:
            continue
        if cmd in ('newcommand', 'providecommand', 'DeclareMathOperator', 'renewcommand'):
            nm = cmd_name(t)
            if nm in TEMPLATE_DEFS and squash(def_body(t)) in (squash(TEMPLATE_DEFS[nm]), squash(TEMPLATE_DEFS[nm]).replace('{', '').replace('}', '')) :
                continue
            if nm in TEMPLATE_DEFS and squash(def_body(t)).replace('{', '').replace('}', '') == squash(TEMPLATE_DEFS[nm]).replace('{', '').replace('}', ''):
                continue
            if nm in TEMPLATE_CMDS or nm in ('headrulewidth', 'footrulewidth'):
                if nm in ('headrulewidth', 'footrulewidth'):
                    rep['dropped'].append(t[:60])
                    continue
                if cmd == 'DeclareMathOperator':
                    arg = re.search(r'\}\s*\{(.*)\}\s*$', t, re.S)
                    star = '*' in t.split('{')[0]
                    if arg:
                        op = arg.group(1)
                        t = f'\\renewcommand{{\\{nm}}}{{\\operatorname{"*" if star else ""}{{{op}}}}}'
                elif cmd in ('newcommand', 'providecommand'):
                    t = re.sub(r'^\\(?:newcommand|providecommand)', r'\\renewcommand', t)
        extra.append(t)
        rep['kept'].append(t[:80])

    # body cleanup: page styles
    body = re.sub(r'\\(?:thispagestyle|pagestyle)\{[^}]*\}\s*', '', body)
    body = re.sub(r'\\(?:fancyhf|fancyhead|fancyfoot|lhead|chead|rhead|lfoot|cfoot|rfoot)(?:\[[^\]]*\])?\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}\s*', '', body)
    body = body.strip('\n')

    if title:
        head = f'\\ExamTitle{{{title}}}'
        # drop leading comment-only lines so the title block can be found
        body = re.sub(r'\A(?:[ \t]*(?:%[^\n]*)?\n)+', '', body)
        mt = re.match(r'\s*(\\begin\{center\}.*?\\end\{center\}(\s*\\vspace\*?\{[^}]*\})?)', body, re.S)
        mt2 = re.match(r'\s*(\\maketitle)', body)
        if mt and len(mt.group(1)) < 1500:
            body = head + '\n' + body[mt.end():].lstrip('\n')
            rep['title_replaced'] = True
        elif mt2:
            body = head + '\n' + body[mt2.end():].lstrip('\n')
            rep['title_replaced'] = True
        else:
            body = head + '\n\n' + body
            rep['title_replaced'] = 'prepended'

    out = TEMPLATE
    if extra:
        out += '\n% === 本卷追加定义 ===\n' + '\n'.join(extra) + '\n'
    out += '\n\\begin{document}\n\n' + body.rstrip() + '\n\n\\end{document}\n'
    return out, rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp')
    ap.add_argument('out')
    ap.add_argument('--title', default=None)
    a = ap.parse_args()
    old = Path(a.inp).read_text(encoding='utf-8', errors='replace')
    new, rep = normalize(old, a.title)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(new, encoding='utf-8')
    rep['out'] = a.out
    print(json.dumps(rep, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
