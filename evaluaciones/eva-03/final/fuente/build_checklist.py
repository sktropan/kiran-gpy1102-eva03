"""CHECKLIST-RUBRICA.md -> PDF con el estilo Kiran (Chrome headless)."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import DOC_CSS, FUENTE, FINAL, chrome_pdf
import markdown
src = (FINAL / 'CHECKLIST-RUBRICA.md').read_text(encoding='utf-8')
body = markdown.markdown(src, extensions=['tables'])
css = DOC_CSS + '''@page{size:A4 landscape;margin:14mm 14mm 16mm 14mm}
body{font-size:8.6pt} h1{font-size:19pt;margin:0 0 3mm} h2{font-size:12.5pt;margin:6mm 0 2mm} h3{font-size:10.5pt;margin:4mm 0 1.5mm}
table{width:100%;border-collapse:collapse;margin:0 0 3mm;font-size:7.9pt} th,td{border-bottom:1px solid var(--line-soft);padding:1.3mm 1.6mm;vertical-align:top;text-align:left}
th{background:var(--navy);color:#fff;font-weight:600} tr{break-inside:avoid}
blockquote{border-left:3px solid var(--amber);background:var(--amber-soft);margin:0 0 3mm;padding:2mm 3mm}
code{font-family:var(--fm);font-size:7.6pt}'''
html_path = FUENTE / 'checklist-rubrica.html'
html_path.write_text(f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Kiran · Eva 3 · Checklist</title><style>{css}</style></head><body>{body}</body></html>', encoding='utf-8')
chrome_pdf(html_path, FINAL / 'CHECKLIST-RUBRICA.pdf')
print('ok', FINAL / 'CHECKLIST-RUBRICA.pdf')
