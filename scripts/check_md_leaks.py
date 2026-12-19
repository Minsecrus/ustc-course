"""Scan generated docs pages for LaTeX that leaked through conversion (pandoc HTML pipeline).

Usage: python scripts/check_md_leaks.py [--top 40]
  prose_macro  : backslash commands left in visible text (outside .tex-math spans / <pre>)
  prose_dim    : dimension leftovers like "[4.2cm]" in visible text
  katex_errors : math spans KaTeX cannot parse (checked with node + katex, same macros as the theme)
Writes .handoff/md_leaks.json.
"""
import html as htmlmod
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
MATH_SPAN = re.compile(r'<span class="tex-math[^"]*">(.*?)</span>', re.S)
PRE = re.compile(r'<pre\b.*?</pre>|<code\b.*?</code>', re.S)
TAG = re.compile(r'<[^>]+>')
DIM_RE = re.compile(r'[\[{]\s*-?\d+(?:\.\d+)?\s*(?:cm|mm|em|ex|pt|in)\s*[\]}]')
CMD_RE = re.compile(r'\\[A-Za-z@]+')


def main():
    top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 40
    pages = [p for p in DOCS.rglob('*.md') if '.vitepress' not in p.parts]
    prose_cmd, prose_dim = Counter(), Counter()
    examples, per_page = {}, defaultdict(int)
    snippets = []
    for p in pages:
        s = p.read_text(encoding='utf-8')
        if '<div class="exam-body"' not in s:
            continue
        rel = str(p.relative_to(ROOT))
        for m in MATH_SPAN.finditer(s):
            snippets.append((rel, htmlmod.unescape(m.group(1))))
        vis = MATH_SPAN.sub(' ', s)
        vis = PRE.sub(' ', vis)
        vis = re.sub(r'<div class="exam-links">.*?</div>', ' ', vis, flags=re.S)
        vis = TAG.sub(' ', vis)
        vis = htmlmod.unescape(vis)
        for m in CMD_RE.finditer(vis):
            prose_cmd[m.group(0)] += 1
            per_page[rel] += 1
            examples.setdefault(m.group(0), (rel, vis[max(0, m.start() - 40):m.end() + 40].replace('\n', ' ')))
        for m in DIM_RE.finditer(vis):
            prose_dim[m.group(0)] += 1
            per_page[rel] += 1
            examples.setdefault('DIM ' + m.group(0), (rel, vis[max(0, m.start() - 40):m.end() + 10].replace('\n', ' ')))
    js = r"""
const katex = require('katex'); require('katex/contrib/mhchem');
const macros = {'\\circled':'\\text{\\textcircled{#1}}','\\dd':'\\,\\mathrm{d}','\\R':'\\mathbb{R}','\\N':'\\mathbb{N}','\\Z':'\\mathbb{Z}','\\Q':'\\mathbb{Q}','\\C':'\\mathbb{C}','\\e':'\\mathrm{e}','\\ii':'\\mathrm{i}','\\eps':'\\varepsilon','\\sgn':'\\operatorname{sgn}','\\arccot':'\\operatorname{arccot}','\\diag':'\\operatorname{diag}','\\rank':'\\operatorname{rank}','\\supp':'\\operatorname{supp}','\\Span':'\\operatorname{span}','\\Tr':'\\operatorname{Tr}','\\mathds':'\\mathbb{#1}','\\dddot':'\\overset{\\boldsymbol{\\cdots}}{#1}','\\cnum':'\\text{\\textcircled{#1}}','\\xLongrightarrow':'\\xRightarrow','\\xLongleftarrow':'\\xLeftarrow','\\xLongleftrightarrow':'\\xLeftrightarrow','\\dbar':'\\text{đ}','\\dj':'đ','\\RP':'\\mathbb{RP}','\\CP':'\\mathbb{CP}','\\fint':'\\rlap{\\text{--}}\\int','\\joinrel':'\\mkern-3mu','\\vdotswithin':'\\vdots'};
let data=''; process.stdin.on('data',d=>data+=d); process.stdin.on('end',()=>{
  const items = JSON.parse(data); const out = [];
  for (const [page, tex] of items) {
    try { katex.renderToString(tex, {throwOnError:true, strict:false, displayMode:true, macros:{...macros}}); }
    catch (e) { out.push([page, String(e.message).slice(0,160), tex.slice(0,160)]); }
  }
  process.stdout.write(JSON.stringify(out));
});
"""
    jsf = ROOT / '.handoff' / '_katex_check.cjs'
    jsf.write_text(js, encoding='utf-8')
    r = subprocess.run(['node', str(jsf)], input=json.dumps(snippets), capture_output=True, text=True,
                       encoding='utf-8', cwd=ROOT)
    errs = json.loads(r.stdout or '[]')
    kinds = Counter()
    for page, msg, tex in errs:
        mm = re.search(r"Undefined control sequence: (\\[A-Za-z@]+)", msg) or re.search(r"KaTeX parse error: ([^:]{0,50})", msg)
        kinds[mm.group(1) if mm else msg[:50]] += 1
        per_page[page] += 1
    res = {'pages': len(pages), 'math': len(snippets), 'prose_macro_total': sum(prose_cmd.values()),
           'prose_dim_total': sum(prose_dim.values()), 'katex_error_total': len(errs),
           'prose_macros': prose_cmd.most_common(), 'prose_dims': prose_dim.most_common(),
           'katex_error_kinds': kinds.most_common(), 'examples': examples, 'katex_errors': errs,
           'worst_pages': sorted(per_page.items(), key=lambda x: -x[1])[:60]}
    (ROOT / '.handoff/md_leaks.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"pages={res['pages']} math={res['math']} | prose macros={res['prose_macro_total']} dims={res['prose_dim_total']} "
          f"| KaTeX errors={res['katex_error_total']} on {len({p for p, _, _ in errs})} pages")
    print('top prose macros:', prose_cmd.most_common(top))
    print('top dims:', prose_dim.most_common(10))
    print('top KaTeX errors:', kinds.most_common(top))


if __name__ == '__main__':
    main()
