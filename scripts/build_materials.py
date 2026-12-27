"""Validate the separate course material manifests and compile one PDF per entry."""
import argparse
import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
MATERIALS = ROOT / 'materials'
KINDS = ('导读', '课程笔记', '复习提纲', '专题练习', '习题解答')


def load_materials(courses, require_pdf=True):
    """Keep filenames, titles, and course targets unambiguous across groups."""
    entries = {}
    preamble = (ROOT / '_latex_unified_preamble.tex').read_text(encoding='utf-8').rstrip()
    for index in sorted(MATERIALS.glob('*/index.json')):
        group = index.parent
        for row in json.loads(index.read_text(encoding='utf-8-sig')):
            slug = row['slug']
            if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', slug) or slug in entries or slug == 'index':
                raise ValueError(f'{index}: duplicate or invalid slug {slug}')
            if row['kind'] not in KINDS or not all(row[k].strip() for k in ('title', 'summary', 'credit')):
                raise ValueError(f'{slug}: missing metadata or unknown kind')
            links = row['courses']
            if not isinstance(links, list) or len(links) != len(set(links)) or set(links) - set(courses):
                raise ValueError(f'{slug}: invalid course references {links}')
            tex = group / f'{slug}.tex'
            pdf = group / 'pdf' / f'{slug}.pdf'
            source = tex.read_text(encoding='utf-8-sig')
            if not source.startswith(preamble) or not source.rstrip().endswith(r'\end{document}'):
                raise ValueError(f'{slug}: check preamble and document boundaries')
            content = source[len(preamble):]
            if re.findall(r'\\ExamTitle\{([^{}]*)\}', content) != [row['title']]:
                raise ValueError(f'{slug}: ExamTitle must match title in {index}')
            if re.search(r'\\(?:input|include|includegraphics|ExamHasAnswerstrue)\b|\\begin\{exam(q|ans)\}', content):
                raise ValueError(f'{slug}: material must be self-contained and independent of exam modes')
            if require_pdf and (not pdf.is_file() or not pdf.stat().st_size):
                raise FileNotFoundError(f'Run scripts/build_materials.py first: {pdf}')
            entries[slug] = dict(row, tex=tex, pdf=pdf)
    return entries


def compile_entry(entry):
    from compile_verify import compile_tex
    with TemporaryDirectory() as tmp:
        tex = Path(tmp) / entry['tex'].name
        shutil.copyfile(entry['tex'], tex)
        report = compile_tex(tex, timeout=240)
        issues = report['errors'] + report['missing_chars'] + report['severe_overfulls']
        if report['ok']:
            log = tex.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
            if 'undefined references' in log or 'multiply-defined labels' in log:
                issues.append('Unresolved cross references')
        if not report['ok'] or issues:
            return False, f"{tex.stem}: {issues} {report.get('stdout_tail', '')}"
        pdf = entry['pdf']
        pdf.parent.mkdir(exist_ok=True)
        shutil.copyfile(tex.with_suffix('.pdf'), pdf)
        return True, f"{tex.stem}: {report['pages']} pages"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('slugs', nargs='*', help='Only rebuild these entries, default all')
    args = parser.parse_args()
    courses = {p.parent.relative_to(ROOT / 'courses').as_posix() for p in (ROOT / 'courses').glob('*/*/meta.json')}
    entries = load_materials(courses, require_pdf=False)
    targets = args.slugs or list(entries)
    if not targets or set(targets) - entries.keys():
        parser.error(f'No entries or unknown materials: {set(targets) - entries.keys()}')
    failed = 0
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for ok, message in pool.map(compile_entry, [entries[s] for s in targets]):
            failed += not ok
            print(message, flush=True)
    print(f'{len(targets)} materials, {failed} failed')
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
