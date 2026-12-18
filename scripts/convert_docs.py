"""Pre-convert office/html/md/txt sources into agent-readable artifacts.

For each DOC-status record in .handoff/inventory.json, writes into .handoff/docsrc/<id>/:
  - content.md   (pandoc markdown with TeX math when possible, else plain text)
  - render.pdf   (Word/PowerPoint/Excel COM export, for visual inspection of figures/layout)
  - media/       (embedded images extracted by pandoc)
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '.handoff' / 'docsrc'
PANDOC = shutil.which('pandoc') or r'C:\Users\29728\AppData\Local\Microsoft\WinGet\Packages\JohnMacFarlane.Pandoc_Microsoft.Winget.Source_8wekyb3d8bbwe\pandoc-3.10\pandoc.exe'


def com_export(src: Path, out_pdf: Path, kind: str):
    import win32com.client  # noqa
    src_s = str(src.resolve())
    out_s = str(out_pdf.resolve())
    if kind == 'word':
        app = win32com.client.DispatchEx('Word.Application')
        app.Visible = False
        app.DisplayAlerts = 0
        try:
            doc = app.Documents.Open(src_s, ReadOnly=True, AddToRecentFiles=False, ConfirmConversions=False)
            doc.ExportAsFixedFormat(out_s, 17)  # wdExportFormatPDF
            docx_out = out_pdf.parent / 'converted.docx'
            if src.suffix.lower() == '.doc':
                doc.SaveAs2(str(docx_out.resolve()), 16)  # wdFormatDocumentDefault
            doc.Close(False)
        finally:
            app.Quit()
    elif kind == 'ppt':
        app = win32com.client.DispatchEx('PowerPoint.Application')
        try:
            pres = app.Presentations.Open(src_s, ReadOnly=True, WithWindow=False)
            pres.SaveAs(out_s, 32)  # ppSaveAsPDF
            pres.Close()
        finally:
            app.Quit()
    elif kind == 'excel':
        app = win32com.client.DispatchEx('Excel.Application')
        app.Visible = False
        app.DisplayAlerts = False
        try:
            wb = app.Workbooks.Open(src_s, ReadOnly=True)
            wb.ExportAsFixedFormat(0, out_s)
            # also CSV dump of every sheet
            lines = []
            for ws in wb.Worksheets:
                lines.append(f'##### SHEET: {ws.Name}')
                used = ws.UsedRange
                vals = used.Value
                if vals is None:
                    continue
                if not isinstance(vals, tuple):
                    vals = ((vals,),)
                for row in vals:
                    lines.append(' | '.join('' if v is None else str(v) for v in row))
            (out_pdf.parent / 'content.md').write_text('\n'.join(lines), encoding='utf-8')
            wb.Close(False)
        finally:
            app.Quit()


def pandoc_md(src: Path, out_dir: Path, fmt: str = None):
    args = [PANDOC, str(src), '-t', 'markdown-raw_html-native_divs-native_spans', '--wrap=none',
            f'--extract-media={out_dir / "media"}', '-o', str(out_dir / 'content.md')]
    if fmt:
        args[2:2] = ['-f', fmt]
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
    return r.returncode == 0, r.stderr[-400:]


def main():
    recs = json.load(open(ROOT / '.handoff/inventory.json', encoding='utf-8'))
    report = []
    for r in recs:
        if r['status'] != 'DOC' or 'byte_dup_of' in r:
            continue
        src = Path(r['abs'])
        od = OUT / r['id']
        od.mkdir(parents=True, exist_ok=True)
        ext = r['ext']
        st = {'id': r['id'], 'rel': r['rel']}
        try:
            if ext in ('.doc', '.docx'):
                com_export(src, od / 'render.pdf', 'word')
                docx = od / 'converted.docx' if ext == '.doc' else src
                ok, err = pandoc_md(docx, od)
                st['pandoc'] = ok
                if not ok:
                    st['err'] = err
            elif ext == '.pptx':
                com_export(src, od / 'render.pdf', 'ppt')
                from pptx import Presentation
                pres = Presentation(str(src))
                lines = []
                for i, slide in enumerate(pres.slides, 1):
                    lines.append(f'##### SLIDE {i}')
                    for shp in slide.shapes:
                        if shp.has_text_frame:
                            lines.append(shp.text_frame.text)
                (od / 'content.md').write_text('\n'.join(lines), encoding='utf-8')
            elif ext == '.xlsx':
                com_export(src, od / 'render.pdf', 'excel')
            elif ext == '.html':
                ok, err = pandoc_md(src, od, 'html')
                st['pandoc'] = ok
            elif ext in ('.md', '.txt'):
                shutil.copy2(src, od / 'content.md')
            st['ok'] = True
        except Exception as e:  # noqa
            st['ok'] = False
            st['err'] = repr(e)[:400]
        st['files'] = sorted(p.name for p in od.iterdir())
        report.append(st)
        print(json.dumps(st, ensure_ascii=False))
    (OUT / '_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
