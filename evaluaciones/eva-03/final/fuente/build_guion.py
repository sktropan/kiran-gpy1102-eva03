"""Guion de la reunión de cierre para los cuatro integrantes: HTML -> PDF y DOCX."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'equipo/insumos'))
from _comun import *
from _docx_kiran import Doc

# (lámina, quién, tiempo, título, [párrafos que se dicen], pase o None, nota de escena)
B = [
 ('Portada', 'Giannina Guerrero', '0:45', 'Apertura',
  ['Buenas tardes. Somos el equipo Kiran: Giannina Guerrero, directora del proyecto y frontend; Nicolás Barra, backend e inventario; Ari Araya, infraestructura y nube, y Skarlett Tropan, calidad e impacto.',
   'Esta es la reunión de cierre del piloto de Kiran, el software de operación de una empresa social que entrega kits solares en una comunidad de India. Kiran no instala paneles: hace visible qué kit funciona, convierte cada falla en un ticket y sostiene el informe que reciben inversores y donantes.',
   'Venimos a mostrar tres cosas: cómo quedó integrado Kiran en la organización, con qué cifras cerramos y qué aprendimos como equipo.'],
  'Partimos por la integración.', 'Portada en pantalla. Los cuatro de pie, en el orden en que hablan.'),
 ('Lámina 1', 'Giannina Guerrero', '1:15', 'Lectura del mapa de integración',
  ['La idea de esta lámina es una: Kiran une el terreno con las decisiones de la empresa social.',
   'Se lee de arriba hacia abajo. Arriba está el control del proyecto: Project Libre con las fechas y la ruta crítica, Trello con el sprint y los bloqueos, el Excel con el gasto quincenal y el registro de cambios, donde todo se evalúa antes de construir.',
   'La franja ámbar es Kiran: el inventario alimenta el tablero, el tablero ordena los tickets y los tickets alimentan el informe de impacto. Abajo está quien decide y quien recibe: la dirección, los hogares y los inversores y donantes. Y a la derecha, la frontera del proyecto: capacitación, taller y traspaso. Después de eso, es operación.'],
  'Nicolás les cuenta cómo nace un ticket.', 'Señalar con la mano de arriba abajo; terminar apuntando a la frontera.'),
 ('Lámina 1', 'Nicolás Barra', '0:45', 'Inventario y tickets',
  ['Todo parte en terreno. El técnico registra el estado de cada kit: activo, en falla o de baja. Si no hay señal, registra igual y se carga por lotes cuando vuelve la red.',
   'Cuando un kit pasa a falla, Kiran abre el ticket desde ese mismo kit, con prioridad y una nota de texto. El soporte local lo ve en la cola del tablero, se lo asigna al técnico y, al cerrarlo, el kit vuelve a activo. Ese dato validado es el que llega al informe.',
   'Lo que dejamos fuera fue una aplicación para cada familia y un segundo punto de acopio.'],
  'Ari les explica en qué se apoya todo esto.', None),
 ('Lámina 1', 'Ari Araya', '0:40', 'Base técnica: accesos y despliegue',
  ['Todo eso corre sobre la base técnica de la lámina: roles de acceso, datos mínimos del hogar y el ambiente en la nube.',
   'Cada incremento se despliega solo si cumple la definición de terminado. El consumo de nube lo revisamos cada quincena, con un tope de API de 120 dólares al mes. Y quedan fuera de esta ventana el GPU dedicado, el lago de datos empresarial y un modelo propio.'],
  'Skarlett cierra la lámina con el traspaso.', None),
 ('Lámina 1', 'Skarlett Tropan', '0:45', 'Impacto, capacitación y traspaso',
  ['Mi tramo es el final de la cadena. El informe de impacto se arma con los datos validados de Kiran y lo hace el equipo, porque rechazamos el servicio externo de pago.',
   'El primero salió el 4 de diciembre. Para que la empresa social se quedara con Kiran hubo tres piezas: una guía breve para el soporte local, un taller en tres sesiones, el 19 de noviembre y el 2 y 3 de diciembre, y el traspaso operativo del 9 de diciembre.',
   'La frontera es clara: desde que el técnico atiende tickets todos los días con Kiran, eso ya no es proyecto, es operación de la empresa social.'],
  'Ahora, las cifras.', 'Avanzar a la lámina 2 con la flecha.'),
 ('Lámina 2', 'Skarlett Tropan', '1:30', 'Hitos, avance y calidad',
  ['Cerramos el 9 de diciembre en fecha, en la base y sin tocar la contingencia. Todas las cifras salen del tablero de indicadores, que es nuestra fuente única.',
   'Arriba están los cuatro hitos, y los cuatro se aceptaron en fecha. No fue perfecto: al 9 de noviembre íbamos en 76,7 % contra 78,2 % del plan, y al 4 de diciembre en 96,2 % contra 97,7 %. En los dos casos eran dos días-actividad en tareas con holgura, así que la ruta crítica no se movió. Al cierre llegamos al 100 %.',
   'En calidad nunca pasamos la meta de 5 defectos por cada mil líneas: 3, 4, 2 y 1 en los cuatro cortes, sin ningún bloqueante abierto.'],
  'Ari les muestra qué significa esto en plata.', 'Señalar la franja de hitos y después las tarjetas de avance y calidad. En papel kraft: pegar la tarjeta de cada corte.'),
 ('Lámina 2', 'Ari Araya', '1:00', 'Gasto, valor ganado y C-05',
  ['Cerramos con 18.810 dólares, exactamente la base, dentro del techo de 20.700, y la contingencia de 1.890 quedó sin usar.',
   'En la tabla de valor ganado se ve algo que aprendimos: en los cortes intermedios el CPI estuvo en 1,01, pero no era ahorro. Era trabajo que se había corrido. Por eso hay que leerlo junto con el SPI, que estaba en 0,99 y 0,98. Cuando se completó ese trabajo, el gasto volvió a la base.',
   'El canal de asistencia, C-05, pedía subir el techo a 21.040 dólares. En la revisión del 9 de noviembre lo diferimos a una segunda fase, porque no había capacidad para sus 13 a 22 días-persona. Por eso el techo no cambió y la API cerró en cero.'],
  'Nicolás les cuenta qué entró y qué quedó fuera.', None),
 ('Lámina 2', 'Nicolás Barra', '0:45', 'Cambios y sprints',
  ['Recibimos seis solicitudes de cambio y todas pasaron por el registro antes de construir. Construimos la prioridad con nota de texto en el ticket y la priorización visual, que se entregó el 9 de noviembre sin mover el hito. El segundo punto de acopio quedó fuera de la ventana y el servicio externo se rechazó.',
   'Los cuatro sprints quedaron sobre la meta de 80 %: 88, 81, 84 y 90 %. El más justo fue el segundo, porque juntó el tablero usable con la priorización visual.'],
  'Giannina cierra el balance.', None),
 ('Lámina 2', 'Giannina Guerrero', '0:30', 'Balance y áreas de éxito',
  ['En una frase: cerramos el 9 de diciembre con el 100 % del plan y 18.810 dólares, igual a la base, con los cuatro hitos aceptados en fecha.',
   'Nos quedamos con tres logros: hitos en fecha, un gasto que nunca se adelantó al trabajo y cambios evaluados antes de construir. El riesgo que queda para una segunda fase es el técnico local.'],
  'Ahora, lo que aprendimos.', 'Avanzar a la lámina 3.'),
 ('Lámina 3', 'Skarlett Tropan', '0:40', 'Cómo hicimos la retrospectiva',
  ['El 7 de diciembre hicimos la retrospectiva con la técnica de la estrella de mar: qué seguir haciendo, qué hacer más, qué hacer menos, qué dejar y qué empezar.',
   'La fortaleza más clara fue el control de cambios. La debilidad, que medimos tarde la carga de cada rol: Giannina llegó a 133 % en la fase del tablero, Nicolás a 115 % en el inventario y el técnico local a casi 145 % en la de tickets. Y el procedimiento que más mejoraríamos es sincronizar Trello, Project Libre y el Excel como paso fijo al cerrar cada sprint.',
   'Cada uno les cuenta su lección.'],
  None, 'PROPUESTA: el equipo valida o ajusta estos resultados en la reunión.'),
 ('Lámina 3', 'Giannina Guerrero', '0:25', 'Su recuadro', [RECUADROS['Giannina Guerrero'][0]], None, 'Texto suyo.'),
 ('Lámina 3', 'Nicolás Barra', '0:25', 'Su recuadro', [RECUADROS['Nicolás Barra'][0]], None, 'BORRADOR: Nicolás lo revisa y lo dice con sus palabras.'),
 ('Lámina 3', 'Ari Araya', '0:25', 'Su recuadro', [RECUADROS['Ari Araya'][0]], None, 'BORRADOR: Ari lo revisa y lo dice con sus palabras.'),
 ('Lámina 3', 'Skarlett Tropan', '0:25', 'Su recuadro', [RECUADROS['Skarlett Tropan'][0]], None, 'BORRADOR: Skarlett lo revisa y lo dice con sus palabras.'),
 ('Cierre', 'Giannina Guerrero', '0:30', 'Cierre y paso a preguntas',
  ['Para cerrar: Kiran queda en manos de la empresa social, con un registro de cada decisión que tomamos y de lo que aprendimos. Lo que más nos llevamos es que dirigir también es decidir qué no se hace.',
   'Gracias. Cualquiera de los cuatro puede responder sobre el recorrido completo.'],
  None, 'Lámina de preguntas en pantalla.'),
]

def total():
    s = 0
    for b in B:
        m, sec = b[2].split(':'); s += int(m) * 60 + int(sec)
    return f'{s // 60}:{s % 60:02d}'

SPEAKERS = [n for n, _ in TEAM]
def per_person():
    out = {}
    for b in B:
        m, sec = b[2].split(':'); out[b[1]] = out.get(b[1], 0) + int(m) * 60 + int(sec)
    return [[n, r, f'{out[n] // 60}:{out[n] % 60:02d}', ', '.join(sorted({b[0] for b in B if b[1] == n}, key=['Portada', 'Lámina 1', 'Lámina 2', 'Lámina 3', 'Cierre'].index))] for n, r in TEAM]

CSS = DOC_CSS.replace('Documentación y cierre', 'Guion de la reunión de cierre') + r'''
.blk{border:1px solid var(--line-soft);border-left:4px solid var(--navy);padding:3mm 4mm 2mm;margin:0 0 3.5mm;break-inside:avoid;background:#fff}
.blk.g{border-left-color:#10263d}.blk.n{border-left-color:#2c6650}.blk.a{border-left-color:#5a6b79}.blk.s{border-left-color:#e59a24}
.blk .hd{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:1.5mm}
.blk .who{font:700 10.5pt var(--fd);color:var(--navy)} .blk .who small{font:500 8pt var(--fm);color:var(--muted);letter-spacing:.06em;margin-left:2mm;text-transform:uppercase}
.blk .tm{font:600 9pt var(--fm);color:var(--amber-ink)}
.blk .say p{font-size:10.6pt;line-height:1.6;margin-bottom:1.8mm;text-align:left}
.blk .stage{font:400 8.4pt var(--fb);color:var(--muted);font-style:italic;margin:0 0 1.5mm}
.blk .pase{font:600 9pt var(--fb);color:var(--navy);background:var(--ivory);padding:1.4mm 2.5mm;display:inline-block;margin-top:.5mm}
.blk .pase::before{content:"Pase → ";color:var(--amber-ink);font-family:var(--fm)}
h2.lam{background:var(--navy);color:#fff;padding:2mm 3mm;border:0;font-size:11pt;margin-top:5mm}
.gcover{padding-top:10mm}
'''
cls = {'Giannina Guerrero': 'g', 'Nicolás Barra': 'n', 'Ari Araya': 'a', 'Skarlett Tropan': 's'}
role = dict(TEAM)

def html_doc():
    h = ('<section class="gcover"><h1><span class="num">Evaluación 3 · Reunión de cierre</span>Guion de la reunión de cierre de Kiran</h1>'
         '<div class="lead" style="border-left:3px solid var(--amber);padding-left:4mm;color:#33475a;margin-bottom:5mm">'
         + md(f'Guion para decir en voz alta, lámina por lámina, con tiempos y traspasos entre los cuatro integrantes. Duración total de la exposición: {total()} más preguntas. Si el tiempo que da el docente es menor, se recortan primero los bloques de 0:40 y 0:45.') + '</div>')
    h += TABLE(['Integrante', 'Rol', 'Tiempo', 'Dónde habla'], per_person(), 'Tabla 1. Tiempo de cada integrante.', (26, 34, 12, 28))
    h += CALLOUT('Kiran es un proyecto ficticio: las cifras desde el 9 de noviembre son el escenario de cierre del Anexo B del informe. Se dicen tal cual, sin redondear ni cambiar. Los recuadros de Nicolás, Ari y Skarlett son [BORRADOR] y cada uno los ajusta; los resultados de la retrospectiva son [PROPUESTA] y se validan en la reunión.', 'warn', 'Antes de ensayar.')
    h += UL(['**Ritmo.** Una idea por frase. Mirar a la audiencia, no a la pantalla.', '**Pases.** Cada pase nombra a quien sigue y adelanta su tema; quien recibe parte sin repetir.',
             '**Cifras.** Decirlas completas y con su lectura: «76,7 % contra 78,2 % del plan, en tareas con holgura».', '**Preguntas.** Responde primero quien lidera el tema; si la pregunta va a otra persona, responde esa persona.'])
    h += '</section>'
    cur = None
    for lam, who, tm, title, says, pase, stage in B:
        if lam != cur:
            h += f'<h2 class="lam">{lam}</h2>'; cur = lam
        h += (f'<div class="blk {cls[who]}"><div class="hd"><span class="who">{who}<small>{role[who]} · {md(title)}</small></span><span class="tm">{tm}</span></div>'
              + (f'<p class="stage">{md(stage)}</p>' if stage else '') + '<div class="say">' + ''.join(f'<p>{md(x)}</p>' for x in says) + '</div>'
              + (f'<span class="pase">{md(pase)}</span>' if pase else '') + '</div>')
    h += '<section class="chap"><h1><span class="num">Después de la exposición</span>Reparto de preguntas</h1>' + TABLE(['Si preguntan por…', 'Responde primero', 'Apoya'], [
        ['Integración, alcance, cambios, relación con la dirección', 'Giannina', 'Nicolás'],
        ['Inventario, tickets, sprints, C-05 en lo técnico', 'Nicolás', 'Ari'],
        ['Gasto, techo, contingencia, nube, API', 'Ari', 'Giannina'],
        ['Calidad, KPI, informe de impacto, capacitación, retrospectiva', 'Skarlett', 'Giannina'],
    ], 'Tabla 2. Quién responde. Preguntas modelo en Preguntas-probables-profesor.pdf.', (52, 24, 24)) + '<h2>Ensayo</h2>' + UL([
        'Un ensayo completo con las cinco pantallas y cronómetro [POR CONFIRMAR · equipo, fecha].',
        'Cada integrante responde al menos una pregunta fuera de su tramo (backlog E03-DEF-06).',
        'Se anotan los ajustes de cifra, relato o diseño y se aplican antes de la sala.'], 'check') + '</section>'
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Kiran · Guion de la reunión de cierre</title><style>{CSS}</style></head><body>{h}</body></html>'

def docx_doc(path):
    d = Doc('Kiran · Guion de la reunión de cierre · Evaluación 3')
    d.cover(FUENTE / '../../equipo/insumos/kiran-isotipo.png', 'GUION DE LA REUNIÓN DE CIERRE', 'Reunión de cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            f'Guion para los cuatro integrantes · Duración {total()} más preguntas', [list(t) for t in TEAM],
            'Equipo Kiran · cierre del piloto al 9-dic-2026 (escenario supuesto)')
    d.h1('Tiempos y reglas')
    d.table(['Integrante', 'Rol', 'Tiempo', 'Dónde habla'], per_person(), 'Tiempo de cada integrante.', widths=(4, 5, 2, 5))
    d.para('Kiran es un proyecto ficticio: las cifras desde el 9 de noviembre son el escenario de cierre del Anexo B del informe. Se dicen tal cual. Los recuadros de Nicolás, Ari y Skarlett son borradores que cada uno ajusta, y los resultados de la retrospectiva son una propuesta que se valida en la reunión.')
    cur = None
    for lam, who, tm, title, says, pase, stage in B:
        if lam != cur: d.h1(lam); cur = lam
        d.h2(f'{who} · {title} · {tm}')
        if stage: d.para(f'*{stage}*'.replace('*', ''), italic=True)
        for x in says: d.quote(x)
        if pase: d.para(f'**Pase:** {pase}')
    d.h1('Reparto de preguntas')
    d.table(['Si preguntan por…', 'Responde primero', 'Apoya'], [
        ['Integración, alcance, cambios, relación con la dirección', 'Giannina', 'Nicolás'],
        ['Inventario, tickets, sprints, C-05 en lo técnico', 'Nicolás', 'Ari'],
        ['Gasto, techo, contingencia, nube, API', 'Ari', 'Giannina'],
        ['Calidad, KPI, informe de impacto, capacitación, retrospectiva', 'Skarlett', 'Giannina']], 'Quién responde.', widths=(9, 3.5, 3.5))
    d.save(path)

hp = FUENTE / 'guion-reunion-cierre.html'; hp.write_text(html_doc(), encoding='utf-8')
chrome_pdf(hp, FINAL / 'Guion-reunion-cierre-4-integrantes.pdf')
docx_doc(FINAL / 'Guion-reunion-cierre-4-integrantes.docx')
print('ok', total())
