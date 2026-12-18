"""Dump the text layer of every non-duplicate PDF record to .handoff/text/<id>.txt with page markers."""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '.handoff' / 'text'


def dump(args):
    rid, path = args
    pymupdf.TOOLS.mupdf_display_errors(False)
    out = OUT / f'{rid}.txt'
    if out.exists():
        return rid, 'cached'
    try:
        doc = pymupdf.open(path)
        parts = []
        for i, pg in enumerate(doc, 1):
            parts.append(f'===== PAGE {i} =====\n{pg.get_text("text")}')
        doc.close()
        out.write_text('\n'.join(parts), encoding='utf-8')
        return rid, 'ok'
    except Exception as e:  # noqa
        return rid, f'err {e}'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    recs = json.load(open(ROOT / '.handoff/inventory.json', encoding='utf-8'))
    jobs = []
    for r in recs:
        if 'byte_dup_of' in r:
            continue
        if r['ext'] == '.pdf' and r['status'] not in ('CORRUPT', 'ENCRYPTED'):
            jobs.append((r['id'], r['abs']))
        elif r['group'] == 'download' and r.get('download_pdf'):
            jobs.append((r['id'], r['download_pdf']))
    with ProcessPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(dump, jobs, chunksize=8))
    bad = [x for x in res if not x[1] in ('ok', 'cached')]
    print(len(res), 'dumped;', len(bad), 'errors', bad[:10])


if __name__ == '__main__':
    main()
