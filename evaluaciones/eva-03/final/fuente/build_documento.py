"""Documento final de la Eva 3 (Kiran) en HTML -> PDF con Chrome headless.
Fuente editable: este script y el HTML generado (eva03-kiran-final.html)."""
import re, sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import *

IMG = '../presentacion/export/'
def FIG(name, cap): return f'<figure class="img"><img src="{IMG}{name}" alt=""><figcaption>{md(cap)}</figcaption></figure>'


def _curva_s():
    """Curva S de PV, EV y AC por corte (SVG en línea), con los datos de EVM."""
    xs = {'14 sep': 0, '19 oct': 25, '9 nov': 40, '4 dic': 58, '9 dic': 63}  # días hábiles aprox. desde el inicio
    cortes = ['14 sep'] + [r[0] for r in EVM]
    num = lambda t: float(t.replace('.', '').replace(',', '.'))
    ser = {'PV': [0] + [num(r[3]) for r in EVM], 'EV': [0] + [num(r[4]) for r in EVM], 'AC': [0] + [num(r[5]) for r in EVM]}
    W, H, L, R, T, B = 640, 250, 58, 120, 14, 34
    X = lambda c: L + xs[c] / 63 * (W - L - R)
    Y = lambda v: T + (1 - v / 21000) * (H - T - B)
    g = []
    for v in (0, 5000, 10000, 15000, 20000):
        g.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#e7ddcc"/><text x="{L-6}" y="{Y(v)+3:.1f}" text-anchor="end" class="ax">{v:,}'.replace(',', '.') + '</text>')
    g.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(20700):.1f}" y2="{Y(20700):.1f}" stroke="#93432f" stroke-dasharray="4 3"/><text x="{W-R+6}" y="{Y(20700)+3:.1f}" class="lb" fill="#93432f">Techo 20.700</text>')
    for c in cortes:
        g.append(f'<line x1="{X(c):.1f}" x2="{X(c):.1f}" y1="{T}" y2="{H-B}" stroke="#efe7d8"/><text x="{X(c):.1f}" y="{H-B+14}" text-anchor="middle" class="ax">{c}</text>')
    sty = {'PV': ('#10263d', '5 3', 2.2), 'EV': ('#e59a24', '', 2.6), 'AC': ('#2c6650', '2 2', 1.8)}
    for k, (col, dash, w) in sty.items():
        pts = ' '.join(f'{X(c):.1f},{Y(v):.1f}' for c, v in zip(cortes, ser[k]))
        g.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
        g += [f'<circle cx="{X(c):.1f}" cy="{Y(v):.1f}" r="2.6" fill="{col}"/>' for c, v in zip(cortes[1:], ser[k][1:])]
    ley = [('PV · valor planificado', 'PV'), ('EV · valor ganado', 'EV'), ('AC · costo real', 'AC')]
    for i, (t, k) in enumerate(ley):
        col, dash, w = sty[k]; y = T + 70 + i * 18
        g.append(f'<line x1="{W-R+6}" x2="{W-R+26}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/><text x="{W-R+30}" y="{y+3}" class="lb">{t}</text>')
    for c, spi, cpi in [(r[0], r[8], r[9]) for r in EVM[1:3]]:
        g.append(f'<text x="{X(c):.1f}" y="{Y(num(dict((r[0], r[3]) for r in EVM)[c]))+18:.1f}" text-anchor="start" class="nt" dx="6">SPI {spi} · CPI {cpi}</text>')
    css = '<style>.ax{font:500 8px "IBM Plex Mono";fill:#5a6b79}.lb{font:500 8.5px "IBM Plex Sans";fill:#10263d}.nt{font:600 8px "IBM Plex Mono";fill:#8a5208}</style>'
    return (f'<figure class="img chart"><svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Curva S de valor ganado">{css}' + ''.join(g) +
            '</svg><figcaption>Figura 3. Curva S de PV, EV y AC (US$) por corte. Las tres líneas casi se superponen: los desvíos fueron chicos y se cerraron el 9 dic.</figcaption></figure>')
CURVA_S = _curva_s()

CH = []  # (id, num, title, [subtitles], body)
def chap(cid, num, title, lead, body, subs=()):
    CH.append((cid, num, title, list(subs), lead, body))

# ---------------------------------------------------------------- resumen
chap('resumen', '', 'Resumen ejecutivo',
 'Kiran es el software de operación de un piloto de kits solares de una empresa social en una comunidad de India. No instala paneles: hace visible el estado de cada kit, convierte cada falla en un ticket asignable y sostiene un informe de impacto creíble para inversores y donantes.',
 P('Este documento cierra el proyecto según la Unidad 3 de GPY1102: gestión de la integración (IL 3.1), retrospectiva y lecciones aprendidas (IL 3.2), documentación de cierre (IL 3.3) y comunicación de resultados a las partes interesadas (IL 3.4). Se apoya en el área de Gestión de la Integración del PMBOK 6.ª, en particular los procesos 4.4 *Gestionar el conocimiento del proyecto*, 4.6 *Realizar el control integrado de cambios* y 4.7 *Cerrar el proyecto o fase* (PMI, 2017).') +
 '<div class="kpis">'
 '<div class="kpi"><div class="h">Avance al cierre</div><div class="v">100 %</div><div class="r">133 de 133 días-actividad el 9 de diciembre. Cuatro hitos en fecha.</div></div>'
 '<div class="kpi"><div class="h">Gasto al cierre</div><div class="v">US$ 18.810</div><div class="r">Igual a la base. Techo US$ 20.700 sin cambios. Contingencia intacta.</div></div>'
 '<div class="kpi"><div class="h">SPI · CPI mínimos</div><div class="v">0,98 · 1,01</div><div class="r">Desvíos chicos en los cortes intermedios, dentro de las reglas.</div></div>'
 '<div class="kpi"><div class="h">Calidad al cierre</div><div class="v">1 / 1.000</div><div class="r">Defectos por 1.000 líneas. Cero bloqueantes en los cuatro cortes.</div></div></div>' +
 P('**Balance de cierre.** El piloto cerró el 9 de diciembre de 2026 conforme a la línea base: 100 % de avance, gasto igual a la base de US$ 18.810, sin usar la contingencia de US$ 1.890 y con los cuatro hitos aceptados en fecha. En los cortes intermedios hubo desvíos chicos y explicados: 76,7 % contra 78,2 % al 9 de noviembre y 96,2 % contra 97,7 % al 4 de diciembre (SPI 0,99 y 0,98), siempre en tareas con holgura, de modo que la ruta crítica no se movió.',
   '**Decisiones de cierre.** El canal de asistencia C-05 se difirió a una segunda fase en la revisión del 9 de noviembre, porque no había capacidad para sus 13 a 22 días-persona; el techo siguió en US$ 20.700 y la API cerró en US$ 0. La prioridad y nota en el ticket (C-01b) y la priorización visual (C-06) se construyeron sin mover ningún hito.',
   '**Lección principal del equipo.** La capacidad por rol se midió tarde: Giannina llegó a 133,3 % en la fase del tablero, Nicolás a 115,4 % en la de inventario y el técnico local a 144,7 % en la de tickets e informe. En el próximo proyecto, la matriz de carga por rol se arma junto con la línea base y se revisa antes de aceptar cada cambio.') +
 CALLOUT('Kiran es un proyecto ficticio del curso. Las cifras al 19 de octubre son las que el equipo informó en la Evaluación 2; las posteriores forman un escenario de cierre supuesto, construido con la línea base, las reglas y los valores planificados de la Evaluación 2. Cada supuesto y su fuente están en el Anexo B.', 'note', 'Sobre las cifras.'))

# ---------------------------------------------------------------- 1 contexto
chap('contexto', '1', 'Contexto, alcance y línea base del cierre',
 'El cierre se mide contra lo que el equipo comprometió en la Evaluación 1 y controló en la Evaluación 2. Esta sección deja a la vista esa línea base.',
 '<h2>1.1 Caso y objetivo del piloto</h2>' +
 P('La empresa social entrega kits solares en una comunidad desfavorecida, con financiamiento mixto de inversores de impacto, subsidios y socios tecnológicos. El problema que Kiran resuelve es de visibilidad: sin un inventario vivo no se sabe qué kit está activo, cuál falló y qué informar a quien financia. El piloto corre del 14 de septiembre al 9 de diciembre de 2026 (63 días hábiles), con un techo aprobado de US$ 20.700.') +
 '<h2>1.2 Alcance: EDT de primer nivel</h2>' +
 TABLE(['Cuenta', 'Componente', 'Paquetes de trabajo'], [
   ['1', 'Dirección del proyecto', '1.1 Acta e interesados · 1.2 Plan y línea base · 1.3 Riesgos y comunicación'],
   ['2', 'Inventario de kits y hogares', '2.1 Modelo de datos · 2.2 Estados · 2.3 Carga inicial · 2.4 Validación local'],
   ['3', 'Tablero operativo', '3.1 Vista general · 3.2 Vista individual · 3.3 Indicadores · 3.4 Usabilidad'],
   ['4', 'Monitoreo, tickets y mantención', '4.1 Rendimiento · 4.2 Flujo de tickets · 4.3 Asignación · 4.4 Prueba en terreno'],
   ['5', 'Impacto y reportes', '5.1 Indicadores · 5.2 Informe periódico · 5.3 Exportación · 5.4 Primera entrega'],
   ['6', 'Privacidad, accesos y despliegue', '6.1 Roles · 6.2 Datos de hogares · 6.3 Ambiente · 6.4 Puesta en marcha'],
   ['7', 'Capacitación y transición', '7.1 Material · 7.2 Taller · 7.3 Traspaso operativo'],
 ], 'Tabla 1. EDT de primer nivel (regla del 100 %). Fuente: Alcance, EDT y exclusiones, Evaluación 1.', (8, 30, 62)) +
 P('**Fuera de alcance, por escrito desde el acta:** fabricar o instalar paneles, tendido eléctrico, microfinanzas, expansión a otras regiones, una aplicación para cada familia y la operación continua después del piloto.') +
 '<h2>1.3 Hitos y ruta crítica</h2>' +
 P('La ruta crítica es el camino A, inventario-tablero-tickets (1.1-2.1-2.2-2.3-3.1-3.2-4.2-4.3-4.4-5.4-7.3), de 63 días y holgura cero. Privacidad y despliegue (camino B) tiene 23 días de holgura y los indicadores de impacto (camino C), 25. El enfoque es híbrido: la línea base, los estados del kit y la fecha del donante son predictivos (Project Libre); el tablero y los tickets se iteran en sprints Scrum (Trello).') +
 TABLE(['Hito', 'Fecha', 'Avance plan', 'Avance real', 'Gasto real', 'Estado'], HITOS,
       'Tabla 2. Hitos del piloto. Plan del Tablero-KPI; valores reales desde el 9 nov según el escenario de cierre (Anexo B).', (30, 13, 12, 12, 13, 20)) +
 '<h2>1.4 Recursos y presupuesto</h2>' +
 P('Cuatro roles de desarrollo y un técnico local a 0,4 de jornada, que es el recurso más frágil: si no carga datos, la ruta crítica se rompe aunque el código esté listo. La base del plan es US$ 18.810 y la contingencia US$ 1.890, el 10 % de la base (la Evaluación 1 la rotuló como 12 %; se corrigió sin cambiar montos). El techo de US$ 21.040 que se pidió para C-05 no se aprobó: al diferir el canal, la solicitud se retiró y el techo quedó en US$ 20.700.'),
 ['1.1 Caso y objetivo del piloto', '1.2 Alcance: EDT de primer nivel', '1.3 Hitos y ruta crítica', '1.4 Recursos y presupuesto'])

# ---------------------------------------------------------------- 2 integración
chap('integracion', '2', 'Gestión de la integración (lámina 1)',
 'La integración asegura que los componentes del proyecto trabajen como un todo y que el software calce con la realidad de la organización (Unidad 3, 3.1.1). En Kiran se ve en dos niveles: cómo el producto entra en la operación de la empresa social y cómo las herramientas de gestión miran el mismo plan.',
 '<h2>2.1 Procesos de integración del PMBOK aplicados a Kiran</h2>' +
 TABLE(['Proceso (PMBOK 6.ª, cap. 4)', 'Cómo se aplicó en Kiran', 'Evidencia'], [
   ['4.1 Desarrollar el acta', 'Acta con piloto de software, directora, techo de US$ 20.700 y frontera proyecto / operación', 'Evaluación 1, acta'],
   ['4.2 Desarrollar el plan', 'Línea base en Project Libre (EDT, CPM, hitos) y capa Scrum con Definition of Done', 'Cronograma-Kiran.xml, capa-scrum.md'],
   ['4.3 Dirigir y gestionar el trabajo', 'Sprints en Trello, límite de 2 trabajos en curso por persona', 'Tablero Trello del equipo'],
   ['4.4 Gestionar el conocimiento', 'Repositorio único de entregables, retrospectiva y lecciones registradas', 'Repositorio del equipo, sección 5'],
   ['4.5 Monitorear y controlar', 'Tablero de KPI con semáforos y reglas de acción en cada corte', 'Tablero-KPI-Kiran.xlsx'],
   ['4.6 Control integrado de cambios', 'Registro C-01 a C-06: se evalúa alcance, tiempo, costo y calidad antes de construir', 'Gestión de cambios, Evaluación 2'],
   ['4.7 Cerrar el proyecto', 'Aceptación de hitos, traspaso operativo, cierre financiero, archivo y acta de cierre', 'Sección 6 de este documento'],
 ], 'Tabla 3. Procesos de gestión de la integración y su aplicación en el piloto.', (27, 49, 24)) +
 '<h2>2.2 Mapa de integración</h2>' +
 FIG('1-Lamina-Integracion.png', 'Figura 1. Lámina 1. Integración de Kiran en la operación de la empresa social (Giannina Guerrero, contenido sin modificar).') +
 P('La lámina se lee de arriba abajo. Arriba está el control del proyecto: Project Libre (fechas y ruta crítica), Trello (sprint y bloqueos), Excel financiero (gasto quincenal) y el registro de cambios. Debajo, el terreno, donde el técnico y el soporte local registran, priorizan y atienden. Al centro, la franja ámbar de Kiran: inventario, tablero, tickets e impacto, que se alimentan en ese orden. Más abajo, la organización que decide y recibe: la dirección, los hogares (beneficiarios indirectos) y los inversores y donantes. A la derecha, la frontera: capacitación y traspaso, y después la operación.') +
 '<h2>2.3 Dependencias, requisitos de integración y conflictos</h2>' +
 P('**Dependencias.** El inventario (2) alimenta el tablero (3); la vista individual (3.2) alimenta los tickets (4.2); los tickets en terreno (4.4) alimentan el primer reporte (5.4). Privacidad y despliegue (6) corren en paralelo, pero la puesta en marcha (6.4) espera la carga inicial (2.3). La capacitación (7) espera software usable.') +
 TABLE(['Requisito (3.1.1)', 'Cómo lo resuelve Kiran'], [
   ['Compatibilidad', 'Un solo modelo de datos (comunidad, hogar, kit) compartido por inventario, tablero, tickets e informe. Los estados del kit no cambian con C-06: la cola solo ordena y filtra.'],
   ['Interoperabilidad', 'Exportación del informe para inversores y donantes; carga por lotes cuando no hay señal; en la segunda fase, escalamiento del canal de asistencia (C-05) a ticket o persona.'],
   ['Escalabilidad', 'Nube que crece sin comprar servidores, con tope de API y lectura quincenal del consumo. El lago de datos completo queda fuera de la ventana.'],
 ], 'Tabla 4. Requisitos de integración.', (22, 78)) +
 TABLE(['Riesgo o conflicto de integración', 'Efecto', 'Mitigación'], [
   ['Conectividad irregular en terreno', 'El inventario miente y se rompe la ruta crítica', 'Carga por lotes; validación con soporte local (2.4)'],
   ['Sobrecarga del técnico local (144,7 % en tickets e informe)', 'Atraso en la prueba en terreno (4.4)', 'Taller en tres sesiones (19 nov, 2 y 3 dic); 20 % de capacidad libre del S4. La prueba tomó 9 días y no movió el hito'],
   ['Herramientas desincronizadas (Trello, Project Libre, Excel)', 'Cifras distintas para el mismo corte', 'Sincronización como paso fijo del cierre de sprint (sección 4.4)'],
   ['Cambio construido fuera de registro', 'El plan deja de representar el compromiso', 'Control integrado de cambios antes de construir'],
   ['Datos de hogares', 'Riesgo legal y de confianza', 'Datos mínimos, roles 6.1, tratamiento 6.2, alineación con ISO/IEC 27701'],
 ], 'Tabla 5. Conflictos de integración identificados y su mitigación.', (34, 30, 36)) +
 '<h2>2.4 Estrategia de integración y plan de acción</h2>' +
 P('**Estrategia.** Kiran se integró de forma incremental, siguiendo la ruta crítica: cada componente entró al ambiente de pruebas solo cuando su antecesor estaba validado (inventario → tablero → tickets → impacto) y pasó al ambiente piloto solo si cumplía la Definition of Done. Tres reglas sostienen la coherencia: un único modelo de datos para todos los módulos, un punto de control en cada hito con las tres fuentes cuadradas (Trello, Project Libre y Excel) y ningún cambio construido sin pasar por el registro. La tabla siguiente baja cada conflicto de la tabla anterior a una acción con responsable, fecha y resultado.') +
 TABLE(['Conflicto', 'Acción', 'Responsable', 'Cuándo', 'Resultado al cierre'], [
   ['Conectividad irregular', 'Registro sin señal con carga por lotes y validación semanal del inventario con el soporte local', 'Nicolás', 'S1, antes del 19 oct', 'Inventario validado en fecha; integridad de kits 100 % en cada corte'],
   ['Carga de Giannina (133,3 % en la fase del tablero)', 'Regla C-04: los indicadores 5.1 pasan a Skarlett', 'Giannina', 'S2', 'Hito del 9 nov aceptado en fecha con 4 / 5'],
   ['Sobrecarga del técnico local', 'Taller repartido en tres sesiones y uso del 20 % de capacidad libre del S4', 'Skarlett y Giannina', '19 nov, 2 y 3 dic', 'Prueba en terreno en 9 días; hito del 4 dic en fecha'],
   ['Herramientas desincronizadas', 'Sincronización de las tres fuentes como paso fijo del cierre de sprint', 'Skarlett', 'Cierre de S1 a S4', 'Ninguna cifra publicada sin cuadrar'],
   ['Cambios fuera de registro', 'Ficha de cambio y decisión en la revisión de hito, con efecto en alcance, tiempo, costo y calidad', 'Giannina', 'Cada revisión de hito', 'Seis solicitudes evaluadas; ninguna construida por fuera; C-05 diferido'],
   ['Datos de hogares', 'Roles (6.1) y tratamiento (6.2) listos antes de la puesta en marcha (6.4)', 'Ari', 'Antes de 6.4', 'Accesos traspasados el 9 dic y cuentas del equipo dadas de baja'],
 ], 'Tabla 6. Plan de acción de la integración (escenario de cierre, Anexo B).', (19, 31, 13, 14, 23)) +
 '<h2>2.5 Documentos de respaldo para las partes interesadas</h2>' +
 TABLE(['Documento', 'Qué contiene', 'Para quién', 'Dónde está'], [
   ['Informe de estado por corte', 'Avance, gasto, SPI, CPI y semáforos al 19 oct, 9 nov, 4 dic y 9 dic', 'Dirección', 'Tablero-KPI y sección 4.1'],
   ['Actas de revisión de hito', 'Puntaje de la contraparte, decisiones y pendientes de cada hito', 'Dirección y contraparte', 'Acta del 9 nov abajo; las demás en el archivo del proyecto'],
   ['Registro de cambios', 'C-01 a C-06 con su decisión y estado final', 'Dirección y equipo', 'Sección 4.5'],
   ['Documentación técnica y guía de uso', 'Módulos, pruebas, despliegue, mantención y pasos por usuario', 'Soporte local y quien mantenga', 'Capítulo 3'],
   ['Informe de impacto', 'Kits activos, fallas y tiempos de atención', 'Inversores y donantes', 'Entregado el 4 dic'],
   ['Acta de cierre', 'Resultado frente a la línea base, cambios, traspaso y firmas', 'Dirección y contraparte', 'Sección 6.1'],
 ], 'Tabla 7. Documentos de respaldo de la integración.', (24, 36, 18, 22)) +
 TABLE(['Campo', 'Acta de revisión del hito «Tablero operativo» · 9 nov 2026'], [
   ['Asistentes', 'Dirección de la empresa social, soporte local (contraparte) y los cuatro integrantes'],
   ['Estado', 'Avance 76,7 % contra 78,2 % (SPI 0,99); gasto US$ 14.380 (CPI 1,01); hito aceptado con 4 / 5'],
   ['Acuerdos', 'C-05 se difiere a una segunda fase y se retira la solicitud de techo de US$ 21.040. C-06 queda entregado sin tocar los estados del kit. Se mantiene la regla C-04 para los indicadores.'],
   ['Pendientes', 'Recuperar los 2 días-actividad del camino C (holgura de 25 días) antes del 4 dic. Responsable: Skarlett.'],
 ], 'Tabla 8. Acta de revisión de hito (ejemplo, escenario de cierre).', (18, 82)) +
 '<h2>2.6 Fichas de insumo de la lámina 1</h2>' +
 '<h3>Inventario, tickets y datos de hogares (Nicolás Barra) <span class="draft">BORRADOR · Nicolás revisa</span></h3>' +
 P('Cada kit tiene hogar, responsable y estado: activo, en falla o de baja. El ticket nace de un kit en falla, se asigna al soporte local y se cierra con registro; con C-01b lleva prioridad y nota de texto, sin fotografía. Los estados validados y los tickets cerrados alimentan el informe de impacto. Queda fuera una aplicación para cada familia, el segundo punto de acopio (C-02) y el lago de datos completo.') +
 '<h3>Infraestructura, accesos y despliegue (Ari Araya) <span class="draft">BORRADOR · Ari revisa</span></h3>' +
 P('Dos ambientes en Google Cloud: pruebas y piloto. Cada incremento se despliega solo si cumple la Definition of Done. Roles de acceso por perfil. Registro quincenal del gasto y tope de API de US$ 120 al mes; si la desviación pasa del 10 %, se detiene el gasto no comprometido. Fuera de la ventana: GPU dedicado, lago de datos empresarial y modelo propio. El 9 de diciembre, los accesos de administración pasaron a la dirección de la empresa social y las cuentas del equipo quedaron dadas de baja.') +
 '<h3>Impacto, capacitación y traspaso (Skarlett Tropan)</h3>' +
 P('El informe de impacto se arma con los datos validados de Kiran y lo elabora el equipo, porque el servicio externo (C-03) se rechazó; el primero se entregó el 4 de diciembre. La capacitación tuvo tres piezas: guía breve para el soporte local (7.1, entregada el 9 de diciembre), taller en la comunidad (7.2, tres sesiones: 19 de noviembre, 2 y 3 de diciembre, repartidas por la carga del técnico) y traspaso operativo (7.3, el 9 de diciembre). **Frontera:** cuando el técnico atiende tickets todos los días con Kiran, eso es operación de la empresa social y deja de ser proyecto.') +
 TABLE(['Quién recibe', 'Qué recibe', 'Para qué'], [
   ['Dirección de la empresa social', 'Indicadores de inventario y tickets en cada hito', 'Decidir dónde intervenir; aprobar o no cambios como C-05'],
   ['Inversores y donantes (vía dirección)', 'Informe de impacto exportable', 'Confiar en que la cifra se sostiene en la operación'],
   ['Soporte local', 'Tablero con cola priorizada (C-06) y tickets', 'Atender primero lo que está caído'],
   ['Técnico local', 'Kit, estado y ticket asignado', 'Registrar estado y cierre en terreno'],
 ], 'Tabla 6. Destinatarios de la información de impacto.', (30, 36, 34)),
 ['2.1 Procesos de integración del PMBOK', '2.2 Mapa de integración', '2.3 Dependencias, requisitos y conflictos', '2.4 Estrategia y plan de acción', '2.5 Documentos de respaldo', '2.6 Fichas de insumo de la lámina 1'])

# ---------------------------------------------------------------- 3 documentación técnica
chap('tecnica', '3', 'Documentación técnica y manual de usuario',
 'La documentación de cierre no es un trámite: es lo que permite que otros mantengan y usen el software (Unidad 3, 3.3.1). Esta sección resume la documentación técnica y la guía de uso que se traspasan a la empresa social.',
 '<h2>3.1 Arquitectura lógica</h2>' +
 TABLE(['Módulo', 'Responsabilidad', 'Datos principales', 'EDT'], [
   ['Inventario', 'Registrar comunidades, hogares y kits con su estado', 'Comunidad, hogar, kit, responsable, estado', '2'],
   ['Tablero operativo', 'Vista general, vista por kit, indicadores y cola priorizada', 'Lecturas del inventario y de los tickets', '3'],
   ['Tickets', 'Abrir desde un kit en falla, asignar, atender y cerrar', 'Ticket, prioridad, nota, asignado, fechas', '4'],
   ['Impacto', 'Calcular indicadores y exportar el informe', 'Kits activos, fallas, tiempos de atención', '5'],
   ['Accesos y despliegue', 'Roles, tratamiento de datos, ambientes', 'Usuarios, roles, registro de acceso', '6'],
 ], 'Tabla 7. Módulos de Kiran. Aplicación web en Google Cloud, con registro sin señal y sincronización por lotes (supuesto S-10).', (18, 38, 32, 12)) +
 P('**Estados del kit.** Activo, en falla o de baja. Un kit en falla abre un ticket; al cerrarse, el kit vuelve a activo. La baja lo saca del inventario activo. Los estados son parte de la línea base y no se rediseñan en un sprint; cambiarlos exige control de cambios.') +
 '<h2>3.2 Pruebas y calidad</h2>' +
 UL(['**Definition of Done:** se muestra en el ambiente, cumple el criterio del paquete, Skarlett dejó evidencia de prueba y, si toca datos del hogar, respeta los roles.',
     '**Densidad de defectos:** defectos del periodo sobre líneas cambiadas por 1.000; meta de 5 o menos y cero bloqueantes abiertos al corte. Por corte: 3, 4, 2 y 1, sin bloqueantes abiertos.',
     '**Prueba en terreno (4.4):** estimada con PERT (5 / 7 / 13 días, media 7,67, se planifican 8), porque depende de la señal y del técnico. Tomó 9 días; el día extra se cubrió con el 20 % de capacidad libre del S4.',
     '**Aceptación de hito:** puntaje de contraparte de al menos 4 / 5; si no se alcanza, se reabre el corte.']) +
 TABLE(['Prueba', 'Qué se verificó', 'Cuándo', 'Resultado'], [
   ['Estados del kit', 'Transiciones activo → en falla → activo y paso a baja; hogar y responsable siempre presentes', 'S1 y S2', 'Aprobada; integridad de kits 100 %'],
   ['Integración inventario-tablero-tickets', 'Un kit en falla abre un ticket, aparece en la cola priorizada (C-06) y vuelve a activo al cerrar', 'S3', 'Aprobada; reapertura 12 % (meta < 20 %)'],
   ['Registro sin señal', 'Registro en terreno sin red y carga por lotes al volver la señal, sin duplicados', 'S3 y S4', 'Aprobada en la prueba en terreno (4.4)'],
   ['Accesos y datos de hogares', 'Cada perfil ve solo lo que su rol permite', 'Antes de 6.4', 'Aprobada; roles verificados antes de la puesta en marcha'],
   ['Informe de impacto', 'Las cifras exportadas calzan con el tablero del mismo día', '4 dic', 'Aprobada; informe enviado'],
   ['Aceptación de la contraparte', 'Puntaje por hito con el mínimo de 4 / 5', 'Cada hito', '4, 4, 4 y 5 / 5'],
 ], 'Tabla 11. Pruebas ejecutadas (escenario de cierre, supuesto S-13).', (22, 42, 13, 23)) +
 '<h2>3.3 Código fuente, despliegue y mantención</h2>' +
 TABLE(['Elemento', 'Qué se deja documentado'], [
   ['Repositorio de código', 'Un repositorio de la aplicación, separado del de entregables, con cuatro carpetas: *frontend* (tablero), *backend* (inventario, tickets e impacto), *infra* (configuración de los dos ambientes) y *docs* (arquitectura y guía 7.1). Rama principal = ambiente piloto; rama de desarrollo = ambiente de pruebas.'],
   ['Despliegue', 'Cada incremento pasa de pruebas a piloto solo si cumple la Definition of Done y Skarlett dejó la evidencia de prueba.'],
   ['Datos', 'Base de datos gestionada en la misma nube, con el modelo único comunidad-hogar-kit-ticket. Los datos de hogares siguen los roles 6.1 y el tratamiento 6.2.'],
   ['Mantención y continuidad', 'Desde el 9 dic la dirección tiene los accesos de administración y el soporte local opera el tablero. Lo que queda para una segunda fase está en el registro: C-05 (canal de asistencia) y C-02 (segundo punto de acopio).'],
 ], 'Tabla 12. Documentación técnica para la continuidad (supuesto S-14).', (22, 78)) +
 '<h2>3.4 Manual de usuario (base para la guía 7.1)</h2>' +
 TABLE(['Usuario', 'Tarea', 'Pasos'], [
   ['Técnico local', 'Registrar el estado de un kit', 'Buscar el kit por hogar → elegir estado (activo, en falla, de baja) → guardar. Sin señal: registrar igual; se sincroniza al volver la red.'],
   ['Técnico local', 'Cerrar un ticket', 'Abrir el ticket asignado → anotar la atención → marcar cerrado → el kit vuelve a activo.'],
   ['Soporte local', 'Priorizar la atención', 'Abrir el tablero → ver la cola ordenada por kit en falla y urgencia → asignar el ticket al técnico.'],
   ['Dirección', 'Leer el estado del piloto', 'Vista general: kits por estado y tickets abiertos; vista por kit para el detalle.'],
   ['Dirección', 'Enviar el informe de impacto', 'Exportar el informe mensual → revisar que calce con el tablero → enviar a inversores y donantes.'],
 ], 'Tabla 13. Tareas principales por tipo de usuario.', (17, 24, 59)) +
 '<h3>Qué hacer si…</h3>' +
 UL(['**No hay señal.** Registra igual. El dato queda guardado en el teléfono y se envía solo cuando vuelve la red.',
     '**Marcaste el estado equivocado.** Vuelve a abrir el kit, corrige el estado y deja una nota. La baja de un kit la confirma el soporte local.',
     '**Un kit vuelve a fallar.** Reabre el ticket anterior en vez de crear uno nuevo, para que el historial del kit quede completo.',
     '**No puedes entrar.** Pide a la dirección que restablezca tu acceso; nadie comparte su usuario.',
     '**El informe no calza con el tablero.** No lo envíes. Avisa al soporte local para revisar los tickets del periodo.']) +
 CALLOUT('Esta tabla es la base de la guía breve (7.1) que se entregó al soporte local el 9 de diciembre, con capturas de cada paso.', 'note'),
 ['3.1 Arquitectura lógica', '3.2 Pruebas y calidad', '3.3 Código, despliegue y mantención', '3.4 Manual de usuario'])

# ---------------------------------------------------------------- 4 resultados
chap('resultados', '4', 'Resultados y métricas de cierre (lámina 2)',
 'La lámina 2 traduce las cifras de los cuatro integrantes a una infografía para dirección, soporte local y donantes. Cada cifra lleva su lectura y sale del Tablero-KPI, que es la fuente única.',
 FIG('2-Lamina-Cifras-de-cierre.png', 'Figura 2. Lámina 2. Cifras de cierre (Skarlett Tropan). Desde el 9 de noviembre, escenario de cierre supuesto (Anexo B).') +
 '<h2>4.1 Avance y costo por corte: valor ganado</h2>' +
 P('El Tablero-KPI de la Evaluación 2 define el valor planificado de cada corte como la base por el avance planificado en porcentaje entero. Con la misma regla sobre el avance real se obtiene el valor ganado, y el costo real sale del Excel financiero. Así, el SPI (EV / PV) mide si el trabajo va al ritmo del plan y el CPI (EV / AC), si el gasto se corresponde con el trabajo hecho (PMI, 2017).') +
 CURVA_S + TABLE(EVM_HEAD, EVM, 'Tabla 9. Valor ganado por corte (US$). El 19 oct es el corte real de la Evaluación 2; el resto, el escenario de cierre.', (10, 10, 10, 10, 10, 10, 9, 9, 11, 11), 'num') +
 UL(['**9 de noviembre.** Atraso de 2 días-actividad en el camino C (indicadores 5.1 y 5.2, holgura de 25 días). La causa fue la carga de Giannina, que llegó a 133,3 % en la fase del tablero, sumada a la priorización visual C-06, que entró en el mismo sprint. Se aplicó la regla C-04: parte de los indicadores pasó a Skarlett. El hito del tablero se aceptó en fecha con 4 / 5.',
     '**4 de diciembre.** La prueba en terreno (4.4) tomó 9 días contra 8 planificados, dentro del rango PERT, y el día extra se cubrió con el 20 % de capacidad libre del S4, así que el hito no se movió. Quedaron 2 días-actividad no críticos: el formato final de la exportación (5.3) y la guía (7.1), que se completaron en la semana de cierre sin sumar trabajo nuevo.',
     '**CPI de 1,01 no es ahorro.** En los dos cortes intermedios se gastó un poco menos de lo ganado porque parte del trabajo estaba corrida, no porque saliera más barato. Al completarlo, el costo volvió a la base: el EAC del 9 de noviembre (US$ 18.675) subestimaba el cierre, que fue de US$ 18.810.']) +
 '<h2>4.2 Cierre financiero (Ari Araya)</h2>' +
 TABLE(['Concepto', 'Al 19 oct', 'Plan al cierre', 'Real al cierre'], [
   ['Gasto ejecutado', 'US$ 10.346', 'US$ 18.810', 'US$ 18.810'],
   ['Techo vigente', 'US$ 20.700', 'US$ 20.700', 'US$ 20.700 (sin el aumento a 21.040)'],
   ['Desviación frente al plan', '0 %', '≤ 10 %', '0 % (−2,0 % al 9 nov; −2,7 % al 4 dic)'],
   ['Contingencia usada', 'US$ 0 de US$ 1.890', 'Sin uso salvo acta', 'US$ 0; se libera al cierre'],
   ['Consumo de API y nube del canal', 'US$ 0 (tope US$ 120)', 'Depende de C-05', 'US$ 0 (C-05 diferido)'],
 ], 'Tabla 10. Cierre financiero.', (28, 20, 20, 32)) +
 QUOTE('El techo aprobado es US$ 20.700, con una base de US$ 18.810 y una contingencia de US$ 1.890. Cerramos con US$ 18.810, sin tocar la contingencia. En los cortes intermedios el gasto estuvo hasta 2,7 % bajo el plan, pero era trabajo corrido, no ahorro. La regla de detener el gasto no comprometido sobre 10 % nunca se activó. Por el canal de asistencia no declaramos un ahorro fijo: en la segunda fase primero se mide una línea base de consultas y después se compara con el gasto real de nube.', 'Lectura para dirección · Ari Araya · [BORRADOR · Ari revisa]') +
 '<h2>4.3 Sprints, integridad de kits y C-05 (Nicolás Barra)</h2>' +
 TABLE(['Sprint', 'Incremento', 'Cumplimiento (meta ≥ 80 %)', 'Reapertura (meta < 20 %)'], SPRINTS,
       'Tabla 11. Cifras de desarrollo por sprint (Trello). Integridad de estados de kit: 100 % en cada corte.', (22, 44, 17, 17)) +
 P('El S2 fue el sprint más justo (81 % y 17 % de reapertura) porque concentró el tablero usable y la priorización visual. C-05 no se construyó: la ficha técnica del canal, el corpus de preguntas frecuentes y la estimación de 13 a 22 días-persona pasan a la segunda fase.') +
 '<h2>4.4 Calidad y sincronización del tablero (Skarlett Tropan)</h2>' +
 TABLE(['Corte', 'Defectos / 1.000 líneas', 'Bloqueantes', 'Puntaje de hito', 'Integridad de kits'], CALIDAD,
       'Tabla 12. Calidad y aceptación por corte. Metas: ≤ 5 defectos, 0 bloqueantes, puntaje ≥ 4, integridad 100 %.', (26, 26, 14, 16, 18)) +
 P('**Procedimiento de sincronización al cierre de cada corte.** Nicolás exporta de Trello las historias comprometidas, cerradas, reabiertas y bloqueadas; Giannina confirma avance y estado del hito en Project Libre; Ari confirma el gasto en el Excel y la consola. Skarlett cruza las tres fuentes en el Tablero-KPI: si no calzan, se anota la causa y la cifra no se publica hasta resolverla. Con todo cuadrado, se fija el semáforo y la cifra pasa a la lámina 2.') +
 '<h2>4.5 Control integrado de cambios y contraste de alcance</h2>' +
 TABLE(['ID', 'Solicitud', 'Decisión y resultado', 'Estado final'], CAMBIOS, 'Tabla 13. Registro de cambios C-01 a C-06 al cierre.', (7, 25, 50, 18)) +
 QUOTE('En la Evaluación 1 comprometimos inventario, tablero, tickets y primer informe de impacto, con soporte principalmente humano. Eso es lo que entregamos. El registro dejó dentro la prioridad y nota en el ticket, la regla de capacidad y la priorización visual, y dejó fuera la fotografía, el segundo punto de acopio y el servicio externo. El canal de asistencia quedó para una segunda fase. La aplicación ciudadana, el monitoreo de flota con IA y el lago de datos completo siguen fuera.', 'Contraste de alcance · Nicolás Barra · [BORRADOR · Nicolás revisa]') +
 '<h2>4.6 Balance y áreas de éxito</h2>' +
 UL(['**Cuatro hitos en fecha.** Ningún corte se reabrió; los atrasos quedaron en tareas con holgura y se recuperaron dentro de la ventana.',
     '**Gasto que nunca se adelantó al trabajo.** CPI de 1,00 o más en todos los cortes, cierre en la base y contingencia intacta.',
     '**Cambios antes de construir.** Seis solicitudes pasaron por el registro; ninguna se construyó por fuera.',
     '**Calidad bajo el umbral.** Entre 1 y 4 defectos por 1.000 líneas y ningún bloqueante abierto en los cuatro cortes.']) +
 CALLOUT('Los márgenes más estrechos fueron la aceptación del primer hito, con 4 / 5, y la carga del técnico local, que el plan dejó en 144,7 % en la fase de tickets e informe. Una segunda fase debe partir por ahí.', 'note', 'Dónde estuvo el riesgo.'),
 ['4.1 Valor ganado por corte', '4.2 Cierre financiero', '4.3 Sprints, integridad y C-05', '4.4 Calidad y sincronización', '4.5 Cambios y contraste de alcance', '4.6 Balance y áreas de éxito'])

# ---------------------------------------------------------------- 5 retrospectiva
chap('retro', '5', 'Retrospectiva y lecciones aprendidas (lámina 3)',
 'La retrospectiva revisa los resultados, aplica una técnica estructurada, identifica lecciones y áreas de mejora y termina en un plan de acción (Unidad 3, 3.2.2). La facilita Skarlett Tropan y participan los cuatro.',
 '<h2>5.1 Método: estrella de mar</h2>' + P('Se combinan dos técnicas de la actividad 3.2.2. Las **retrospectivas de sprint** de la capa Scrum (al cierre de S1 a S4) dejaron notas breves sobre carga, bloqueos y sincronización; la **retrospectiva de proyecto** con estrella de mar parte de esas notas y de las cifras del cierre para mirar el proceso completo.') +
 TABLE(['Bloque', 'Tiempo', 'Qué se hace'], [
   ['1. Encuadre', '5 min', 'Se habla del proceso, no de las personas. Se muestran las láminas 1 y 2.'],
   ['2. Resultados', '10 min', 'Objetivos, calidad, plazos, presupuesto y satisfacción de la contraparte con las cifras del tablero.'],
   ['3. Estrella de mar', '15 min', 'Cinco brazos: seguir haciendo, hacer más, hacer menos, dejar de hacer y empezar a hacer.'],
   ['4. Agrupar y votar', '10 min', 'Tres fortalezas, tres debilidades y tres procedimientos a mejorar.'],
   ['5. Plan de acción', '5 min', 'Cada procedimiento queda con una acción concreta y quien la impulsa.'],
 ], 'Tabla 14. Agenda de la retrospectiva (45 minutos, lunes 7 de diciembre, en sala).', (22, 12, 66)) +
 '<h2>5.2 Resultados de la retrospectiva <span class="draft">PROPUESTA · validar en la reunión</span></h2>' + P('Resultado simulado y plausible a partir de las cifras del cierre. El equipo lo valida, lo corrige o lo reemplaza en la reunión.') + '' +
 '<div class="two">' + '<div>' + '<h3>Fortalezas</h3>' + UL(['Evaluamos cada solicitud (C-01 a C-06) en alcance, tiempo, costo y calidad antes de construir.',
   'Reglas de control con umbral y acción escritos: 3 días de atraso, 10 % de desviación, puntaje 4 / 5, 5 defectos por 1.000 líneas.',
   'Gasto que nunca se adelantó al trabajo: cierre en la base y contingencia intacta.', 'Cuatro hitos en fecha: los atrasos quedaron en tareas con holgura y se recuperaron.']) + '<h3>Debilidades</h3>' + UL([
   'Medimos tarde la carga por rol: 133,3 %, 115,4 % y 144,7 % en tres fases.',
   'Una cifra con dos rótulos: la contingencia figuró como 12 % y es 10 %.',
   'El primer hito se aceptó justo en el mínimo, con 4 / 5.', 'Leímos el CPI de 1,01 como ahorro cuando era trabajo corrido; faltó mirarlo junto con el SPI.']) + '</div><div>' + '<h3>Procedimientos a mejorar</h3>' + UL([
   'Matriz de carga por rol junto con la línea base, revisada antes de aceptar cada cambio.',
   'Sincronización de Trello, Project Libre y Excel como paso fijo del cierre de sprint.',
   'Ficha de cambio desde la primera conversación, para que nada llegue al backlog por fuera.']) + '</div></div>' +
 '<h2>5.3 Plan de acción para un próximo proyecto</h2>' +
 TABLE(['Lección', 'Acción concreta', 'Indicador de que funcionó', 'Impulsa'], [
   ['Capacidad por rol', 'Matriz rol × fase en la línea base; revisión antes de cada cambio', 'Ningún rol sobre 100 % sin medida registrada', 'Giannina'],
   ['Una sola fuente por cifra', 'Excel como fuente única; revisión cruzada de documentos antes de cada entrega', 'Cero cifras contradictorias entre documentos', 'Skarlett'],
   ['Cambios desde el primer pedido', 'Ficha breve de cambio abierta en la primera conversación', 'Ningún ítem en el backlog sin ficha', 'Nicolás'],
   ['Gasto de nube controlado', 'Tope de API y lectura de consumo antes de habilitar servicios', 'Desviación bajo 10 % en todos los cortes', 'Ari'],
 ], 'Tabla 15. Plan de acción [PROPUESTA · validar en la reunión].', (20, 36, 30, 14)) +
 '<h2>5.4 Lección de cada integrante</h2>' +
 ''.join(QUOTE(t, f'{n} · {r}' + (f' · {b}' if b else ' · texto suyo')) for (n, r) in TEAM for t, b in [RECUADROS[n]]) +
 FIG('3-Lamina-Lecciones.png', 'Figura 3. Lámina 3. Marco y recuadro de Giannina sin cambios; columnas con la propuesta de retrospectiva y recuadros de los demás en borrador.'),
 ['5.1 Método: estrella de mar', '5.2 Resultados de la retrospectiva', '5.3 Plan de acción', '5.4 Lección de cada integrante'])

# ---------------------------------------------------------------- 6 cierre formal
chap('cierre', '6', 'Cierre formal del proyecto',
 'Cerrar es verificar entregables, comparar lo logrado con lo planificado, recopilar lecciones y formalizar la entrega (Unidad 3, 3.3.1; PMBOK 4.7). Esta lista muestra cómo se cerró el piloto el 9 de diciembre de 2026.',
 TABLE(['Actividad de cierre', 'Evidencia', 'Responsable', 'Estado'], [
   ['Aceptación de los cuatro hitos por la contraparte', 'Actas con puntaje ≥ 4 / 5', 'Giannina', 'Listo: 4, 4, 4 y 5 / 5'],
   ['Cierre financiero y liberación de la contingencia', 'Excel financiero al 9 dic', 'Ari', 'Listo: US$ 18.810; US$ 1.890 liberados'],
   ['Decisión final sobre C-05', 'Registro de cambios actualizado', 'Los cuatro y la dirección', 'Diferido a fase 2 (9 nov)'],
   ['Primer informe de impacto entregado', 'Informe exportado y enviado', 'Skarlett', 'Listo: 4 dic'],
   ['Capacitación y traspaso operativo', 'Guía, registro de taller, accesos traspasados', 'Skarlett y Ari', 'Listo: taller 19 nov, 2 y 3 dic; traspaso 9 dic'],
   ['Documentación técnica y manual', 'Sección 3 y guía 7.1', 'Nicolás, Ari y Skarlett', 'Listo: 9 dic'],
   ['Lecciones aprendidas registradas', 'Sección 5 y lámina 3', 'Los cuatro', 'Retro el 7 dic; propuesta para validar'],
   ['Archivo del proyecto', 'Repositorio del equipo y respaldos de Trello y Excel', 'Giannina, Nicolás y Ari', 'Listo: respaldos al 9 dic'],
 ], 'Tabla 16. Lista de verificación del cierre.', (34, 28, 18, 20)) +
 '<h2>6.1 Acta de cierre</h2>' +
 TABLE(['Campo', 'Contenido'], [
   ['Proyecto', 'Kiran, software de operación del piloto de kits solares'],
   ['Periodo', '14 de septiembre al 9 de diciembre de 2026'],
   ['Alcance entregado', 'Inventario, tablero, tickets, informe de impacto, accesos y capacitación; cambios según el registro'],
   ['Resultado frente a la línea base', '100 % de avance; gasto US$ 18.810 igual a la base; desviación 0 %; contingencia sin uso; cuatro hitos aceptados en fecha'],
   ['Cambios', 'C-01b y C-06 implementados; C-04 aplicado; C-02 fuera de ventana; C-03 rechazado; C-05 diferido a fase 2'],
   ['Traspaso', 'Desde el 9 de diciembre de 2026, la empresa social opera Kiran; los accesos de administración quedan en su dirección'],
   ['Firmas', 'Dirección de la empresa social · Directora del proyecto · Contraparte'],
 ], 'Tabla 17. Acta de cierre del piloto.', (28, 72)),
 ['6.1 Acta de cierre'])

# ---------------------------------------------------------------- 7 comunicación
chap('comunicacion', '7', 'Comunicación de resultados',
 'La reunión de cierre presenta los resultados y las lecciones como si fuera ante las partes interesadas, con organizadores visuales y apoyo analógico (Unidad 3, 3.4.2).',
 TABLE(['Audiencia', 'Mensaje principal', 'Dónde se ve'], [
   ['Dirección de la empresa social', 'Hitos en fecha, gasto en la base, C-05 en fase 2 y qué decidir para esa fase', 'Láminas 2 y 1'],
   ['Contraparte y soporte local', 'Cómo usar el tablero y los tickets desde el traspaso', 'Lámina 1'],
   ['Inversores y donantes', 'La cifra del informe calza con la operación real', 'Lámina 2'],
   ['Equipo y docente', 'Qué aprendimos y qué cambiaríamos', 'Lámina 3'],
 ], 'Tabla 18. Audiencias de la reunión de cierre.', (28, 50, 22)) +
 P('**Estructura de la reunión** (guion completo en `Guion-reunion-cierre-4-integrantes.pdf`): apertura y lámina 1 con Giannina, Nicolás, Ari y Skarlett en su tramo; lámina 2 con Skarlett, Ari y Nicolás; lámina 3 entre los cuatro; preguntas. Cada integrante prepara las cuatro preguntas del backlog y puede responder sobre el recorrido completo.',
   '**Apoyo analógico.** La actividad 3.4.2 pide además un apoyo visual analógico. Formato elegido: mixto. Las tres láminas se proyectan desde el HTML y la lámina 2 va además en papel kraft, con los cuatro hitos como línea de tiempo y una tarjeta por corte con avance, gasto, SPI y CPI. Skarlett pega cada tarjeta mientras explica el corte.') +
 TABLE(['Zona del papel kraft', 'Contenido', 'Material'], [
   ['Franja superior', 'Línea de tiempo del 14 sep al 9 dic con los cuatro hitos', 'Cinta ámbar y plumón navy'],
   ['Centro', 'Una tarjeta por corte: avance plan y real, gasto, SPI y CPI', 'Cuatro tarjetas que se pegan durante la explicación'],
   ['Lateral derecho', 'Estado de C-01 a C-06 con su decisión', 'Notas adhesivas por color: implementado, diferido, rechazado'],
   ['Pie', 'Dos o tres áreas de éxito y la lección principal', 'Escrito a mano, letra grande'],
 ], 'Tabla 23. Diseño del apoyo analógico (lámina 2 en papel kraft).', (22, 48, 30)) +
 '<h2>7.1 Las cuatro preguntas de la reunión</h2>' +
 UL([f'**{i}.** {q}' for i, q in enumerate(Q4, 1)]) +
 P('Las respuestas de los cuatro están en el Anexo A y las preguntas probables del docente, con respuesta modelo, en `Preguntas-probables-profesor.pdf`.'),
 ['7.1 Las cuatro preguntas de la reunión'])

# ---------------------------------------------------------------- 8 decisiones
chap('decisiones', '8', 'Decisiones de cierre del equipo',
 'Las cuatro decisiones que bloqueaban la lámina 2 quedaron tomadas. Como Kiran es un proyecto ficticio, se resolvieron con el escenario más coherente con la Evaluación 2 y con el material de Giannina, para que el equipo no se contradiga.',
 TABLE(['Decisión', 'Opción elegida', 'Por qué'], [
   ['EQ-01 · Fecha de corte', 'Cierre el 9 de diciembre de 2026', 'Es el hito de cierre y traspaso de la línea base y la fecha que usa el material de Giannina.'],
   ['EQ-02 · Cifras posteriores al 19 oct', 'Escenario de valor ganado con desvíos chicos y explicados', 'Usa la regla y los valores planificados del Tablero-KPI. Un cierre con SPI y CPI siempre en 1,00 no sería creíble; uno fuera de las reglas contradiría el control de la Evaluación 2.'],
   ['EQ-03 · C-05 y techo', 'Diferido a una segunda fase; techo US$ 20.700', 'La Evaluación 2 condiciona C-05 a capacidad, hitos intactos y financiamiento. Al 9 nov no había 13–22 días-persona libres. Coincide con el material de Giannina.'],
   ['EQ-04 · Formato', 'Mixto: HTML proyectado y lámina 2 en papel kraft', 'La actividad 3.4.2 pide apoyo visual análogo y el deck HTML ya mantiene el sistema visual de la Evaluación 2.'],
 ], 'Tabla 19. Decisiones de cierre y su justificación.', (22, 30, 48)))

# ---------------------------------------------------------------- anexos
anexA = ''.join(
  f'<h2>A.{k} {n} · {r} <span class="{("draft" if "BORRADOR" in BORR[n] else "conf")}">{md(BORR[n])[md(BORR[n]).find(">")+1:md(BORR[n]).rfind("<")]}</span></h2>' +
  ''.join(f'<h3>{i}. {q}</h3>' + P(a) for i, (q, a) in enumerate(zip(Q4, RESPUESTAS[n]), 1))
  for k, (n, r) in enumerate(TEAM, 1))
chap('anexoA', 'A', 'Anexo A. Respuestas a las cuatro preguntas',
 'Respuestas de cada integrante, en primera persona. Las de Nicolás, Ari y Skarlett son borradores para que cada uno las revise y las diga con sus palabras; la de Giannina resume su propio guion.',
 anexA, [f'A.{k} {n}' for k, (n, r) in enumerate(TEAM, 1)])
chap('anexoB', 'B', 'Anexo B. Supuestos del escenario de cierre',
 'Kiran es un proyecto ficticio. Lo que el equipo informó en la Evaluación 2 llega hasta el corte del 19 de octubre de 2026; desde ahí, el cierre se arma con supuestos coherentes con esa línea base. Esta tabla explica cada supuesto y su fuente.',
 TABLE(['Supuesto', 'Valor adoptado', 'Fuente y razonamiento (Evaluación 2)'], SUPUESTOS, 'Tabla 20. Supuestos del escenario de cierre.', (19, 37, 44), 'brk') +
 P('**Coherencia con el material de Giannina.** Su guion y sus láminas dan el cierre el 9 de diciembre con 100 %, US$ 18.810, contingencia sin uso, cuatro hitos en fecha con puntaje de al menos 4 y C-05 diferido. El escenario respeta todo eso. La tabla 3 de su guion muestra, para el 9 de noviembre y el 4 de diciembre, los valores planificados de la línea base (78,2 % y 97,7 %); los valores reales del escenario están en la tabla de valor ganado de la sección 4.1.') +
 '<h2>Lo que el equipo valida antes de presentar</h2>' +
 TABLE(['Marcador', 'Qué se valida', 'Quién', 'Dónde aparece'], VALIDAR, 'Tabla 21. Validaciones del equipo.', (20, 36, 18, 26)) +
 '<h2>Referencias</h2>' +
 '<div class="refs">' + P('Duoc UC. (2026). *Gestión de la integración del proyecto de software* [Presentación 3.1.1]. GPY1102 Gestión de Proyectos de Software.',
   'Duoc UC. (2026). *Documentación de cierre de proyectos* [Presentación 3.3.1]. GPY1102 Gestión de Proyectos de Software.',
   'Duoc UC. (2026). *Presentación de resultados efectiva* [Presentación 3.4.1]. GPY1102 Gestión de Proyectos de Software.',
   'International Organization for Standardization. (2019). *ISO/IEC 27701:2019. Security techniques — Extension to ISO/IEC 27001 and ISO/IEC 27002 for privacy information management*. ISO.',
   'Project Management Institute. (2017). *Guía de los fundamentos para la dirección de proyectos (Guía del PMBOK)* (6.ª ed.). Project Management Institute.',
   'SCRUMstudy. (2023). *Guía SBOK: Una guía para el cuerpo de conocimiento de Scrum* (4.ª ed.). VMEdu.') + '</div>')

# ---------------------------------------------------------------- ensamblado
def cover():
    return ('<section class="cover"><div class="band"></div><img class="k" src="assets/kiran-isotipo.svg" alt="">'
      '<div class="inner"><div class="inst">Duoc UC · Escuela de Informática y Telecomunicaciones · Sede Puente Alto</div>'
      '<img class="logo" src="assets/kiran-logo-reverso.svg" alt="Kiran">'
      '<div class="kicker">Evaluación Parcial 3 · Documentación y cierre</div>'
      '<h1 class="t">Informe de cierre del piloto Kiran</h1>'
      '<div class="sub">Integración, documentación técnica, resultados, retrospectiva y lecciones aprendidas del software de operación de un piloto de kits solares comunitarios.</div>'
      '<div class="team">' + ''.join(f'<div><b>{n}</b>{r}</div>' for n, r in TEAM) + '</div>'
      '<div class="meta">GPY1102 Gestión de Proyectos de Software · Sección 001-V · Jornada vespertina<br>Docente: Juan Bautista Sáez Fernández · Periodo del piloto: 14 sep – 9 dic 2026</div>'
      '<div><span class="state">PROYECTO FICTICIO · CIERRE AL 9-DIC-2026 · ESCENARIO EN ANEXO B</span></div></div></section>')

def toc(pages):
    items = []
    for cid, num, title, subs, lead, body in CH:
        items.append(f'<li><span class="n">{num}</span><span class="t">{title}</span><span class="pg">{pages.get(cid, "")}</span></li>')
        if subs:
            items.append('<li class="sub"><span class="t">' + ' · '.join(x.split(' ', 1)[1] if x[0].isdigit() or x[:2] == 'A.' else x for x in subs) + '</span></li>')
    return '<section class="tocpage"><h1><span class="num">Índice</span>Contenido</h1><ul class="toc">' + ''.join(items) + '</ul>' + \
      CALLOUT('Kiran es un proyecto ficticio: las cifras posteriores al 19 de octubre forman un escenario de cierre supuesto, explicado en el Anexo B. Las píldoras con borde punteado «BORRADOR» marcan textos en primera persona que su autor debe revisar, y «PROPUESTA», resultados de la retrospectiva que se validan en la reunión.', 'note', 'Cómo leer este documento.') + '</section>'

def render(pages):
    body = cover() + toc(pages)
    for cid, num, title, subs, lead, b in CH:
        n = f'<span class="num">{"Capítulo " + num if num and num.isdigit() else ("Anexo " + num if num else "Síntesis")}</span>'
        body += f'<section class="chap" id="{cid}"><h1 data-mark="§{cid}§">{n}{title}</h1><div class="lead">{md(lead)}</div>{b}</section>'
    cnt = {'Tabla': 0, 'Figura': 0}
    def _num(m):
        cnt[m.group(2)] += 1
        return f'{m.group(1)}{m.group(2)} {cnt[m.group(2)]}.'
    body = re.sub(r'(<figcaption>)(Tabla|Figura) \d+\.', _num, body)
    css = DOC_CSS + 'figure.chart svg{display:block;margin:0 auto}' + '.refs p{text-align:left;padding-left:8mm;text-indent:-8mm;font-size:8.6pt;margin-bottom:1.4mm;line-height:1.4}.tocpage{break-after:page}'
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Kiran · Eva 3 · Informe de cierre</title><style>{css}</style></head><body>{body}</body></html>'

out_html = FUENTE / 'eva03-kiran-final.html'; out_pdf = FINAL / 'Eva03-Kiran-Final.pdf'
out_html.write_text(render({}), encoding='utf-8'); chrome_pdf(out_html, out_pdf)
# segunda pasada: números de página del índice
txt = subprocess.run(['pdftotext', '-layout', str(out_pdf), '-'], capture_output=True, text=True).stdout.split('\f')
pages = {}; start = 0
while 'Resumen ejecutivo' not in txt[start] or 'Contenido' in txt[start]: start += 1
for cid, num, title, *_ in CH:
    key = title.split('(')[0].strip()
    for i in range(start, len(txt)):
        if key in ' '.join(txt[i].split()):
            pages[cid] = i + 1; start = i; break
out_html.write_text(render(pages), encoding='utf-8'); chrome_pdf(out_html, out_pdf)
print('ok', out_pdf, pages)
