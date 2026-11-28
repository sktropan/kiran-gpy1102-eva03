"""Deck final: portada (apoyo) + láminas 1, 2 y 3 (núcleo de la Eva 3) + cierre (apoyo).
Parte del deck del equipo (equipo/laminas/index.html, que integra las láminas de Giannina sin alterar su texto)."""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import EVA3, FINAL, chrome_png, chrome_pdf

src = (EVA3 / 'equipo/laminas/index.html').read_text(encoding='utf-8')
h = src.replace('<title>Kiran · Evaluación III · Láminas 1, 2 y 3 · Equipo Kiran</title>',
                '<title>Kiran · Evaluación 3 · Reunión de cierre · Equipo Kiran</title>')

# marcadores: píldora elegante "PENDIENTE EQ-0X · texto"
def pill(m):
    code, rest = m.group(1), (m.group(2) or '').strip()
    return f'<span class="pend"><b>Pendiente {code}</b>{(" · " + rest) if rest else ""}</span>'
h = re.sub(r'<span class="pend">\[PENDIENTE ([^\]]+)\]\s*([^<]*)</span>', pill, h)

CSS = r'''
/* ---------- Ajustes de la versión final (diseño) ---------- */
.pend{display:inline-flex;align-items:center;gap:8px;font:500 14px/1.2 var(--font-data);letter-spacing:.01em;color:var(--amber-ink);
  background:#fbefd6;border:1px solid #edcf95;border-radius:999px;padding:4px 12px 4px 10px;white-space:nowrap}
.pend::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--amber);flex:0 0 auto}
.pend b{font-weight:600;text-transform:uppercase;letter-spacing:.06em;font-size:13px}
.res span.revnote{display:block;margin-top:10px}
.res span.revnote .pend{display:inline-flex;margin:0;color:var(--amber-ink);font-size:13px}
.res span.revnote .pend b{display:inline;margin:0;color:var(--amber-ink)}
.balance .pend{background:transparent;color:var(--amber);border-color:rgba(229,154,36,.6)}
.cutbar .pend{font-size:15px;text-transform:none;padding:6px 14px 6px 12px}
.cutbar .pend b{background:none;border:0;padding:0;color:inherit;font-weight:600}
.cv-logo{width:380px}
.apoyo{position:absolute;right:88px;top:44px;font:500 14px/1 var(--font-data);letter-spacing:.16em;text-transform:uppercase;color:#8fa0ad;border:1px solid rgba(255,255,255,.22);padding:8px 12px;border-radius:2px}
.dark{background:var(--navy)!important;color:#e7edf1}
.dark .frame{padding:44px 88px 68px}
.cv-k{position:absolute;right:-120px;top:120px;width:860px;opacity:.10}
.cv{position:absolute;left:120px;top:210px;right:620px}
.cv .kick{font:500 18px/1 var(--font-data);letter-spacing:.2em;text-transform:uppercase;color:var(--amber)}
.cv h1{font:800 88px/1.02 var(--font-display);letter-spacing:-.03em;color:#fff;margin:26px 0 26px}
.cv p{font:400 28px/1.45 var(--font-body);color:#d7dfe5;max-width:1000px}
.cv-logo{position:absolute;left:104px;top:96px;width:300px}
.cv-team{position:absolute;left:120px;right:120px;bottom:110px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px;border-top:1px solid rgba(255,255,255,.2);padding-top:28px}
.cv-team b{display:block;font:700 24px/1.2 var(--font-display);color:#fff}
.cv-team span{display:block;margin-top:6px;font:400 18px/1.3 var(--font-body);color:#b9c6d0}
.cv-meta{position:absolute;left:120px;bottom:52px;font:500 15px/1 var(--font-data);letter-spacing:.12em;text-transform:uppercase;color:#8fa0ad}
.end-q{position:absolute;left:120px;right:120px;top:430px;display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.end-q div{border:1px solid rgba(255,255,255,.18);border-left:4px solid var(--amber);padding:22px 26px;font:400 23px/1.4 var(--font-body);color:#e7edf1}
.end-q b{display:block;font:600 15px/1 var(--font-data);letter-spacing:.16em;color:var(--amber);margin-bottom:10px}
.end-h{position:absolute;left:120px;top:210px;font:800 76px/1.05 var(--font-display);color:#fff;letter-spacing:-.03em}
.end-s{position:absolute;left:122px;top:320px;font:400 26px/1.4 var(--font-body);color:#b9c6d0}
.cv .cv-lema{margin-top:40px;font:700 42px/1.2 var(--font-display);letter-spacing:-.01em;color:var(--amber);max-width:none;padding-left:22px;border-left:6px solid var(--amber)}
.end-foot{position:absolute;left:120px;right:120px;bottom:60px;display:flex;justify-content:space-between;font:500 15px/1 var(--font-data);letter-spacing:.12em;text-transform:uppercase;color:#8fa0ad}
'''
h = h.replace('</style>', CSS + '\n</style>', 1)

PORTADA = '''
<section class="slide dark" id="p0" data-n="P" data-label="Portada · apoyo" aria-label="Portada">
  <span class="apoyo">Apoyo · no es parte de las 3 láminas</span>
  <img class="cv-k" src="assets/kiran-isotipo.svg" alt="">
  <img class="cv-logo" src="assets/kiran-logo-reverso.svg" alt="Kiran">
  <div class="cv"><span class="kick">Reunión de cierre · Evaluación 3</span>
    <h1>Así cierra el piloto de Kiran.</h1>
    <p>Integración en la empresa social, cifras de cierre y lecciones del equipo. Piloto de kits solares comunitarios, 14 de septiembre al 9 de diciembre de 2026.</p>
    <p class="cv-lema">Visibilidad que mantiene la energía activa</p></div>
  <div class="cv-team"><div><b>Giannina Guerrero</b><span>Directora del proyecto y frontend</span></div><div><b>Nicolás Barra</b><span>Backend e inventario</span></div><div><b>Ari Araya</b><span>Infraestructura y nube</span></div><div><b>Skarlett Tropan</b><span>Calidad e impacto</span></div></div>
  <p class="cv-meta">GPY1102 Gestión de Proyectos de Software · Duoc UC Puente Alto · 001-V · Docente Juan Bautista Sáez Fernández</p>
</section>
'''
CIERRE = '''
<section class="slide dark" id="c9" data-n="C" data-label="Cierre · apoyo" aria-label="Cierre y preguntas">
  <span class="apoyo">Apoyo · no es parte de las 3 láminas</span>
  <img class="cv-k" src="assets/kiran-isotipo.svg" alt="">
  <div class="end-h">Preguntas.</div>
  <div class="end-s">Cualquiera de los cuatro puede responder sobre el recorrido completo.</div>
  <div class="end-q">
    <div><b>01 · INTEGRACIÓN</b>Cómo se integra Kiran en la organización y cómo se relacionan sus componentes y procesos.</div>
    <div><b>02 · LECCIONES</b>Lecciones aprendidas, áreas de mejora y procedimientos que mejoraríamos.</div>
    <div><b>03 · BALANCE</b>Balance de cierre y áreas de éxito a partir de los datos y métricas clave.</div>
    <div><b>04 · CONTRIBUCIÓN</b>El aporte de cada integrante y lo que aprendió del proceso de gestión.</div>
  </div>
  <div class="end-foot"><span>Equipo Kiran</span><span>Visibilidad que mantiene la energía activa</span></div>
</section>
'''
h = h.replace('<main class="deck" id="deck">', '<main class="deck" id="deck">\n' + PORTADA, 1)
h = h.replace('</main>', CIERRE + '\n</main>', 1)
h = h.replace("document.getElementById('count').textContent='Lámina '+slides[i].dataset.n;",
              "document.getElementById('count').textContent=(slides[i].dataset.label||('Lámina '+slides[i].dataset.n));")
assert 'dataset.label' in h
h = h.replace('<span id="count">Lámina 1</span>', '<span id="count">Portada</span>')

out = FINAL / 'presentacion/index.html'; out.write_text(h, encoding='utf-8')
exp = FINAL / 'presentacion/export'
names = {'P': '0-Portada-apoyo', '1': '1-Lamina-Integracion', '2': '2-Lamina-Cifras-de-cierre', '3': '3-Lamina-Lecciones', 'C': '4-Cierre-apoyo'}
for n, name in names.items():
    chrome_png(out.resolve().as_uri() + f'?solo&slide={n}', exp / f'{name}.png')
chrome_pdf(out, exp / 'Presentacion-cierre-Kiran.pdf')
print('ok', out)
