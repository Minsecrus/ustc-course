"""Build all outputs of one exam unit from its single .tex source.

Usage: python scripts/build_unit.py <unit.tex> [--pdf-dir <dir>] [--render-check] [--timeout 180]

- Detects whether the unit has answers (\\ExamHasAnswerstrue + at least one examans env).
- Without answers: builds <name>.pdf (mode=questions).
- With answers: builds <name>.pdf (questions), <name>-answers.pdf (answers only),
  <name>-with-answers.pdf (each question followed by its answer).
- Copies PDFs to --pdf-dir (default: <course>/pdf when tex is at <course>/latex/<name>/<name>.tex).
- Checks every build for errors, missing glyphs, severe overfull boxes, empty output.
- --render-check renders every page of every output to <latexdir>/compiled_preview_<name>/<mode>_page_XXX.jpg
Prints JSON; exit code 0 only if every output is clean.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)

MODES = {'questions': '', 'answers': '-answers', 'full': '-with-answers'}


def has_answers(tex: str) -> bool:
    body = tex.split('\\begin{document}', 1)[-1]
    return bool(re.search(r'^\s*\\ExamHasAnswerstrue', tex, re.M)) and '\\begin{examans}' in body


def structure_problems(tex: str):
    probs = []
    body = tex.split('\\begin{document}', 1)[-1]
    lines = body.splitlines()
    for i, ln in enumerate(lines, 1):
        for env in ('examq', 'examans'):
            for tag in (f'\\begin{{{env}}}', f'\\end{{{env}}}'):
                if tag in ln and ln.strip() != tag:
                    probs.append(f'line {i}: "{tag}" must be alone on its own line, no indentation (comment pkg)')
    # nesting / balance
    stack = []
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        m = re.fullmatch(r'\\(begin|end)\{(examq|examans)\}', s)
        if not m:
            continue
        if m.group(1) == 'begin':
            if stack:
                probs.append(f'line {i}: {m.group(2)} nested inside {stack[-1]}')
            stack.append(m.group(2))
        else:
            if not stack or stack[-1] != m.group(2):
                probs.append(f'line {i}: unmatched \\end{{{m.group(2)}}}')
            else:
                stack.pop()
    if stack:
        probs.append(f'unclosed environment(s): {stack}')
    if '\\begin{examq}' not in body:
        probs.append('no examq environment: question text must be wrapped in examq')
    if '\\begin{examans}' in body and not re.search(r'^\s*\\ExamHasAnswerstrue', tex, re.M):
        probs.append('examans used but \\ExamHasAnswerstrue not declared')
    if re.search(r'^\s*\\ExamHasAnswerstrue', tex, re.M) and '\\begin{examans}' not in body:
        probs.append('\\ExamHasAnswerstrue declared but no examans environment')
    if not re.search(r'\\ExamTitle\{', body):
        probs.append('missing \\ExamTitle{...}')
    return probs


def run_xelatex(work: Path, stem: str, jobname: str, mode: str, timeout: int):
    cmd = ['xelatex', '-interaction=nonstopmode', '-halt-on-error', f'-jobname={jobname}',
           f'\\def\\ExamMode{{{mode}}}\\input{{{stem}.tex}}']
    return subprocess.run(cmd, cwd=work, capture_output=True, text=True, encoding='utf-8', errors='replace',
                          timeout=timeout)


def build_one(tex_path: Path, mode: str, suffix: str, pdf_dir: Path, render: bool, timeout: int):
    work = tex_path.parent
    stem = tex_path.stem
    job = f'{stem}{suffix}' if suffix else f'{stem}'
    res = {'mode': mode, 'pdf': str(pdf_dir / f'{job}.pdf'), 'ok': False}
    r = run_xelatex(work, stem, job, mode, timeout)
    log_p = work / f'{job}.log'
    log = log_p.read_text(encoding='utf-8', errors='replace') if log_p.exists() else ''
    if r.returncode == 0 and re.search(r'Rerun to get|Label\(s\) may have changed', log):
        r = run_xelatex(work, stem, job, mode, timeout)
        log = log_p.read_text(encoding='utf-8', errors='replace') if log_p.exists() else ''
    errs = [ln.strip() for ln in log.splitlines() if ln.startswith('!')][:8]
    missing = sorted(set(re.findall(r'Missing character: There is no (.+?) in font', log)))
    over = []
    for m in re.finditer(r'Overfull \\hbox \((\d+\.\d+)pt too wide\).*?lines? (\d+--\d+|\d+)', log):
        if float(m.group(1)) >= 15.0:
            over.append(f'{float(m.group(1)):.0f}pt@{m.group(2)}')
    res.update({'errors': errs, 'missing_chars': missing[:20], 'severe_overfull': over[:10]})
    built = work / f'{job}.pdf'
    if r.returncode != 0 or not built.exists():
        res['stdout_tail'] = (r.stdout or '')[-600:]
        return res
    doc = pymupdf.open(built)
    res['pages'] = len(doc)
    res['chars'] = sum(len(''.join(pg.get_text('text').split())) for pg in doc)
    if render:
        pv = work / f'compiled_preview_{stem}'
        pv.mkdir(exist_ok=True)
        for old in pv.glob(f'{mode}_page_*.jpg'):
            old.unlink()
        for i, pg in enumerate(doc, 1):
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(110 / 72, 110 / 72), alpha=False)
            pix.save(str(pv / f'{mode}_page_{i:03d}.jpg'), jpg_quality=80)
        res['preview_glob'] = str(pv / f'{mode}_page_*.jpg')
    doc.close()
    pdf_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(built, pdf_dir / f'{job}.pdf')
    built.unlink()
    for ext in ('.aux', '.out', '.toc', '.cut'):
        p = work / f'{job}{ext}'
        if p.exists():
            p.unlink()
    res['ok'] = not errs and not missing and not over and res['chars'] > 20
    return res


def build(tex_path: Path, pdf_dir: Path = None, render=False, timeout=180):
    tex_path = tex_path.resolve()
    raw_bytes = tex_path.read_bytes()
    if raw_bytes.startswith(b'\xef\xbb\xbf') or b'\r\n' in raw_bytes:
        # normalize to UTF-8 without BOM, LF line endings (template comparison is byte-exact)
        fixed = raw_bytes.lstrip(b'\xef\xbb\xbf').replace(b'\r\n', b'\n')
        tex_path.write_bytes(fixed)
    src = tex_path.read_text(encoding='utf-8', errors='replace')
    if pdf_dir is None:
        # <course>/latex/<name>/<name>.tex -> <course>/pdf
        pdf_dir = tex_path.parent.parent.parent / 'pdf'
    out = {'tex': str(tex_path), 'has_answers': has_answers(src), 'structure_problems': structure_problems(src),
           'outputs': []}
    modes = ['questions', 'answers', 'full'] if out['has_answers'] else ['questions']
    # remove stale outputs of modes no longer produced
    name = tex_path.stem
    for mode, suf in MODES.items():
        if mode not in modes:
            stale = pdf_dir / f'{name}{suf}.pdf'
            if stale.exists():
                stale.unlink()
    for mode in modes:
        out['outputs'].append(build_one(tex_path, mode, MODES[mode], pdf_dir, render, timeout))
    # plain .log of last mode is kept for debugging; remove other logs
    out['ok'] = not out['structure_problems'] and all(o['ok'] for o in out['outputs'])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tex')
    ap.add_argument('--pdf-dir', default=None)
    ap.add_argument('--render-check', action='store_true')
    ap.add_argument('--timeout', type=int, default=180)
    a = ap.parse_args()
    r = build(Path(a.tex), Path(a.pdf_dir) if a.pdf_dir else None, a.render_check, a.timeout)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r['ok'] else 1)


if __name__ == '__main__':
    main()
