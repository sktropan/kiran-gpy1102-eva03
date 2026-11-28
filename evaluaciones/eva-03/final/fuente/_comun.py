"""Piezas comunes de la entrega final de la Eva 3 (Kiran): estilos, marcadores y datos.
Kiran es un proyecto ficticio del curso. Cifras reales del equipo: corte del 19-oct-2026 (Eva 2).
Desde el 9-nov, las cifras son el ACUERDO DEL EQUIPO: conformes al plan (SPI y CPI 1,00,
desviación 0 %), cierre informado al 9-dic y C-05 diferido (ver SUPUESTOS y el Anexo B).
Textos en primera persona de otros integrantes van como [BORRADOR · nombre revisa];
la retrospectiva simulada como [PROPUESTA · ...]."""
import re, html, pathlib, subprocess

FUENTE = pathlib.Path(__file__).resolve().parent
FINAL = FUENTE.parent
EVA3 = FINAL.parent

MARK = re.compile(r'\[(PENDIENTE|POR CONFIRMAR|BORRADOR|PROPUESTA|RESUMEN|SUPUESTO)([^\]]*)\]')

def md(text):
    """Mini-formato: **negrita**, *cursiva*, `código` y marcadores en píldora."""
    t = html.escape(text, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    def pill(m):
        kind, rest = m.group(1), m.group(2).strip()
        cls = {'PENDIENTE': 'pend', 'POR CONFIRMAR': 'conf', 'BORRADOR': 'draft', 'PROPUESTA': 'draft', 'RESUMEN': 'conf', 'SUPUESTO': 'conf'}[kind]
        return f'<span class="{cls}" title="Marcador de revisión">{kind}{(" " + rest) if rest else ""}</span>'
    return MARK.sub(pill, t)

def P(*paras):
    return ''.join(f'<p>{md(x)}</p>' for x in paras)

def UL(items, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{md(x)}</li>' for x in items) + '</ul>'

def TABLE(head, rows, caption=None, widths=None, cls=''):
    cg = ''
    if widths: cg = '<colgroup>' + ''.join(f'<col style="width:{w}%">' for w in widths) + '</colgroup>'
    h = '<thead><tr>' + ''.join(f'<th>{md(x)}</th>' for x in head) + '</tr></thead>'
    b = '<tbody>' + ''.join('<tr>' + ''.join(f'<td>{md(str(c))}</td>' for c in r) + '</tr>' for r in rows) + '</tbody>'
    cap = f'<figcaption>{md(caption)}</figcaption>' if caption else ''
    return f'<figure class="tbl {cls}"><table>{cg}{h}{b}</table>{cap}</figure>'

def CALLOUT(text, kind='note', title=None):
    t = f'<b>{md(title)}</b> ' if title else ''
    return f'<div class="callout {kind}">{t}{md(text)}</div>'

def QUOTE(text, who=None):
    w = f'<span class="who">{md(who)}</span>' if who else ''
    return f'<blockquote>{w}{md(text)}</blockquote>'

FONTS = '''
@font-face{font-family:'IBM Plex Mono';font-weight:400;src:url('assets/fonts/IBMPlexMono-d196e8.woff2') format('woff2');}
@font-face{font-family:'IBM Plex Mono';font-weight:500 600;src:url('assets/fonts/IBMPlexMono-a7544c.woff2') format('woff2');}
@font-face{font-family:'IBM Plex Sans';font-weight:400 700;src:url('assets/fonts/IBMPlexSans-a68a20.woff2') format('woff2');}
@font-face{font-family:'Montserrat';font-weight:500 800;src:url('assets/fonts/Montserrat-e56e84.woff2') format('woff2');}
'''

DOC_CSS = FONTS + r'''
:root{--navy:#10263d;--navy-deep:#0a1520;--amber:#e59a24;--amber-ink:#8a5208;--amber-soft:#f6e7c8;--paper:#fbf8f2;--ivory:#f3eee4;
 --muted:#5a6b79;--line:#d2c6b4;--line-soft:#e7ddcc;--ok:#2c6650;--alert:#93432f;
 --fd:"Montserrat","Segoe UI",sans-serif;--fb:"IBM Plex Sans","Segoe UI",sans-serif;--fm:"IBM Plex Mono",Consolas,monospace}
@page{size:A4;margin:20mm 18mm 20mm 18mm;
 @top-left{content:"Kiran · Evaluación 3 · Documentación y cierre";font:500 8pt "IBM Plex Mono";color:#5a6b79;letter-spacing:.06em}
 @top-right{content:"GPY1102 · 001-V";font:500 8pt "IBM Plex Mono";color:#5a6b79}
 @bottom-right{content:counter(page);font:600 9pt "Montserrat";color:#10263d}
 @bottom-left{content:"Equipo Kiran · Duoc UC";font:500 8pt "IBM Plex Mono";color:#5a6b79}}
@page cover{margin:0;@top-left{content:none}@top-right{content:none}@bottom-right{content:none}@bottom-left{content:none}}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.2pt/1.55 var(--fb);color:#1c2b38;background:#fff}
h1,h2,h3,h4{font-family:var(--fd);color:var(--navy);letter-spacing:-.01em;break-after:avoid}
h1{font-size:19pt;line-height:1.15;margin:0 0 4mm;padding-top:2mm}
h1 .num{display:block;font:600 9pt var(--fm);letter-spacing:.18em;color:var(--amber-ink);text-transform:uppercase;margin-bottom:2mm}
h2{font-size:12.5pt;margin:6mm 0 2mm;padding-bottom:1.2mm;border-bottom:1px solid var(--line-soft)}
h3{font-size:10.5pt;margin:4mm 0 1.5mm}
p{margin:0 0 2.6mm;text-align:justify;hyphens:auto}
section.chap{break-before:page}
section.chap > .lead{font:400 11pt/1.55 var(--fb);color:#33475a;border-left:3px solid var(--amber);padding-left:4mm;margin:0 0 5mm}
ul{margin:0 0 3mm;padding-left:5mm} li{margin-bottom:1.2mm}
ul.check{list-style:none;padding-left:0} ul.check li{padding-left:6mm;position:relative}
ul.check li::before{content:"";position:absolute;left:0;top:1.6mm;width:3mm;height:3mm;border:1.4px solid var(--navy);border-radius:1px}
code{font:500 8.8pt var(--fm);background:var(--ivory);padding:0 1mm;border-radius:2px;color:var(--navy)}
strong{color:var(--navy)}
figure{margin:0 0 4mm} figure.tbl{break-inside:avoid} figure.tbl.brk{break-inside:auto} figure.tbl.brk tr{break-inside:avoid}
table{width:100%;border-collapse:collapse;font-size:8.9pt;line-height:1.38}
th{background:var(--navy);color:#fff;text-align:left;font:600 8.4pt var(--fd);padding:2mm 2.2mm;letter-spacing:.01em}
th strong{color:#fff}
td{padding:1.7mm 2.2mm;border-bottom:1px solid var(--line-soft);vertical-align:top}
tbody tr:nth-child(even) td{background:#faf6ee}
figure.tbl.num th,figure.tbl.num td{text-align:right;padding-left:1.4mm;padding-right:1.6mm;font-variant-numeric:tabular-nums;white-space:nowrap}
figure.tbl.num th:first-child,figure.tbl.num td:first-child{text-align:left}
figure.tbl.num td{font-size:8.8pt}
figure.tbl.num tbody tr:last-child td{font-weight:600;color:var(--navy)}
figcaption{font:400 8pt/1.35 var(--fb);color:var(--muted);margin-top:1.6mm;font-style:italic}
figure.img img{width:100%;display:block;border:1px solid var(--line-soft)}
.pend,.conf,.draft{display:inline-block;white-space:normal;max-width:100%;line-height:1.25;font:600 7.6pt/1.2 var(--fm);letter-spacing:.03em;padding:.5mm 1.8mm .5mm 1.4mm;border-radius:10px;vertical-align:.3mm}
.pend{color:var(--amber-ink);background:var(--amber-soft);border:1px solid #e8c27f}
.pend::before{content:"";display:inline-block;width:1.5mm;height:1.5mm;border-radius:50%;background:var(--amber);margin-right:1.2mm;vertical-align:.2mm}
.conf{color:#4b5b68;background:#eef1f3;border:1px solid #cfd8de}
.draft{color:var(--navy);background:#fff;border:1px dashed var(--navy)}
th .pend,th .conf,th .draft{background:transparent}
.callout{border-radius:3px;padding:3mm 4mm;margin:0 0 4mm;font-size:9.6pt;break-inside:avoid}
.callout.note{background:var(--ivory);border-left:3px solid var(--navy)}
.callout.warn{background:#fff6e6;border-left:3px solid var(--amber)}
.callout.ok{background:#eef5f1;border-left:3px solid var(--ok)}
blockquote{margin:0 0 3mm;padding:2.4mm 4mm;border-left:3px solid var(--amber);background:#fffaf1;font-size:9.8pt;break-inside:avoid}
blockquote .who{display:block;font:600 8pt var(--fm);letter-spacing:.08em;text-transform:uppercase;color:var(--amber-ink);margin-bottom:1mm}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin:0 0 4mm}
.kpi{border:1px solid var(--line-soft);border-top:3px solid var(--navy);padding:2.6mm 3mm;background:var(--paper);break-inside:avoid}
.kpi .h{font:600 7.2pt var(--fm);letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.kpi .v{font:800 17pt/1.1 var(--fd);color:var(--navy);margin:1mm 0}
.kpi .r{font-size:8.3pt;color:#3d4f5e;line-height:1.35}
.kpi.amb{border-top-color:var(--amber)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.src{font:400 7.8pt var(--fm);color:var(--muted)}
/* portada */
.cover{page:cover;height:297mm;width:210mm;position:relative;background:var(--navy);color:#e9eef2;overflow:hidden;break-after:page}
.cover .band{position:absolute;left:0;right:0;top:0;height:9mm;background:var(--amber)}
.cover .k{position:absolute;right:-30mm;top:40mm;width:170mm;opacity:.13}
.cover .inner{position:absolute;left:22mm;right:22mm;top:34mm;bottom:22mm;display:flex;flex-direction:column}
.cover .inst{font:600 9pt var(--fm);letter-spacing:.2em;text-transform:uppercase;color:#c5d0d8}
.cover .logo{width:78mm;margin:14mm 0 10mm -4mm}
.cover .kicker{font:600 10pt var(--fm);letter-spacing:.2em;text-transform:uppercase;color:var(--amber)}
.cover h1.t{font:800 30pt/1.08 var(--fd);color:#fff;margin:3mm 0 4mm;letter-spacing:-.02em}
.cover .sub{font:400 12.5pt/1.5 var(--fb);color:#d7dfe5;max-width:140mm}
.cover .team{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:3mm 10mm;border-top:1px solid rgba(255,255,255,.2);padding-top:6mm}
.cover .team div{font:400 10pt var(--fb);color:#d7dfe5} .cover .team b{display:block;font:700 11pt var(--fd);color:#fff}
.cover .meta{margin-top:7mm;font:500 8.6pt/1.7 var(--fm);color:#aebbc6;letter-spacing:.04em}
.cover .state{display:inline-block;margin-top:6mm;font:600 8.4pt var(--fm);color:var(--navy-deep);background:var(--amber);padding:1.5mm 3mm;border-radius:2px;letter-spacing:.06em}
/* índice */
.toc{list-style:none;padding:0;margin:4mm 0 0}
.toc li{display:flex;align-items:baseline;gap:2mm;padding:1.8mm 0;border-bottom:1px dotted var(--line);margin:0}
.toc li.sub{padding-left:7mm;font-size:9.2pt;color:#3d4f5e;border-bottom-style:none;padding-top:.8mm;padding-bottom:.8mm}
.toc .n{font:600 9pt var(--fm);color:var(--amber-ink);width:9mm;flex:0 0 auto}
.toc .t{flex:1} .toc .pg{font:600 9pt var(--fd);color:var(--navy)}
.toc li:not(.sub) .t{font:600 10.5pt var(--fd);color:var(--navy)}
'''

def chrome_pdf(html_path, pdf_path, extra=()):
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=4000',
                    '--no-pdf-header-footer', f'--print-to-pdf={pdf_path}', *extra, html_path.resolve().as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def chrome_png(url, png_path, w=1920, h=1080):
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=1', f'--window-size={w},{h}', '--virtual-time-budget=4000',
                    f'--screenshot={png_path}', url], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ------------------------------------------------------------------ datos
TEAM = [('Giannina Guerrero', 'Directora del proyecto y frontend'), ('Nicolás Barra', 'Backend e inventario'),
        ('Ari Araya', 'Infraestructura y nube'), ('Skarlett Tropan', 'Calidad e impacto')]

BASE_19OCT = [
    ['Avance frente al plan', '54,9 % (73 de 133 días-actividad)', 'Atraso ≤ 3 días hábiles con causa', 'Verde'],
    ['Gasto ejecutado', 'US$ 10.346 (55 % de la base US$ 18.810)', 'Desviación ≤ 10 % del techo', 'Verde · 0 %'],
    ['Puntaje del hito de inventario', '4 / 5', '≥ 4 / 5', 'Verde'],
    ['Densidad de defectos', '3 por 1.000 líneas · 0 bloqueantes', '≤ 5 y 0 bloqueantes', 'Verde'],
    ['Contingencia', 'US$ 1.890 sin uso', 'Solo con razón escrita', '—'],
    ['Consumo de API', 'US$ 0 (tope US$ 120 / mes)', 'Dentro del tope', '—'],
]
HITOS = [
    ['Inventario validado', '19 oct 2026', '54,9 %', '54,9 %', 'US$ 10.346', 'Cumplido · 4 / 5'],
    ['Tablero operativo', '9 nov 2026', '78,2 %', '78,2 %', 'US$ 14.672', 'Cumplido en fecha · 4 / 5'],
    ['Tickets, pruebas y primer informe de impacto', '4 dic 2026', '97,7 %', '97,7 %', 'US$ 18.434', 'Cumplido en fecha · 4 / 5'],
    ['Cierre y traspaso', '9 dic 2026', '100 %', '100 %', 'US$ 18.810', 'Cumplido · 5 / 5 · acta firmada'],
]
# Valor ganado por corte. PV del Tablero-KPI (base × avance plan en % entero); EV con la misma regla sobre el avance real.
EVM_HEAD = ['Corte', 'Avance plan', 'Avance real', 'PV (US$)', 'EV (US$)', 'AC (US$)', 'SV', 'CV', 'SPI', 'CPI']
EVM = [
    ['19 oct', '54,9 %', '54,9 %', '10.346', '10.346', '10.346', '0', '0', '1,00', '1,00'],
    ['9 nov', '78,2 %', '78,2 %', '14.672', '14.672', '14.672', '0', '0', '1,00', '1,00'],
    ['4 dic', '97,7 %', '97,7 %', '18.434', '18.434', '18.434', '0', '0', '1,00', '1,00'],
    ['9 dic', '100 %', '100 %', '18.810', '18.810', '18.810', '0', '0', '1,00', '1,00'],
]
SPRINTS = [  # cumplimiento (meta ≥ 80 %) y reapertura (meta < 20 %)
    ['S1 · 14 – 27 oct', 'Tablero de comunidad (3.1)', '88 %', '10 %'],
    ['S2 · 28 oct – 10 nov', 'Tablero usable y priorización visual C-06 (3.2–3.4)', '81 %', '17 %'],
    ['S3 · 11 – 24 nov', 'Flujo y asignación de tickets con C-01b (4.2–4.3)', '84 %', '12 %'],
    ['S4 · 25 nov – 9 dic', 'Prueba en terreno, primer informe y traspaso (4.4, 5.4, 7)', '90 %', '8 %'],
]
CALIDAD = [
    ['19 oct · inventario', '3 (menores, corregidos)', '0', '4 / 5', '100 %'],
    ['9 nov · tablero', '4 (dos de usabilidad)', '0', '4 / 5', '100 %'],
    ['4 dic · tickets e informe', '2', '0', '4 / 5', '100 %'],
    ['9 dic · cierre', '1', '0', '5 / 5', '100 %'],
]
CAMBIOS = [
    ['C-01', 'Prioridad y fotografía en cada ticket', 'Fotografía (C-01a) cerrada. Prioridad y nota de texto (C-01b) construidas en S3, en reemplazo de una historia de menor valor.', 'Implementado (C-01b)'],
    ['C-02', 'Segundo punto de acopio', 'Sin implementación en la ventana del piloto.', 'Fuera de ventana'],
    ['C-03', 'Servicio externo de pago para el informe de impacto', 'Rechazado. El informe lo hizo el equipo.', 'Rechazado'],
    ['C-04', 'Regla de capacidad ante bloqueos', 'Vigente. Se aplicó en S2: parte de los indicadores (5.1) pasó de Giannina a Skarlett.', 'Aplicado (regla)'],
    ['C-05', 'Canal de asistencia con preguntas frecuentes (fase 1)', 'Diferido a una segunda fase en la revisión del 9 nov: sin capacidad para 13–22 días-persona y sin FAQ curado. Se retira el techo de US$ 21.040; queda US$ 20.700.', 'Diferido · fase 2'],
    ['C-06', 'Priorización visual en el tablero', 'Construida en S2 y entregada con el hito del 9 nov, sin moverlo.', 'Implementado'],
]
Q4 = ['¿Cómo se integrará el software en la organización y cómo se relacionan sus componentes y procesos con el resto de los servicios o flujos?',
      '¿Cuáles son las lecciones aprendidas y las áreas de mejora del equipo, y qué procedimientos podrían mejorarse?',
      'A partir de los datos y métricas clave, ¿cuál es el balance de cierre y cuáles son las áreas de éxito?',
      '¿Cuál fue su contribución al trabajo colectivo y qué aprendizajes destaca del proceso de gestión?']

RECUADROS = {
 'Giannina Guerrero': ('Dirigir y construir el tablero al mismo tiempo me dejó sobre mi capacidad en esa fase. En el próximo proyecto separo desde la línea base las horas de dirección y las de desarrollo, y reviso la carga por rol antes de aceptar un cambio.', None),
 'Nicolás Barra': ('Sostuve el inventario con 115,4 % de carga sin mover la ruta crítica, pero lo vimos cuando ya estaba encima. En el próximo proyecto estimo cada cambio técnico, como C-05, antes de que entre al backlog y reviso la carga del sprint antes de comprometer historias.', '[BORRADOR · Nicolás revisa]'),
 'Ari Araya': ('Registrar el gasto cada quincena y tener escrita la regla de detención sobre 10 % nos dejó cerrar en la base, sin tocar la contingencia. Aprendí que el techo se protege antes de construir: diferir C-05 evitó pedir US$ 21.040 y la API cerró en US$ 0. En el próximo proyecto fijo el tope de API y la lectura de consumo antes de habilitar cualquier servicio de nube.', '[BORRADOR · Ari revisa]'),
 'Skarlett Tropan': ('Medir la calidad con un umbral fijo, 5 defectos por 1.000 líneas y cero bloqueantes, nos dejó cerrar cada corte con evidencia y no con opinión. En el próximo proyecto dejo la sincronización de Trello con el Excel como paso fijo de cada sprint y saco el informe de impacto de esa misma fuente.', '[BORRADOR · Skarlett revisa]'),
}

Q3_COMUN = 'Cerramos el 9 de diciembre de 2026 con el 100 % del plan y US$ 18.810 de gasto, igual a la base, sin usar la contingencia de US$ 1.890 y con el techo de US$ 20.700 sin cambios. Los cuatro hitos se cumplieron en fecha y ninguno se reabrió. En cada corte el avance y el gasto fueron conformes al plan: 54,9 % y US$ 10.346 al 19 de octubre, 78,2 % y US$ 14.672 al 9 de noviembre, 97,7 % y US$ 18.434 al 4 de diciembre, y 100 % y US$ 18.810 al cierre. SPI y CPI quedaron en 1,00 y la desviación, en 0 %.'
RESPUESTAS = {
 'Giannina Guerrero': [
  'Kiran se integra en tres planos que ya existían: el trabajo en terreno, las decisiones de la dirección y la gestión del proyecto. El técnico registra el estado del kit, el inventario alimenta el tablero, el tablero ordena los tickets y los tickets alimentan el informe de impacto. Project Libre, Trello y el Excel miran el mismo plan desde fechas, trabajo y gasto. **Ejemplo.** Un kit deja de cargar, el técnico lo marca en falla y Kiran abre el ticket desde ese kit.',
  'Controlamos bien el costo y los cambios. Lo que más hay que mejorar es planificar la capacidad por rol desde la línea base, tener una sola fuente para cada cifra y abrir el registro de cambios desde el primer pedido.',
  Q3_COMUN + ' Los márgenes más estrechos estuvieron en la aceptación del primer hito, con 4 de 5, y en la carga del técnico local.',
  'Mi aporte fue sostener la coherencia del proyecto: acta, alcance y EDT, el tablero operativo, el registro de cambios y la relación con la dirección. Aprendí que dirigir es también decidir qué no se hace.',
 ],
 'Nicolás Barra': [
  'Kiran parte en terreno. El técnico registra el estado de cada kit y, si no hay señal, carga por lotes. Ese registro alimenta el inventario, donde cada kit tiene hogar, responsable y estado. Del inventario salen el tablero y los tickets, y de los tickets cerrados sale el dato del informe de impacto. **Ejemplo.** Un kit en falla abre un ticket con prioridad y nota de texto (C-01b), el soporte local lo ve en la cola (C-06) y se lo asigna al técnico. Lo que no entra es una aplicación para cada familia ni el segundo punto de acopio.',
  'Medimos tarde la carga por rol. Yo llegué a 115,4 % en la fase de inventario; se absorbió sin mover la ruta crítica, pero con poco margen. El procedimiento que mejoraría es estimar cada cambio técnico antes de que entre al backlog, como hicimos con C-05, y revisar la carga del sprint antes de comprometer historias. También dejaría fijo el respaldo de Trello en cada corte.',
  Q3_COMUN + ' Desde backend: los cuatro sprints quedaron sobre la meta de 80 % (88, 81, 84 y 90 %), la reapertura bajo 20 % y la integridad de estados de kit en 100 % en cada corte. El sprint más justo fue el S2, por la priorización visual. C-05 no se construyó: quedó diferido y su ficha técnica pasa a la segunda fase.',
  'Mi rol fue backend e inventario: el modelo de kits y hogares, el flujo de tickets y las integraciones. Llevé la parte técnica de C-01b y, con Ari, la evaluación técnica de C-05 y del depósito mínimo de información. Aprendí que el control de cambios protege al que construye: sin una ficha previa, un pedido como el lago de datos completo habría entrado al backlog sin capacidad. El backend corre en Google Cloud, en el mismo proyecto donde Ari controla el gasto.',
 ],
 'Ari Araya': [
  'La infraestructura es la base de la lámina 1. Ambientes, despliegue y roles de acceso sostienen inventario, tablero, tickets e impacto. El consumo de nube se controla cada quincena en el Excel financiero, que conversa con Project Libre y Trello en cada hito. **Ejemplo.** Antes de habilitar un servicio, como el del canal de asistencia, se fija el tope de API (US$ 120) y se revisa la consola. Fuera de la ventana quedan el GPU dedicado, el lago de datos empresarial y un modelo propio.',
  'Lo que funcionó fue registrar el gasto cada quincena y tener la regla de detención sobre 10 % escrita antes de necesitarla. Lo que mejoraría es revisar la carga por rol junto con la línea base y validar los montos entre documentos antes de cada entrega, para no repetir lo del rótulo de la contingencia (12 % en lugar de 10 %).',
  Q3_COMUN + ' En lo financiero, el gasto fue igual al plan en cada corte, el CPI quedó en 1,00 y la regla de detener el gasto no comprometido sobre 10 % nunca se activó. La API cerró en US$ 0, porque C-05 se difirió y el techo no subió a US$ 21.040.',
  'Mi rol fue infraestructura y nube: ambientes, accesos, despliegue y control del gasto. Llevé el Excel financiero, los topes de API y la lectura de consumo, y la estimación del costo variable de C-05 (US$ 200 a 340, estimación interna). Dejé dos ambientes en Google Cloud, pruebas y piloto, y el 9 de diciembre traspasé los accesos de administración a la dirección de la empresa social. Aprendí que un beneficio sin forma de medirlo no sirve para decidir; por eso no declaramos un ahorro fijo en dólares.',
 ],
 'Skarlett Tropan': [
  'Kiran se integra donde ya pasaba el trabajo: en terreno, en el soporte local y en la dirección. Mi tramo es el último de la cadena. Los estados validados del inventario y los tickets cerrados alimentan el informe de impacto, que llega a inversores y donantes a través de la dirección. Después viene la capacitación, con guía, taller y traspaso, para que el soporte local se quede con el tablero y los tickets. **Ejemplo.** Un kit pasa a falla, se abre el ticket, el técnico lo cierra y el kit vuelve a activo; esa cifra de kits activos es la que se reporta. Cuando el técnico atiende tickets todos los días con Kiran, eso ya es operación y no proyecto.',
  'Lo que mejor funcionó fue evaluar cada cambio antes de construir y tener reglas con umbral y acción. Lo que más hay que mejorar es medir la carga por rol desde la línea base: Giannina llegó a 133,3 %, Nicolás a 115,4 % y el técnico local a 144,7 % en su fase. Desde calidad, el procedimiento que yo mejoraría es la sincronización: que Trello, Project Libre y el Excel se crucen como paso fijo al cerrar cada sprint, con responsable y fecha, y que haya una sola fuente para cada cifra. Lo aprendimos con la contingencia, que figuró como 12 % y era 10 %.',
  Q3_COMUN + ' Las áreas de éxito son tres: cambios evaluados antes de construir, gasto que nunca se adelantó al trabajo y calidad bajo el umbral en los cuatro cortes (3, 4, 2 y 1 defectos por 1.000 líneas, sin bloqueantes).',
  'Mi rol fue calidad e impacto, y fui Scrum Master en la capa adaptativa: pruebas y evidencia en cada incremento (Definition of Done), densidad de defectos, informe de impacto y traspaso. En la Evaluación 2 presenté los hitos y el método de control de cambios. En el cierre armé la infografía de la lámina 2, entregué el primer informe de impacto el 4 de diciembre, hice las tres sesiones del taller (19 de noviembre, 2 y 3 de diciembre) con la guía breve y facilité la retrospectiva. Aprendí que una cifra sin fuente no sirve para decidir; por eso insistí en que el Excel fuera la fuente única de la lámina 2.',
 ],
}
BORR = {'Giannina Guerrero': '[RESUMEN · de su guion]', 'Nicolás Barra': '[BORRADOR · Nicolás revisa]',
        'Ari Araya': '[BORRADOR · Ari revisa]', 'Skarlett Tropan': '[BORRADOR · Skarlett revisa]'}

# Acuerdos del equipo para el cierre (Kiran es un proyecto ficticio). EQ-01 a EQ-04 son acuerdos; el resto, supuestos de apoyo con fuente en la Eva 2.
SUPUESTOS = [
    ['S-01 · Fecha de cierre (EQ-01)', 'Cierre informado al 9 de diciembre de 2026, con acta firmada ese día.', 'Acuerdo del equipo. Coincide con el hito «Cierre y traspaso, 5 al 9 dic» (informe Eva 2, §2.4) y con el material de Giannina.'],
    ['S-02 · Cifras posteriores al 19 oct (EQ-02)', 'Cifras conformes al plan en cada corte: avance y gasto iguales a lo planificado, SPI y CPI 1,00, desviación 0 %. PV = base × avance planificado en % entero; EV y AC coinciden con el PV.', 'Acuerdo del equipo. La regla de cálculo es la del Tablero-KPI (Eva 2): «gasto planificado = base × avance planificado en porcentaje entero».'],
    ['S-03 · Corte del 9 nov', 'Avance 78,2 %, gasto US$ 14.672, SPI 1,00, CPI 1,00. Hito aceptado en fecha con 4 / 5.', 'Acuerdo del equipo. Valores planificados del Tablero-KPI (Eva 2) y de la tabla 3 del guion de Giannina.'],
    ['S-04 · Corte del 4 dic', 'Avance 97,7 %, gasto US$ 18.434, SPI 1,00, CPI 1,00. Hito aceptado en fecha con 4 / 5. La prueba en terreno (4.4) se ejecutó en los 8 días planificados.', 'Acuerdo del equipo. Valores planificados del Tablero-KPI (Eva 2) y de la tabla 3 del guion de Giannina.'],
    ['S-05 · Cierre del 9 dic', '100 %, gasto US$ 18.810 igual a la base, SPI y CPI 1,00, desviación 0 %, contingencia sin uso, puntaje 5 / 5.', 'Acuerdo del equipo. Base US$ 18.810 y techo US$ 20.700 (Eva 2, §3.3); coincide con el material de Giannina.'],
    ['S-06 · Calidad y sprints', 'Defectos 3, 4, 2 y 1 por 1.000 líneas, sin bloqueantes. Sprints 88, 81, 84 y 90 %. Reapertura 10, 17, 12 y 8 %. Integridad de kits 100 % en cada corte.', 'Metas del informe Eva 2, §2.5: ≤ 5 defectos y 0 bloqueantes, sprint ≥ 80 %, reapertura < 20 %, sin cierre de hito si falla la integridad.'],
    ['S-07 · C-05 y techo (EQ-03)', 'Canal de asistencia (chatbot FAQ) diferido a una segunda fase en la revisión del 9 nov. Techo vigente US$ 20.700; API US$ 0.', 'Acuerdo del equipo. La Eva 2, §3.5, condiciona C-05 a capacidad, hitos intactos y financiamiento. Con S2 en 81 % y el técnico local planificado en 144,7 %, no había 13–22 días-persona.'],
    ['S-08 · Otros cambios', 'C-01b y C-06 implementados; C-04 aplicado en S2; C-02 fuera de ventana; C-03 rechazado.', 'Registro de cambios C-01 a C-06 (Eva 2, §2.2.2).'],
    ['S-09 · Capacitación y traspaso', 'Taller en tres sesiones (19 nov, 2 y 3 dic), guía breve entregada el 9 dic, accesos de administración traspasados a la dirección ese día.', 'Fechas del taller propuestas en la Eva 2 por la carga del técnico local.'],
    ['S-10 · Tecnología', 'Aplicación web en Google Cloud (ambientes de pruebas y piloto), con registro sin señal y sincronización por lotes.', 'Recursos técnicos (Eva 2, §3.4) e insumo de presupuesto de C-05 (Google Cloud).'],
    ['S-11 · Formato de la reunión (EQ-04)', 'Mixto: tres láminas HTML proyectadas y la lámina 2 en papel kraft con tarjetas por hito.', 'Acuerdo del equipo. La actividad 3.4.2 de la Unidad 3 pide apoyo visual análogo.'],
    ['S-12 · Retrospectiva', 'Sesión de 45 minutos el 7 dic con estrella de mar, alimentada por las retrospectivas de sprint S1 a S4. Los resultados son una propuesta para validar en la reunión.', 'Actividad 3.2.2 de la Unidad 3.'],
    ['S-13 · Pruebas ejecutadas y actas de hito', 'Seis pruebas (estados, integración, registro sin señal, accesos, informe y aceptación), todas aprobadas en su sprint; acta del 9 nov con los acuerdos sobre C-05, C-06 y C-04.', 'Definition of Done, metas de calidad y reglas de aceptación del Tablero-KPI (Eva 2); fechas de los sprints de la capa Scrum (Eva 1).'],
    ['S-14 · Código y continuidad', 'Repositorio de la aplicación con frontend, backend, infra y docs; rama principal = piloto. Desde el 9 dic la dirección administra y el soporte local opera.', 'EDT 6.3 y 6.4 y frontera proyecto / operación del acta (Eva 1); ambientes de Ari (S-10).'],
]
VALIDAR = [
    ['BORRADOR', 'Recuadros y respuestas en primera persona de Nicolás, Ari y Skarlett', 'Cada integrante', 'Lámina 3, guion y Anexo A'],
    ['PROPUESTA', 'Resultados de la retrospectiva y plan de acción (simulados)', 'Los cuatro, en la reunión', 'Capítulo 5 y lámina 3'],
    ['POR CONFIRMAR · equipo', 'Fecha del ensayo general con cronómetro', 'Los cuatro', 'Guion'],
]
