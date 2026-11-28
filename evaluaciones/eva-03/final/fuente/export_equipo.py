"""Exporta las piezas de equipo/ y skarlett/ que comparten cifras con la entrega final:
láminas del equipo (PNG y PDF) y los informes docx -> PDF con LibreOffice."""
import sys, pathlib, shutil, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import EVA3, chrome_png, chrome_pdf
lam = EVA3 / 'equipo/laminas/index.html'; exp = EVA3 / 'equipo/laminas/export'
for n, name in {'1': 'Lamina-1-Integracion', '2': 'Lamina-2-Cifras-de-cierre', '3': 'Lamina-3-Lecciones'}.items():
    chrome_png(lam.resolve().as_uri() + f'?solo&slide={n}', exp / f'{name}.png')
chrome_pdf(lam, exp / 'Laminas-1-2-3-Kiran.pdf')
shutil.copy(exp / 'Lamina-2-Cifras-de-cierre.png', EVA3 / 'skarlett/export/Lamina-2-Cifras-de-cierre.png')
for docx in [EVA3 / 'equipo/Informe-cierre-Eva3-Kiran.docx', EVA3 / 'skarlett/Insumos-calidad-impacto-Skarlett.docx', EVA3 / 'skarlett/Guion-respuestas-Skarlett.docx', EVA3 / 'skarlett/Guia-retrospectiva-Skarlett.docx']:
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(docx.parent), str(docx)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print('ok equipo y skarlett')
