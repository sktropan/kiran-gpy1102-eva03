"""Arma equipo/laminas/index.html a partir de las láminas de Giannina.
- Lámina 1 y 3: contenido de Giannina sin cambios de texto. Se agregan marcadores de revisión
  y se completan los espacios en blanco de la lámina 3 con borradores marcados.
- Lámina 2: infografía de cierre (E03-L2-05), con cifras solo al 19-oct-2026 (Eva 2).
Regla: nada posterior al 19-oct se escribe como dato; va como [PENDIENTE EQ-0X].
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
/* Lámina 3: borradores agregados sobre la plantilla de Giannina */
.draft-tag{display:inline-block;margin:2px 0 6px;font:600 12.5px/1.2 var(--font-data);letter-spacing:.06em;text-transform:uppercase;color:var(--amber-ink)}
.dl{list-style:none;display:flex;flex-direction:column;gap:12px}
.dl li{font:400 16px/1.38 var(--font-body);color:var(--navy);padding-left:14px;border-left:2px solid var(--line)}
.col.ok .dl li{border-left-color:var(--ok-ink)} .col.no .dl li{border-left-color:var(--alert-ink)} .col.imp .dl li{border-left-color:var(--amber)}
.person .mine.draft{font-size:15px;color:#3d4f5e}
.person.draft{border-left:4px dashed var(--amber)}
.revnote{margin-top:6px}
'''

# ---------- Lámina 2 ----------
L2 = f'''
<section class="slide" id="l2" data-n="2" aria-label="Lámina 2. Datos y métricas de cierre">
  <div class="frame">
    <div class="topline"><span class="section-tag">02 · Cierre</span><span class="tl-right">Datos y métricas de cierre<img src="assets/kiran-isotipo.svg" alt="" class="tl-k"></span></div>
    <h2>Cifras de cierre: lo que ya está medido y lo que falta confirmar.</h2>
    <div class="l2">
      <div class="cutbar">Corte informado <b class="cur">19 oct 2026</b> Corte de cierre {P('EQ-01','fecha que acuerde el equipo')}<span class="src">Fuente única: Tablero-KPI-Kiran.xlsx y registro de cambios C-01 a C-06</span></div>
      <div>
        <div class="ms">
          <div class="m done"><span class="d">19 oct 2026</span><strong>Inventario validado</strong><span class="pl">Plan: 54,9 % de avance</span><span class="st"><span class="ok-chip">Cumplido · puntaje 4 / 5</span></span></div>
          <div class="m next"><span class="d">9 nov 2026</span><strong>Tablero operativo</strong><span class="pl">Plan: 78,2 % · US$ 14.672</span><span class="st">{P('EQ-01 · EQ-02','real y puntaje')}</span></div>
          <div class="m next"><span class="d">4 dic 2026</span><strong>Tickets, pruebas e informe</strong><span class="pl">Plan: 97,7 % · US$ 18.434</span><span class="st">{P('EQ-01 · EQ-02','real y puntaje')}</span></div>
          <div class="m next"><span class="d">5 al 9 dic 2026</span><strong>Cierre y traspaso</strong><span class="pl">Plan: 100 % · US$ 18.810</span><span class="st">{P('EQ-01 · EQ-02','real y puntaje')}</span></div>
        </div>
      </div>
      <div style="display:flex;flex-direction:column;gap:16px;min-height:0">
        <div class="kpis">
          <div class="kpi core"><span class="h">{I_PCT}Avance al 19 oct</span><span class="v">54,9 %</span><span class="r">73 de 133 días-actividad, igual al plan. Lo más pesado venía después.</span><span class="u">Al cierre: {P('EQ-02')}</span></div>
          <div class="kpi"><span class="h">{I_COIN}Gasto frente al techo</span><span class="v">US$ 10.346</span>
            <div class="bar" title="Gasto sobre techo"><i style="width:50%"></i><span class="mk" style="left:90.87%" title="Base"></span><span class="mk t" style="left:99.6%" title="Techo"></span></div>
            <span class="u">55 % de la base US$ 18.810 · techo US$ 20.700</span><span class="r">Desviación 0 %. Umbral de detención: 10 %.</span></div>
          <div class="kpi"><span class="h">{I_SHIELD}Contingencia y API</span><span class="v">US$ 0<small>usados</small></span><span class="r">Contingencia de US$ 1.890 sin uso. API en US$ 0 frente a un tope de US$ 120.</span><span class="u">Al cierre: {P('EQ-02 · EQ-03')}</span></div>
          <div class="kpi"><span class="h">{I_BUG}Calidad</span><span class="v">3<small>por 1.000 líneas</small></span><span class="r">Todos menores y corregidos. 0 bloqueantes abiertos. Meta: 5 o menos.</span><span class="u">Al cierre: {P('EQ-02')}</span></div>
        </div>
        <div class="lowrow">
          <div class="card tight"><span class="kick">{I_BRANCH}Estado de los cambios</span>
            <div class="chg">
              <div class="c ok"><b>C-01 · prioridad y nota</b><span>Condicionada a sustituir una historia. La fotografía se cerró.</span></div>
              <div class="c no"><b>C-02 · segundo acopio</b><span>Fuera de la ventana del piloto.</span></div>
              <div class="c no"><b>C-03 · servicio externo</b><span>Rechazado. El informe lo hace el equipo.</span></div>
              <div class="c ok"><b>C-04 · regla de capacidad</b><span>Vigente: bloqueo de más de 5 días se reasigna.</span></div>
              <div class="c ok"><b>C-06 · priorización visual</b><span>Aprobada con condición, sin mover el 9 nov.</span></div>
              <div class="c wait"><b>C-05 · canal de asistencia</b><span>Techo solicitado US$ 21.040 sin aprobar. {P('EQ-03')}</span></div>
            </div>
            <p class="caption" style="margin-top:10px;font-size:15px">Sprints (meta 80 %) e integridad de kits: {P('EQ-02','los carga Nicolás desde Trello')}</p>
          </div>
          <div class="card tight"><span class="kick">{I_STAR}Áreas de éxito al 19 oct</span>
            <ul class="succ">
              <li><span class="n-num sm">1</span><div><strong>Cambios antes de construir</strong><span>Seis solicitudes pasaron por el registro. Ninguna se construyó por fuera.</span></div></li>
              <li><span class="n-num sm">2</span><div><strong>Gasto al ritmo del avance</strong><span>55 % del gasto con 54,9 % del trabajo, sin tocar la contingencia.</span></div></li>
              <li><span class="n-num sm">3</span><div><strong>Calidad bajo el umbral</strong><span>3 defectos por 1.000 líneas y ningún bloqueante abierto.</span></div></li>
            </ul>
            <div class="balance"><b>Balance de cierre.</b> Se escribe cuando el equipo acuerde el corte, las cifras y el estado de C-05. {P('EQ-01 · EQ-02 · EQ-03')}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <p class="presenter">Skarlett Tropan</p>
</section>
'''

# ---------- Lámina 3: completar espacios en blanco ----------
DT = '<span class="draft-tag">Borrador para la retrospectiva · validan los cuatro (E03-L3-01)</span>'
COLS = {
 'Lo que el equipo hizo bien y conviene repetir.': [
   'Evaluamos cada solicitud (C-01 a C-06) en alcance, tiempo, costo y calidad antes de construir.',
   'Reglas de control con umbral y acción escritos: 3 días de atraso, 10 % de desviación, puntaje 4 / 5, 5 defectos por 1.000 líneas.',
   'Al 19 oct, gasto conforme al avance (0 % de desviación) y contingencia intacta.'],
 'Lo que nos costó o nos frenó durante la gestión.': [
   'Medimos la carga por rol tarde: Giannina 133,3 %, Nicolás 115,4 % y técnico local 144,7 % en su fase.',
   'Una misma cifra con dos rótulos: la contingencia figuró como 12 % y es 10 % de la base.',
   'El primer hito se aceptó justo en el mínimo, con 4 / 5.'],
 'Qué cambiaríamos en un próximo proyecto y cómo.': [
   'Armar la matriz de carga por rol junto con la línea base y revisarla antes de aceptar cada cambio.',
   'Sincronizar Trello, Project Libre y Excel como paso fijo del cierre de sprint, con responsable y fecha.',
   'Abrir la ficha de cambio desde la primera conversación, para que nada llegue al backlog por fuera.'],
}
PEOPLE = {
 'Nicolás Barra': 'Sostuve el inventario con 115,4 % de carga sin mover la ruta crítica, pero lo vimos cuando ya estaba encima. En el próximo proyecto estimo cada cambio técnico, como C-05, antes de que entre al backlog y reviso la carga del sprint antes de comprometer historias.',
 'Skarlett Tropan': 'Medir la calidad con un umbral fijo, 5 defectos por 1.000 líneas y cero bloqueantes, nos dejó cerrar el primer corte con evidencia y no con opinión. En el próximo proyecto dejo la sincronización de Trello con el Excel como paso fijo de cada sprint y saco el informe de impacto de esa misma fuente.',
 'Ari Araya': 'Registrar el gasto cada quincena y tener escrita la regla de detener el gasto no comprometido sobre 10 % nos dejó en 0 % de desviación al 19 de octubre. En el próximo proyecto fijo el tope de API y la lectura de consumo antes de habilitar cualquier servicio de nube.',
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
    # L1: nota de revisión en el pie, sin tocar el texto de Giannina
    cap1 = 'Los números corresponden a las cuentas de la EDT del plan.</p>'
    assert cap1 in h
    h = h.replace(cap1, 'Los números corresponden a las cuentas de la EDT del plan. ' +
                  P('EQ-01', 'los hitos posteriores al 19 oct se marcan como cumplidos solo con el corte acordado') + '</p>', 1)
    # L3 resultados: marcador junto a cifras posteriores al 19 oct
    for s in ['Del inventario del 19 de octubre al cierre del 9 de diciembre.</span>',
              '100 % del plan con US$ 18.810, igual a la base y sin desviación.</span>',
              'El canal de asistencia pasó a segunda fase.</span>']:
        assert s in h, s
    h = h.replace('Del inventario del 19 de octubre al cierre del 9 de diciembre.</span>',
                  'Del inventario del 19 de octubre al cierre del 9 de diciembre.</span><span class="revnote">' + P('EQ-01') + '</span>', 1)
    h = h.replace('100 % del plan con US$ 18.810, igual a la base y sin desviación.</span>',
                  '100 % del plan con US$ 18.810, igual a la base y sin desviación.</span><span class="revnote">' + P('EQ-02') + '</span>', 1)
    h = h.replace('El canal de asistencia pasó a segunda fase.</span>',
                  'El canal de asistencia pasó a segunda fase.</span><span class="revnote">' + P('EQ-03') + '</span>', 1)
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
        h = h[:m.start()] + (f'<div class="card person draft"><div class="who"><strong>{name}</strong><span>{m.group(1)}</span></div>'
             f'<span class="draft-tag" style="margin:0">Borrador · {name.split()[0]} revisa y ajusta</span><p class="mine draft">{txt}</p></div>') + h[m.end():]
    out = EVA3 / 'equipo/laminas/index.html'
    out.write_text(h, encoding='utf-8')
    print('ok', out)

if __name__ == '__main__':
    build()
