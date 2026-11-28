"""Arma equipo/laminas/index.html a partir de las láminas de Giannina.
- Lámina 1 y 3: contenido de Giannina sin cambios de texto. Se agregan marcadores de revisión
  y se completan los espacios en blanco de la lámina 3 con los resultados de la retrospectiva del 7 dic.
- Lámina 2: infografía de cierre (E03-L2-05). Cifras al 19-oct-2026 reales (Eva 2); desde el 9-nov,
  cifras conformes al plan (acuerdo del equipo), iguales a las de final/fuente/_comun.py.
"""
import re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
EVA3 = HERE.parent.parent
src = (EVA3 / 'giannina/laminas/index.html').read_text(encoding='utf-8')

def ic(paths):
    return f'<i class="ki" aria-hidden="true"><svg viewBox="0 0 24 24">{paths}</svg></i>'
I_FLAG = ic('<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>')
I_PCT = ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 3.5V12l6 6"/>')
I_COIN = ic('<circle cx="12" cy="12" r="8.5"/><path d="M14.5 9.2c-.5-.9-1.5-1.4-2.6-1.4-1.5 0-2.6.8-2.6 2s1.1 1.7 2.6 2 2.7.8 2.7 2.1-1.2 2-2.7 2c-1.2 0-2.2-.5-2.7-1.4"/><path d="M12 6v1.8"/><path d="M12 16.2V18"/>')
I_BUG = ic('<rect x="7" y="7" width="10" height="12" rx="5"/><path d="M12 11v8"/><path d="M4 12h3"/><path d="M17 12h3"/><path d="M5 7l2.5 2"/><path d="M19 7l-2.5 2"/><path d="M9 4.5l1.5 2"/><path d="M15 4.5l-1.5 2"/>')
I_SPR = ic('<path d="M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4"/><path d="M20 12a8 8 0 0 1-14 5.3"/><path d="M6 21v-4h4"/>')
I_KIT = ic('<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M4 10.5h16"/><path d="M12 5v11"/><path d="M9 20h6"/><path d="M12 16v4"/>')
I_BRANCH = ic('<circle cx="6" cy="6" r="2"/><path d="M6 8v3a4 4 0 0 0 4 4h8"/><path d="M15 12l3 3-3 3"/><path d="M6 8v12"/>')
I_STAR = ic('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>')
I_SHIELD = ic('<path d="M12 3.5l7 2.6v5.4c0 4.4-3 7.7-7 9-4-1.3-7-4.6-7-9V6.1z"/><path d="M9 12l2.2 2.2L15.5 10"/>')

P = lambda code, txt='': f'<span class="pend">[PENDIENTE {code}]{(" " + txt) if txt else ""}</span>'

CSS = r'''
/* ---------- Lámina 2: infografía de cierre (Skarlett Tropan, E03-L2-05) ---------- */
.pend{display:inline-block;font:600 14px/1.25 var(--font-data);letter-spacing:.02em;color:var(--amber-ink);background:var(--amber-soft);border:1px dashed var(--amber);padding:3px 7px;border-radius:var(--r)}
.l2{flex:1 1 auto;display:grid;grid-template-rows:auto auto 1fr;gap:26px;min-height:0}
.cutbar{display:flex;gap:12px;align-items:center;font:500 15px/1 var(--font-data);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.cutbar b{font-weight:500;color:var(--navy);background:var(--surface);border:1px solid var(--line);padding:9px 12px;border-radius:var(--r)}
.cutbar b.cur{background:var(--navy);color:#fbf8f2;border-color:var(--navy)}
.cutbar .pend{text-transform:none;font-size:15px;padding:7px 10px}
.cutbar .src{margin-left:auto;text-transform:none;letter-spacing:.02em}
.ms{display:grid;grid-template-columns:repeat(4,1fr);gap:0;background:var(--surface);border:1px solid var(--line-soft);border-radius:var(--r);box-shadow:var(--shadow)}
.m{padding:16px 22px;border-left:1px solid var(--line-soft);display:flex;flex-direction:column;gap:6px;position:relative}
.m:first-child{border-left:0}
.m .d{font:600 16px/1 var(--font-data);color:var(--navy)}
.m strong{font:700 21px/1.15 var(--font-display);color:var(--navy)}
.m .pl{font:400 16px/1.3 var(--font-body);color:var(--muted)}
.m .st{margin-top:4px}
.ok-chip{display:inline-block;font:600 14px/1.25 var(--font-data);color:#fff;background:var(--ok-ink);padding:4px 8px;border-radius:var(--r)}
.m.done{background:#f4f8f5}
.m.done::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--ok-ink)}
.m.next::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--amber)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.kpi{background:var(--surface);border:1px solid var(--line-soft);border-radius:var(--r);box-shadow:var(--shadow);padding:22px 22px;display:flex;flex-direction:column;gap:6px}
.kpi .h{display:flex;align-items:center;gap:10px;font:500 14px/1 var(--font-data);letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.kpi .v{font:800 44px/1 var(--font-display);letter-spacing:-.02em;color:var(--navy)}
.kpi .v small{font:600 18px/1 var(--font-display);color:var(--muted);margin-left:6px;letter-spacing:0}
.kpi .r{font:400 16px/1.35 var(--font-body);color:#3d4f5e}
.kpi .u{font:500 13.5px/1.3 var(--font-data);color:var(--muted)}
.kpi.core{border:2px solid var(--amber);background:#fffaf0}
.bar{position:relative;height:16px;background:var(--line-soft);border-radius:var(--r);margin:6px 0 2px}
.bar i{position:absolute;left:0;top:0;bottom:0;background:var(--navy);border-radius:var(--r)}
.bar .mk{position:absolute;top:-5px;bottom:-5px;width:2px;background:var(--amber-ink)}
.bar .mk.t{background:var(--alert-ink)}
.lowrow{display:grid;grid-template-columns:1.25fr 1fr;gap:16px;min-height:0}
.chg{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:10px}
.c{padding:10px 12px;border:1px solid var(--line-soft);border-left:4px solid var(--navy);background:#fff;border-radius:var(--r)}
.c b{display:block;font:700 16px/1.15 var(--font-display);color:var(--navy)}
.c span{display:block;font:400 14.5px/1.3 var(--font-body);color:var(--muted);margin-top:3px}
.c.ok{border-left-color:var(--ok-ink)} .c.no{border-left-color:var(--alert-ink)} .c.wait{border-left-color:var(--amber);background:#fffaf0}
.succ{list-style:none;display:flex;flex-direction:column;gap:14px;margin-top:10px}
.succ li{display:flex;gap:12px;align-items:flex-start}
.succ li .n-num{flex:0 0 auto}
.succ strong{display:block;font:700 18px/1.2 var(--font-display);color:var(--navy)}
.succ li>div>span{display:block;font:400 15.5px/1.35 var(--font-body);color:var(--muted)}
.balance{margin-top:12px;padding:12px 14px;background:var(--navy);color:#e7edf1;border-radius:var(--r);font:400 16px/1.4 var(--font-body)}
.balance b{color:#fbf8f2;font-family:var(--font-display)}
.balance .pend{background:transparent;color:var(--amber);border-color:var(--amber)}
.card.tight{padding:16px 20px}
/* Lámina 3: resultados de la retrospectiva sobre la plantilla de Giannina */
.draft-tag{display:inline-block;margin:2px 0 6px;font:600 12.5px/1.2 var(--font-data);letter-spacing:.06em;text-transform:uppercase;color:var(--amber-ink)}
.dl{list-style:none;display:flex;flex-direction:column;gap:12px}
.dl li{font:400 16px/1.38 var(--font-body);color:var(--navy);padding-left:14px;border-left:2px solid var(--line)}
.col.ok .dl li{border-left-color:var(--ok-ink)} .col.no .dl li{border-left-color:var(--alert-ink)} .col.imp .dl li{border-left-color:var(--amber)}
.person .mine.draft{font-size:15px;color:#3d4f5e}
.person.draft{border-left:4px dashed var(--amber)}
.revnote{margin-top:6px}
.lowrow3{display:grid;grid-template-columns:1.12fr 1fr 1fr;gap:16px;min-height:0}
.lowrow3 .chg{grid-template-columns:repeat(2,1fr);gap:8px}
.lowrow3 .c{padding:8px 10px}
.lowrow3 .c b{font-size:15px}
.lowrow3 .c span{font-size:14px;margin-top:2px}
.lowrow3 .succ{gap:10px}
.evm{width:100%;border-collapse:collapse;margin-top:10px;font:500 16px/1.2 var(--font-data);color:var(--navy)}
.evm th{font:600 13px/1 var(--font-data);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:right;padding:6px 6px;border-bottom:2px solid var(--line)}
.evm td{text-align:right;padding:7px 6px;border-bottom:1px solid var(--line-soft)}
.evm th:first-child,.evm td:first-child{text-align:left}
.evm td.w{color:var(--amber-ink);font-weight:600}
.evm tr.fin td{font-weight:700;border-bottom:0}
.m.fin{background:#eef5f0}
'''

# ---------- Lámina 2 ----------
L2 = f'''
<section class="slide" id="l2" data-n="2" aria-label="Lámina 2. Datos y métricas de cierre">
  <div class="frame">
    <div class="topline"><span class="section-tag">02 · Cierre</span><span class="tl-right">Datos y métricas de cierre<img src="assets/kiran-isotipo.svg" alt="" class="tl-k"></span></div>
    <h2>Cerramos en fecha, en la base y sin tocar la contingencia.</h2>
    <div class="l2">
      <div class="cutbar">Cortes <b>19 oct</b><b>9 nov</b><b>4 dic</b><b class="cur">9 dic · cierre</b><span class="src">Fuente única: Tablero-KPI-Kiran.xlsx · cifras conformes al plan (acuerdo del equipo)</span></div>
      <div>
        <div class="ms">
          <div class="m done"><span class="d">19 oct 2026</span><strong>Inventario validado</strong><span class="pl">Plan 54,9 % · real 54,9 %<br>US$ 10.346 · SPI 1,00 · CPI 1,00</span><span class="st"><span class="ok-chip">Cumplido · 4 / 5</span></span></div>
          <div class="m done"><span class="d">9 nov 2026</span><strong>Tablero operativo</strong><span class="pl">Plan = real 78,2 %<br>US$ 14.672 · SPI 1,00 · CPI 1,00</span><span class="st"><span class="ok-chip">Cumplido en fecha · 4 / 5</span></span></div>
          <div class="m done"><span class="d">4 dic 2026</span><strong>Tickets, pruebas e informe</strong><span class="pl">Plan = real 97,7 %<br>US$ 18.434 · SPI 1,00 · CPI 1,00</span><span class="st"><span class="ok-chip">Cumplido en fecha · 4 / 5</span></span></div>
          <div class="m done fin"><span class="d">9 dic 2026</span><strong>Cierre y traspaso</strong><span class="pl">Plan 100 % · real 100 %<br>US$ 18.810 · SPI 1,00 · CPI 1,00</span><span class="st"><span class="ok-chip">Acta firmada · 5 / 5</span></span></div>
        </div>
      </div>
      <div style="display:flex;flex-direction:column;gap:16px;min-height:0">
        <div class="kpis">
          <div class="kpi core"><span class="h">{I_PCT}Avance al cierre</span><span class="v">100 %</span><span class="r">133 de 133 días-actividad. Cifras conformes al plan en cada corte.</span><span class="u">SPI 1,00 en los cuatro cortes</span></div>
          <div class="kpi"><span class="h">{I_COIN}Gasto frente al techo</span><span class="v">US$ 18.810</span>
            <div class="bar" title="Gasto sobre techo"><i style="width:90.87%"></i><span class="mk t" style="left:99.6%" title="Techo"></span></div>
            <span class="u">Igual a la base · techo US$ 20.700</span><span class="r">Desviación 0 %. Umbral de detención: 10 %.</span></div>
          <div class="kpi"><span class="h">{I_SHIELD}Contingencia y API</span><span class="v">US$ 0<small>usados</small></span><span class="r">US$ 1.890 de contingencia liberados. API en US$ 0: C-05 pasó a fase 2.</span><span class="u">Techo sin subir a US$ 21.040</span></div>
          <div class="kpi"><span class="h">{I_BUG}Calidad</span><span class="v">1<small>por 1.000 líneas</small></span><span class="r">3 → 4 → 2 → 1 en los cuatro cortes. Cero bloqueantes. Meta: 5 o menos.</span><span class="u">Sprints 88 · 81 · 84 · 90 %</span></div>
        </div>
        <div class="lowrow3">
          <div class="card tight"><span class="kick">{I_PCT}Valor ganado por corte (US$)</span>
            <table class="evm"><thead><tr><th>Corte</th><th>PV</th><th>EV</th><th>AC</th><th>SPI</th><th>CPI</th></tr></thead><tbody>
              <tr><td>19 oct</td><td>10.346</td><td>10.346</td><td>10.346</td><td>1,00</td><td>1,00</td></tr>
              <tr><td>9 nov</td><td>14.672</td><td>14.672</td><td>14.672</td><td>1,00</td><td>1,00</td></tr>
              <tr><td>4 dic</td><td>18.434</td><td>18.434</td><td>18.434</td><td>1,00</td><td>1,00</td></tr>
              <tr class="fin"><td>9 dic</td><td>18.810</td><td>18.810</td><td>18.810</td><td>1,00</td><td>1,00</td></tr>
            </tbody></table>
            <p class="caption" style="margin-top:8px;font-size:14.5px">PV, EV y AC coinciden en cada corte: SPI y CPI 1,00, desviación 0 %.</p>
          </div>
          <div class="card tight"><span class="kick">{I_BRANCH}Cambios al cierre</span>
            <div class="chg">
              <div class="c ok"><b>C-01b · prioridad y nota</b><span>Construida en S3.</span></div>
              <div class="c ok"><b>C-06 · priorización visual</b><span>Entregada el 9 nov.</span></div>
              <div class="c ok"><b>C-04 · regla de capacidad</b><span>Aplicada en S2.</span></div>
              <div class="c wait"><b>C-05 · canal de asistencia</b><span>Diferido a fase 2.</span></div>
              <div class="c no"><b>C-02 · segundo acopio</b><span>Fuera de ventana.</span></div>
              <div class="c no"><b>C-03 · servicio externo</b><span>Rechazado.</span></div>
            </div>
          </div>
          <div class="card tight"><span class="kick">{I_STAR}Áreas de éxito</span>
            <ul class="succ">
              <li><span class="n-num sm">1</span><div><strong>Cuatro hitos en fecha</strong><span>Ningún corte reabierto.</span></div></li>
              <li><span class="n-num sm">2</span><div><strong>Gasto igual a la base</strong><span>CPI 1,00. Desviación 0 %.</span></div></li>
              <li><span class="n-num sm">3</span><div><strong>Cambios antes de construir</strong><span>Seis fichas, nada por fuera.</span></div></li>
            </ul>
            <div class="balance"><b>Riesgo que queda.</b> El técnico local, planificado en 144,7 %. Una fase 2 parte por ahí.</div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <p class="presenter">Skarlett Tropan</p>
</section>
'''

# ---------- Lámina 3: completar espacios en blanco ----------
DT = '<span class="draft-tag">Retrospectiva del 7 dic</span>'
COLS = {
 'Lo que el equipo hizo bien y conviene repetir.': [
   'Evaluamos cada solicitud (C-01 a C-06) en alcance, tiempo, costo y calidad antes de construir.',
   'Reglas de control con umbral y acción escritos: 3 días de atraso, 10 % de desviación, puntaje 4 / 5, 5 defectos por 1.000 líneas.',
   'Cuatro hitos en fecha y cierre en la base, con la contingencia intacta.',
   'Calidad bajo el umbral en los cuatro cortes, con cero bloqueantes abiertos.',
   'Cada corte se cerró con evidencia del Tablero-KPI, no con opinión.'],
 'Lo que nos costó o nos frenó durante la gestión.': [
   'Medimos la carga por rol tarde: Giannina 133,3 %, Nicolás 115,4 % y técnico local 144,7 % en su fase.',
   'Una misma cifra con dos rótulos: la contingencia figuró como 12 % y es 10 % de la base.',
   'La sincronización de Trello, Project Libre y Excel no quedó como paso fijo desde el primer sprint; se formalizó en el camino.',
   'El primer hito se aceptó justo en el mínimo, con 4 / 5.',
   'Dos incrementos pesados en el mismo sprint: tablero y C-06 en el S2.'],
 'Qué cambiaríamos en un próximo proyecto y cómo.': [
   'Armar la matriz de carga por rol junto con la línea base y revisarla antes de aceptar cada cambio.',
   'Sincronizar Trello, Project Libre y Excel como paso fijo del cierre de sprint, con responsable y fecha.',
   'Abrir la ficha de cambio desde la primera conversación, para que nada llegue al backlog por fuera.',
   'Validar con el soporte local antes de cada hito, para no llegar justo al mínimo.',
   'Fijar el tope de API y la lectura de consumo antes de habilitar un servicio de nube.'],
}
PEOPLE = {
 'Nicolás Barra': 'Sostuve el inventario con 115,4 % de carga sin mover la ruta crítica, pero lo vimos cuando ya estaba encima. En el próximo proyecto estimo cada cambio técnico, como C-05, antes de que entre al backlog y reviso la carga del sprint antes de comprometer historias.',
 'Skarlett Tropan': 'Medir la calidad con un umbral fijo, 5 defectos por 1.000 líneas y cero bloqueantes, nos dejó cerrar cada corte con evidencia y no con opinión. En el próximo proyecto dejo la sincronización de Trello con el Excel como paso fijo de cada sprint y saco el informe de impacto de esa misma fuente.',
 'Ari Araya': 'Registrar el gasto cada quincena y tener escrita la regla de detención sobre 10 % nos dejó cerrar en la base, sin tocar la contingencia. Aprendí que el techo se protege antes de construir: diferir C-05 evitó pedir US$ 21.040 y la API cerró en US$ 0. En el próximo proyecto fijo el tope de API y la lectura de consumo antes de habilitar cualquier servicio de nube.',
}

def build():
    h = src
    h = h.replace('<title>Kiran · Evaluación III · Láminas 1 y 3 · Giannina Guerrero</title>',
                  '<title>Kiran · Evaluación III · Láminas 1, 2 y 3 · Equipo Kiran</title>')
    h = h.replace('</style>', CSS + '\n</style>', 1)
    # L2 entre L1 y L3
    marker = '<section class="slide" id="l3"'
    assert marker in h
    h = h.replace(marker, L2 + '\n' + marker, 1)
    # L1 y L3 de Giannina: sin cambios (sus cifras de cierre coinciden con el escenario).
    # L3 columnas
    for guide, items in COLS.items():
        old = f'<p class="guide">{guide}</p><div class="write"></div>'
        assert old in h, guide
        new = f'<p class="guide">{guide}</p>{DT}<ul class="dl">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
        h = h.replace(old, new, 1)
    # L3 recuadros
    for name, txt in PEOPLE.items():
        pat = re.compile(r'<div class="card person"><div class="who"><strong>' + name +
                         r'</strong><span>([^<]*)</span></div><p class="guide">[^<]*</p><div class="write"></div></div>')
        m = pat.search(h); assert m, name
        h = h[:m.start()] + (f'<div class="card person"><div class="who"><strong>{name}</strong><span>{m.group(1)}</span></div>'
             f'<p class="mine">{txt}</p></div>') + h[m.end():]
    out = EVA3 / 'equipo/laminas/index.html'
    out.write_text(h, encoding='utf-8')
    print('ok', out)

if __name__ == '__main__':
    build()
