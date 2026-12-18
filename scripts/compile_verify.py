import sys, re, json, shutil, subprocess, argparse
from pathlib import Path
import pymupdf
pymupdf.TOOLS.mupdf_display_errors(False)

def compile_tex(tex_path: Path, out_pdf: Path = None, render_check: bool = False, timeout: int = 120):
    tex_path = tex_path.resolve()
    work_dir = tex_path.parent
    stem = tex_path.stem
    built_pdf = work_dir / f"{stem}.pdf"
    log_path = work_dir / f"{stem}.log"

    def run_once():
        return subprocess.run(
            ['xelatex', '-interaction=nonstopmode', '-halt-on-error', tex_path.name],
            cwd=work_dir,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace',
            timeout=timeout,
        )

    res = run_once()
    runs = 1
    if res.returncode == 0 and log_path.exists():
        log_txt = log_path.read_text(encoding='utf-8', errors='replace')
        if ('Rerun to get' in log_txt or 'Label(s) may have changed' in log_txt or '\\tableofcontents' in tex_path.read_text(encoding='utf-8', errors='replace')):
            res = run_once()
            runs = 2

    log_txt = log_path.read_text(encoding='utf-8', errors='replace') if log_path.exists() else (res.stdout + '\n' + res.stderr)
    missing_chars = sorted(set(re.findall(r'Missing character:.*', log_txt)))
    overfulls = []
    for m in re.finditer(r'Overfull \\hbox \((\d+\.\d+)pt too wide\).*?lines? (\d+--\d+|\d+)', log_txt):
        pts = float(m.group(1))
        if pts >= 15.0:
            overfulls.append(f"{pts:.1f}pt at line {m.group(2)}")
    err_lines = [ln.strip() for ln in log_txt.splitlines() if ln.startswith('!') or 'Emergency stop' in ln]

    result = {
        'ok': False,
        'runs': runs,
        'returncode': res.returncode,
        'built_pdf': str(built_pdf),
        'out_pdf': str(out_pdf) if out_pdf else str(built_pdf),
        'pages': 0,
        'total_chars': 0,
        'missing_chars': missing_chars[:15],
        'missing_char_count': len(missing_chars),
        'severe_overfulls': overfulls[:15],
        'severe_overfull_count': len(overfulls),
        'errors': err_lines[:10],
        'preview_pages': [],
    }

    if res.returncode != 0 or not built_pdf.exists():
        result['stdout_tail'] = (res.stdout or '')[-800:]
        return result

    doc = pymupdf.open(built_pdf)
    result['pages'] = len(doc)
    result['total_chars'] = sum(len(''.join(pg.get_text('text').split())) for pg in doc)

    if render_check:
        prev_dir = work_dir / f'compiled_preview_{stem}'
        if prev_dir.exists():
            shutil.rmtree(prev_dir)
        prev_dir.mkdir(parents=True, exist_ok=True)
        for i, pg in enumerate(doc):
            mat = pymupdf.Matrix(130.0 / 72.0, 130.0 / 72.0)
            pix = pg.get_pixmap(matrix=mat, alpha=False)
            p_out = prev_dir / f'page_{i+1:03d}.jpg'
            pix.save(str(p_out), jpg_quality=85)
            result['preview_pages'].append(str(p_out))
    doc.close()

    if out_pdf:
        out_pdf = out_pdf.resolve()
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        if out_pdf != built_pdf:
            shutil.copy2(built_pdf, out_pdf)

    result['ok'] = (result['pages'] > 0 and result['total_chars'] > 0 and len(err_lines) == 0)
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tex_file')
    ap.add_argument('out_pdf', nargs='?', default=None)
    ap.add_argument('--render-check', action='store_true')
    ap.add_argument('--timeout', type=int, default=120)
    args = ap.parse_args()
    out_p = Path(args.out_pdf) if args.out_pdf else None
    r = compile_tex(Path(args.tex_file), out_p, render_check=args.render_check, timeout=args.timeout)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    sys.exit(0 if r['ok'] else 1)

if __name__ == '__main__':
    main()
