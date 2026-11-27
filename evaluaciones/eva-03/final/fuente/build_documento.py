"""Documento final de la Eva 3 (Kiran) en HTML -> PDF con Chrome headless.
Fuente editable: este script y el HTML generado (eva03-kiran-final.html)."""
import re, sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import *

IMG = '../presentacion/export/'
def FIG(name, cap): return f'<figure class="img"><img src="{IMG}{name}" alt=""><figcaption>{md(cap)}</figcaption></figure>'

CH = []  # (id, num, title, [subtitles], body)
def chap(cid, num, title, lead, body, subs=()):
    CH.append((cid, num, title, list(subs), lead, body))

# ---------------------------------------------------------------- resumen
chap('resumen', '', 'Resumen ejecutivo',
 'Kiran es el software de operación de un piloto de kits solares de una empresa social en una comunidad de India. No instala paneles: hace visible el estado de cada kit, convierte cada falla en un ticket asignable y sostiene un informe de impacto creíble para inversores y donantes.',
 P('Este documento cierra el proyecto según la Unidad 3 de GPY1102: gestión de la integración (IL 3.1), retrospectiva y lecciones aprendidas (IL 3.2), documentación de cierre (IL 3.3) y comunicación de resultados a las partes interesadas (IL 3.4). Se apoya en el área de Gestión de la Integración del PMBOK 6.ª, en particular los procesos 4.4 *Gestionar el conocimiento del proyecto*, 4.6 *Realizar el control integrado de cambios* y 4.7 *Cerrar el proyecto o fase* (PMI, 2017).') +
 '<div class="kpis">'
 '<div class="kpi"><div class="h">Avance al 19 oct</div><div class="v">54,9 %</div><div class="r">73 de 133 días-actividad, igual al plan.</div></div>'
 '<div class="kpi"><div class="h">Gasto al 19 oct</div><div class="v">US$ 10.346</div><div class="r">55 % de la base de US$ 18.810. Desviación 0 %.</div></div>'
 '<div class="kpi"><div class="h">Hito de inventario</div><div class="v">4 / 5</div><div class="r">Aceptado en el mínimo exigido.</div></div>'
 '<div class="kpi"><div class="h">Calidad</div><div class="v">3 / 1.000</div><div class="r">Defectos por 1.000 líneas. 0 bloqueantes.</div></div></div>' +
 P('**Estado de cierre.** Las cuatro cifras anteriores son las únicas reales que el equipo informó (corte del 19 de octubre de 2026, Evaluación 2). Las de los cortes siguientes dependen de cuatro decisiones del equipo: la fecha de corte que se presenta como cierre [PENDIENTE EQ-01], la regla para completar las cifras posteriores [PENDIENTE EQ-02], el estado del canal de asistencia C-05 y del techo [PENDIENTE EQ-03] y el formato de las láminas [PENDIENTE EQ-04]. Este documento no las inventa: deja cada espacio marcado y, al final, una lista para completarlas.',
   '**Lo que ya se sostiene con datos.** Seis solicitudes de cambio (C-01 a C-06) pasaron por el registro antes de construirse; el gasto acompañó al avance sin tocar la contingencia de US$ 1.890; y la calidad quedó bajo el umbral de 5 defectos por 1.000 líneas.',
   '**Lección principal del equipo.** La capacidad por rol se midió tarde: Giannina llegó a 133,3 % en la fase del tablero, Nicolás a 115,4 % en la de inventario y el técnico local a 144,7 % en la de tickets e informe. En el próximo proyecto, la matriz de carga por rol se arma junto con la línea base y se revisa antes de aceptar cada cambio.') +
 CALLOUT('Antes de presentar, el equipo debe resolver EQ-01 a EQ-03 y reemplazar los marcadores por cifras del Tablero-KPI. Al 27 de noviembre de 2026, el corte del 9 de noviembre ya ocurrió y debería tener valores reales.', 'warn', 'Para el equipo.'))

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
 TABLE(['Hito', 'Fecha', 'Avance plan', 'Gasto plan', 'Estado'], HITOS,
       'Tabla 2. Hitos del piloto con valores planificados del Tablero-KPI. Solo el primero tiene valor real.', (36, 15, 13, 14, 22)) +
 '<h2>1.4 Recursos y presupuesto</h2>' +
 P('Cuatro roles de desarrollo y un técnico local a 0,4 de jornada, que es el recurso más frágil: si no carga datos, la ruta crítica se rompe aunque el código esté listo. La base del plan es US$ 18.810 y la contingencia US$ 1.890, el 10 % de la base (la Evaluación 1 la rotuló como 12 %; se corrigió sin cambiar montos). El techo solicitado para C-05, US$ 21.040, sigue sin aprobar al corte de la Evaluación 2.'),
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
   ['Interoperabilidad', 'Exportación del informe para inversores y donantes; carga por lotes cuando no hay señal; escalamiento del canal de asistencia a ticket o persona si C-05 se aprueba.'],
   ['Escalabilidad', 'Nube que crece sin comprar servidores, con tope de API y lectura quincenal del consumo. El lago de datos completo queda fuera de la ventana.'],
 ], 'Tabla 4. Requisitos de integración.', (22, 78)) +
 TABLE(['Riesgo o conflicto de integración', 'Efecto', 'Mitigación'], [
   ['Conectividad irregular en terreno', 'El inventario miente y se rompe la ruta crítica', 'Carga por lotes; validación con soporte local (2.4)'],
   ['Sobrecarga del técnico local (144,7 % en tickets e informe)', 'Atraso en la prueba en terreno (4.4)', 'Talleres repartidos en fechas con holgura; regla C-04'],
   ['Herramientas desincronizadas (Trello, Project Libre, Excel)', 'Cifras distintas para el mismo corte', 'Sincronización como paso fijo del cierre de sprint (sección 4.4)'],
   ['Cambio construido fuera de registro', 'El plan deja de representar el compromiso', 'Control integrado de cambios antes de construir'],
   ['Datos de hogares', 'Riesgo legal y de confianza', 'Datos mínimos, roles 6.1, tratamiento 6.2, alineación con ISO/IEC 27701'],
 ], 'Tabla 5. Conflictos de integración identificados y su mitigación.', (34, 30, 36)) +
 '<h2>2.4 Fichas de insumo de la lámina 1</h2>' +
 '<h3>Inventario, tickets y datos de hogares (Nicolás Barra) <span class="draft">BORRADOR · Nicolás revisa</span></h3>' +
 P('Cada kit tiene hogar, responsable y estado: activo, en falla o de baja. El ticket nace de un kit en falla, se asigna al soporte local y se cierra con registro; con C-01b lleva prioridad y nota de texto, sin fotografía. Los estados validados y los tickets cerrados alimentan el informe de impacto. Queda fuera una aplicación para cada familia, el segundo punto de acopio (C-02) y el lago de datos completo.') +
 '<h3>Infraestructura, accesos y despliegue (Ari Araya) <span class="draft">BORRADOR · Ari revisa</span></h3>' +
 P('Ambiente de pruebas y ambiente en la nube donde opera el piloto [POR CONFIRMAR · Ari, proveedor y nombres]. Cada incremento se despliega solo si cumple la Definition of Done. Roles de acceso por perfil. Registro quincenal del gasto y tope de API de US$ 120 al mes; si la desviación pasa del 10 %, se detiene el gasto no comprometido. Fuera de la ventana: GPU dedicado, lago de datos empresarial y modelo propio.') +
 '<h3>Impacto, capacitación y traspaso (Skarlett Tropan)</h3>' +
 P('El informe de impacto se arma con los datos validados de Kiran y lo elabora el equipo, porque el servicio externo (C-03) se rechazó; el primero está comprometido para el 4 de diciembre [PENDIENTE EQ-01]. La capacitación tiene tres piezas: guía breve para el soporte local (7.1), taller en la comunidad (7.2; primera sesión fijada el 19 de noviembre y las otras dos propuestas para el 2 y 3 de diciembre por la carga del técnico) [POR CONFIRMAR · Skarlett, sesiones realizadas] y traspaso operativo (7.3). **Frontera:** cuando el técnico atiende tickets todos los días con Kiran, eso es operación de la empresa social y deja de ser proyecto.') +
 TABLE(['Quién recibe', 'Qué recibe', 'Para qué'], [
   ['Dirección de la empresa social', 'Indicadores de inventario y tickets en cada hito', 'Decidir dónde intervenir; aprobar o no cambios como C-05'],
   ['Inversores y donantes (vía dirección)', 'Informe de impacto exportable', 'Confiar en que la cifra se sostiene en la operación'],
   ['Soporte local', 'Tablero con cola priorizada (C-06) y tickets', 'Atender primero lo que está caído'],
   ['Técnico local', 'Kit, estado y ticket asignado', 'Registrar estado y cierre en terreno'],
 ], 'Tabla 6. Destinatarios de la información de impacto.', (30, 36, 34)),
 ['2.1 Procesos de integración del PMBOK', '2.2 Mapa de integración', '2.3 Dependencias, requisitos y conflictos', '2.4 Fichas de insumo de la lámina 1'])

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
 ], 'Tabla 7. Módulos de Kiran. Tecnologías concretas del backend y la nube: [POR CONFIRMAR · Nicolás y Ari].', (18, 38, 32, 12)) +
 P('**Estados del kit.** Activo, en falla o de baja. Un kit en falla abre un ticket; al cerrarse, el kit vuelve a activo. La baja lo saca del inventario activo. Los estados son parte de la línea base y no se rediseñan en un sprint; cambiarlos exige control de cambios.') +
 '<h2>3.2 Pruebas y calidad</h2>' +
 UL(['**Definition of Done:** se muestra en el ambiente, cumple el criterio del paquete, Skarlett dejó evidencia de prueba y, si toca datos del hogar, respeta los roles.',
     '**Densidad de defectos:** defectos del periodo sobre líneas cambiadas por 1.000; meta de 5 o menos y cero bloqueantes abiertos al corte. Al 19 de octubre: 3, todos menores y corregidos.',
     '**Prueba en terreno (4.4):** estimada con PERT (5 / 7 / 13 días, media 7,67, se planifican 8), porque depende de la señal y del técnico.',
     '**Aceptación de hito:** puntaje de contraparte de al menos 4 / 5; si no se alcanza, se reabre el corte.']) +
 '<h2>3.3 Manual breve de uso (base para la guía 7.1)</h2>' +
 TABLE(['Usuario', 'Tarea', 'Pasos'], [
   ['Técnico local', 'Registrar el estado de un kit', 'Buscar el kit por hogar → elegir estado (activo, en falla, de baja) → guardar. Sin señal: registrar igual; se sincroniza al volver la red.'],
   ['Técnico local', 'Cerrar un ticket', 'Abrir el ticket asignado → anotar la atención → marcar cerrado → el kit vuelve a activo.'],
   ['Soporte local', 'Priorizar la atención', 'Abrir el tablero → ver la cola ordenada por kit en falla y urgencia → asignar el ticket al técnico.'],
   ['Dirección', 'Leer el estado del piloto', 'Vista general: kits por estado y tickets abiertos; vista por kit para el detalle.'],
   ['Dirección', 'Enviar el informe de impacto', 'Exportar el informe mensual → revisar que calce con el tablero → enviar a inversores y donantes.'],
 ], 'Tabla 8. Tareas principales por tipo de usuario.', (17, 24, 59)) +
 CALLOUT('La guía entregada a la empresa social y las capturas de pantalla del manual las confirma Skarlett [POR CONFIRMAR · Skarlett].', 'note'),
 ['3.1 Arquitectura lógica', '3.2 Pruebas y calidad', '3.3 Manual breve de uso'])

# ---------------------------------------------------------------- 4 resultados
chap('resultados', '4', 'Resultados y métricas de cierre (lámina 2)',
 'La lámina 2 traduce las cifras de los cuatro integrantes a una infografía para dirección, soporte local y donantes. Cada cifra lleva su lectura y sale del Tablero-KPI, que es la fuente única.',
 FIG('2-Lamina-Cifras-de-cierre.png', 'Figura 2. Lámina 2. Cifras de cierre (Skarlett Tropan). Los marcadores ámbar se reemplazan por cifras reales al corte acordado.') +
 '<h2>4.1 Línea base informada al 19 de octubre de 2026</h2>' +
 TABLE(['Indicador', 'Valor', 'Meta', 'Semáforo'], BASE_19OCT, 'Tabla 9. Cifras reales informadas en la Evaluación 2.', (28, 34, 24, 14)) +
 '<h2>4.2 Cierre financiero (Ari Araya)</h2>' +
 TABLE(['Concepto', 'Al 19 oct', 'Plan al cierre', 'Real al cierre'], [
   ['Gasto ejecutado', 'US$ 10.346', 'US$ 18.810', '[PENDIENTE EQ-02]'],
   ['Techo vigente', 'US$ 20.700', 'US$ 20.700', '[PENDIENTE EQ-03]'],
   ['Desviación frente al techo', '0 %', '≤ 10 %', '[PENDIENTE EQ-02]'],
   ['Contingencia usada', 'US$ 0 de US$ 1.890', 'Sin uso salvo acta', '[PENDIENTE EQ-02]'],
   ['Consumo de API y nube', 'US$ 0 (tope US$ 120)', 'Depende de C-05', '[PENDIENTE EQ-03]'],
 ], 'Tabla 10. Cierre financiero. Gasto planificado intermedio: US$ 14.672 al 9 nov y US$ 18.434 al 4 dic.', (30, 22, 22, 26)) +
 QUOTE('El techo aprobado es US$ 20.700, con una base de US$ 18.810 y una contingencia de US$ 1.890. Al 19 de octubre el gasto iba en US$ 10.346, con 0 % de desviación. La regla es detener el gasto no comprometido si la desviación pasa del 10 %. No declaramos un ahorro fijo en dólares por el canal de asistencia: primero se mide una línea base de consultas y después se compara con el gasto real de nube. Distinguimos la puesta en marcha, que cierra con el proyecto, del gasto recurrente, que pasa a la operación.', 'Lectura para dirección · Ari Araya · [BORRADOR · Ari revisa]') +
 '<h2>4.3 Sprints, integridad de kits y C-05 (Nicolás Barra)</h2>' +
 TABLE(['Indicador', 'Meta', 'Al cierre', 'Fuente'], [
   ['Cumplimiento de sprint', '≥ 80 % de historias comprometidas', '[PENDIENTE EQ-02]', 'Trello'],
   ['Integridad de estados de kit', 'Hogar, responsable y estado coherentes', '[PENDIENTE EQ-02]', 'Inventario'],
   ['Tasa de reapertura', '< 20 %', '[PENDIENTE EQ-02]', 'Trello'],
   ['Estado técnico de C-05', 'Según decisión del equipo', '[PENDIENTE EQ-03]', 'Registro de cambios'],
 ], 'Tabla 11. Cifras de desarrollo.', (30, 32, 20, 18)) +
 '<h2>4.4 Calidad y sincronización del tablero (Skarlett Tropan)</h2>' +
 TABLE(['Corte', 'Defectos / 1.000 líneas', 'Bloqueantes', 'Puntaje de hito'], [
   ['19 oct · inventario', '3 (menores, corregidos)', '0', '4 / 5'],
   ['9 nov · tablero', '[PENDIENTE EQ-02]', '[PENDIENTE EQ-02]', '[PENDIENTE EQ-02]'],
   ['4 dic · tickets e informe', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]'],
   ['9 dic · cierre', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]'],
 ], 'Tabla 12. Calidad y aceptación por corte. Metas: ≤ 5 defectos, 0 bloqueantes, puntaje ≥ 4.', (28, 26, 20, 26)) +
 P('**Procedimiento de sincronización al cierre de cada corte.** Nicolás exporta de Trello las historias comprometidas, cerradas, reabiertas y bloqueadas; Giannina confirma avance y estado del hito en Project Libre; Ari confirma el gasto en el Excel y la consola. Skarlett cruza las tres fuentes en el Tablero-KPI: si no calzan, se anota la causa y la cifra no se publica hasta resolverla. Con todo cuadrado, se fija el semáforo y la cifra pasa a la lámina 2.') +
 '<h2>4.5 Control integrado de cambios y contraste de alcance</h2>' +
 TABLE(['ID', 'Solicitud', 'Decisión registrada', 'Estado'], CAMBIOS, 'Tabla 13. Registro de cambios C-01 a C-06 (Evaluación 2).', (7, 27, 48, 18)) +
 QUOTE('En la Evaluación 1 comprometimos inventario, tablero, tickets y primer informe de impacto, con soporte principalmente humano. El registro dejó dentro, con condiciones, la prioridad y nota en el ticket, la regla de capacidad y la priorización visual. Dejó fuera la fotografía, el segundo punto de acopio y el servicio externo. El canal de asistencia quedó [PENDIENTE EQ-03]. La aplicación ciudadana, el monitoreo de flota con IA y el lago de datos completo siguen fuera de la ventana.', 'Contraste de alcance · Nicolás Barra · [BORRADOR · Nicolás revisa]') +
 '<h2>4.6 Balance y áreas de éxito</h2>' +
 UL(['**Cambios antes de construir.** Seis solicitudes pasaron por el registro; ninguna se construyó por fuera.',
     '**Gasto al ritmo del avance.** 55 % del gasto con 54,9 % del trabajo, sin tocar la contingencia.',
     '**Calidad bajo el umbral.** 3 defectos por 1.000 líneas y ningún bloqueante abierto.']) +
 CALLOUT('El balance de cierre (cumplimiento de los cuatro hitos, gasto final frente a la base y al techo, estado de C-05) se escribe cuando el equipo resuelva [PENDIENTE EQ-01 · EQ-02 · EQ-03]. Si las cifras reales difieren del plan, se informa la desviación con su causa: un desvío explicado vale más que una cifra perfecta sin respaldo.', 'warn', 'Balance de cierre.'),
 ['4.1 Línea base al 19 de octubre', '4.2 Cierre financiero', '4.3 Sprints, integridad y C-05', '4.4 Calidad y sincronización', '4.5 Cambios y contraste de alcance', '4.6 Balance y áreas de éxito'])

# ---------------------------------------------------------------- 5 retrospectiva
chap('retro', '5', 'Retrospectiva y lecciones aprendidas (lámina 3)',
 'La retrospectiva revisa los resultados, aplica una técnica estructurada, identifica lecciones y áreas de mejora y termina en un plan de acción (Unidad 3, 3.2.2). La facilita Skarlett Tropan y participan los cuatro.',
 '<h2>5.1 Método: estrella de mar</h2>' +
 TABLE(['Bloque', 'Tiempo', 'Qué se hace'], [
   ['1. Encuadre', '5 min', 'Se habla del proceso, no de las personas. Se muestran las láminas 1 y 2.'],
   ['2. Resultados', '10 min', 'Objetivos, calidad, plazos, presupuesto y satisfacción de la contraparte con las cifras del tablero.'],
   ['3. Estrella de mar', '15 min', 'Cinco brazos: seguir haciendo, hacer más, hacer menos, dejar de hacer y empezar a hacer.'],
   ['4. Agrupar y votar', '10 min', 'Tres fortalezas, tres debilidades y tres procedimientos a mejorar.'],
   ['5. Plan de acción', '5 min', 'Cada procedimiento queda con una acción concreta y quien la impulsa.'],
 ], 'Tabla 14. Agenda de la retrospectiva (45 minutos). Fecha y modalidad: [POR CONFIRMAR · equipo].', (22, 12, 66)) +
 '<h2>5.2 Resultados de la retrospectiva <span class="draft">BORRADOR · validan los cuatro</span></h2>' +
 '<div class="two">' + '<div>' + '<h3>Fortalezas</h3>' + UL(['Evaluamos cada solicitud (C-01 a C-06) en alcance, tiempo, costo y calidad antes de construir.',
   'Reglas de control con umbral y acción escritos: 3 días de atraso, 10 % de desviación, puntaje 4 / 5, 5 defectos por 1.000 líneas.',
   'Al 19 de octubre, gasto conforme al avance y contingencia intacta.']) + '<h3>Debilidades</h3>' + UL([
   'Medimos tarde la carga por rol: 133,3 %, 115,4 % y 144,7 % en tres fases.',
   'Una cifra con dos rótulos: la contingencia figuró como 12 % y es 10 %.',
   'El primer hito se aceptó justo en el mínimo, con 4 / 5.']) + '</div><div>' + '<h3>Procedimientos a mejorar</h3>' + UL([
   'Matriz de carga por rol junto con la línea base, revisada antes de aceptar cada cambio.',
   'Sincronización de Trello, Project Libre y Excel como paso fijo del cierre de sprint.',
   'Ficha de cambio desde la primera conversación, para que nada llegue al backlog por fuera.']) + '</div></div>' +
 '<h2>5.3 Plan de acción para un próximo proyecto</h2>' +
 TABLE(['Lección', 'Acción concreta', 'Indicador de que funcionó', 'Impulsa'], [
   ['Capacidad por rol', 'Matriz rol × fase en la línea base; revisión antes de cada cambio', 'Ningún rol sobre 100 % sin medida registrada', 'Giannina'],
   ['Una sola fuente por cifra', 'Excel como fuente única; revisión cruzada de documentos antes de cada entrega', 'Cero cifras contradictorias entre documentos', 'Skarlett'],
   ['Cambios desde el primer pedido', 'Ficha breve de cambio abierta en la primera conversación', 'Ningún ítem en el backlog sin ficha', 'Nicolás'],
   ['Gasto de nube controlado', 'Tope de API y lectura de consumo antes de habilitar servicios', 'Desviación bajo 10 % en todos los cortes', 'Ari'],
 ], 'Tabla 15. Plan de acción [BORRADOR · validan los cuatro].', (20, 36, 30, 14)) +
 '<h2>5.4 Lección de cada integrante</h2>' +
 ''.join(QUOTE(t, f'{n} · {r}' + (f' · {b}' if b else ' · texto suyo')) for (n, r) in TEAM for t, b in [RECUADROS[n]]) +
 FIG('3-Lamina-Lecciones.png', 'Figura 3. Lámina 3. Marco y recuadro de Giannina sin cambios; columnas y recuadros restantes en borrador.'),
 ['5.1 Método: estrella de mar', '5.2 Resultados de la retrospectiva', '5.3 Plan de acción', '5.4 Lección de cada integrante'])

# ---------------------------------------------------------------- 6 cierre formal
chap('cierre', '6', 'Cierre formal del proyecto',
 'Cerrar es verificar entregables, comparar lo logrado con lo planificado, recopilar lecciones y formalizar la entrega (Unidad 3, 3.3.1; PMBOK 4.7). Esta lista ordena lo que falta para declarar el piloto cerrado.',
 TABLE(['Actividad de cierre', 'Evidencia', 'Responsable', 'Estado'], [
   ['Aceptación de los cuatro hitos por la contraparte', 'Actas con puntaje ≥ 4 / 5', 'Giannina', '19 oct listo · resto [PENDIENTE EQ-01]'],
   ['Cierre financiero y liberación de la contingencia', 'Excel financiero al corte', 'Ari', '[PENDIENTE EQ-02]'],
   ['Decisión final sobre C-05', 'Registro de cambios actualizado', 'Los cuatro y la dirección', '[PENDIENTE EQ-03]'],
   ['Primer informe de impacto entregado', 'Informe exportado y enviado', 'Skarlett', '[PENDIENTE EQ-01]'],
   ['Capacitación y traspaso operativo', 'Guía, registro de taller, accesos traspasados', 'Skarlett y Ari', '[POR CONFIRMAR · Skarlett y Ari]'],
   ['Documentación técnica y manual', 'Sección 3 y guía 7.1', 'Nicolás, Ari y Skarlett', 'Borrador listo'],
   ['Lecciones aprendidas registradas', 'Sección 5 y lámina 3', 'Los cuatro', 'Borrador; falta la sesión'],
   ['Archivo del proyecto', 'Repositorio del equipo y respaldos de Trello y Excel', 'Giannina, Nicolás y Ari', '[PENDIENTE EQ-01]'],
 ], 'Tabla 16. Lista de verificación del cierre.', (34, 28, 18, 20)) +
 '<h2>6.1 Acta de cierre (formato)</h2>' +
 TABLE(['Campo', 'Contenido'], [
   ['Proyecto', 'Kiran, software de operación del piloto de kits solares'],
   ['Periodo', '14 de septiembre de 2026 al [PENDIENTE EQ-01]'],
   ['Alcance entregado', 'Inventario, tablero, tickets, informe de impacto, accesos y capacitación; cambios según el registro'],
   ['Resultado frente a la línea base', 'Avance, gasto, desviación y puntajes al corte [PENDIENTE EQ-02]'],
   ['Cambios', 'C-01 a C-06; C-05 [PENDIENTE EQ-03]'],
   ['Traspaso', 'La empresa social queda a cargo de Kiran; desde ahí es operación'],
   ['Firmas', 'Dirección de la empresa social · Directora del proyecto · Contraparte'],
 ], 'Tabla 17. Campos del acta de cierre.', (28, 72)),
 ['6.1 Acta de cierre'])

# ---------------------------------------------------------------- 7 comunicación
chap('comunicacion', '7', 'Comunicación de resultados',
 'La reunión de cierre presenta los resultados y las lecciones como si fuera ante las partes interesadas, con organizadores visuales y apoyo analógico (Unidad 3, 3.4.2).',
 TABLE(['Audiencia', 'Mensaje principal', 'Dónde se ve'], [
   ['Dirección de la empresa social', 'Hitos, techo, estado de C-05 y qué decisión queda', 'Láminas 2 y 1'],
   ['Contraparte y soporte local', 'Cómo usar el tablero y los tickets desde el traspaso', 'Lámina 1'],
   ['Inversores y donantes', 'La cifra del informe calza con la operación real', 'Lámina 2'],
   ['Equipo y docente', 'Qué aprendimos y qué cambiaríamos', 'Lámina 3'],
 ], 'Tabla 18. Audiencias de la reunión de cierre.', (28, 50, 22)) +
 P('**Estructura de la reunión** (guion completo en `Guion-reunion-cierre-4-integrantes.pdf`): apertura y lámina 1 con Giannina, Nicolás, Ari y Skarlett en su tramo; lámina 2 con Skarlett, Ari y Nicolás; lámina 3 entre los cuatro; preguntas. Cada integrante prepara las cuatro preguntas del backlog y puede responder sobre el recorrido completo.',
   '**Apoyo analógico.** La actividad 3.4.2 pide además un apoyo visual analógico. Propuesta: la lámina 2 en papel kraft con los cuatro hitos como línea de tiempo y tarjetas que se pegan con la cifra real de cada corte; así el reemplazo de los marcadores se ve en vivo. Formato final: [PENDIENTE EQ-04].') +
 '<h2>7.1 Las cuatro preguntas de la reunión</h2>' +
 UL([f'**{i}.** {q}' for i, q in enumerate(Q4, 1)]) +
 P('Las respuestas de los cuatro están en el Anexo A y las preguntas probables del docente, con respuesta modelo, en `Preguntas-probables-profesor.pdf`.'),
 ['7.1 Las cuatro preguntas de la reunión'])

# ---------------------------------------------------------------- 8 decisiones
chap('decisiones', '8', 'Decisiones pendientes del equipo',
 'Son cuatro y bloquean el cierre de la lámina 2. Aquí quedan las opciones para que el equipo elija y deje la razón por escrito.',
 TABLE(['Decisión', 'Opciones', 'Lo que hay hoy'], [
   ['EQ-01 · Fecha de corte', 'A) 9 nov, último hito ya ocurrido · B) 9 dic, cierre planificado, si la reunión es después · C) otra fecha sostenible', 'El material de Giannina usa B. Si la reunión es antes del 9 dic, debe decir qué hitos son compromiso vigente.'],
   ['EQ-02 · Cifras posteriores al 19 oct', 'Regla propuesta: Excel como fuente única; cada responsable carga su columna con su fuente; lo del 19 oct no se toca; todo desvío lleva causa', 'Valores planificados en el Tablero-KPI; reales sin registrar.'],
   ['EQ-03 · C-05 y techo', 'Aprobar (techo US$ 21.040 o contingencia con acta) · Rechazar · Diferir a segunda fase (techo US$ 20.700)', 'Giannina lo propone diferido. Sin autorización no se construye.'],
   ['EQ-04 · Formato', 'Digital (este deck HTML exportado a PDF) · analógico · mixto', 'Deck digital listo; apoyo analógico propuesto en la sección 7.'],
 ], 'Tabla 19. Decisiones del equipo con sus opciones.', (20, 46, 34)))

# ---------------------------------------------------------------- anexos
anexA = ''.join(
  f'<h2>A.{k} {n} · {r} <span class="{("draft" if "BORRADOR" in BORR[n] else "conf")}">{md(BORR[n])[md(BORR[n]).find(">")+1:md(BORR[n]).rfind("<")]}</span></h2>' +
  ''.join(f'<h3>{i}. {q}</h3>' + P(a) for i, (q, a) in enumerate(zip(Q4, RESPUESTAS[n]), 1))
  for k, (n, r) in enumerate(TEAM, 1))
chap('anexoA', 'A', 'Anexo A. Respuestas a las cuatro preguntas',
 'Respuestas de cada integrante, en primera persona. Las de Nicolás, Ari y Skarlett son borradores para que cada uno las revise y las diga con sus palabras; la de Giannina resume su propio guion.',
 anexA, [f'A.{k} {n}' for k, (n, r) in enumerate(TEAM, 1)])
chap('anexoB', 'B', 'Anexo B. Lista de pendientes para completar',
 'Cada marcador del documento, de las láminas y del guion corresponde a una fila de esta tabla. Al completarla, se reemplaza el marcador por el dato con su fuente.',
 TABLE(['Marcador', 'Qué falta', 'Quién', 'Dónde aparece'], PENDIENTES, 'Tabla 20. Pendientes del equipo.', (20, 32, 16, 32)) +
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
      '<div><span class="state">VERSIÓN DE TRABAJO · 27-NOV-2026 · CIFRAS AL 19-OCT</span></div></div></section>')

def toc(pages):
    items = []
    for cid, num, title, subs, lead, body in CH:
        items.append(f'<li><span class="n">{num}</span><span class="t">{title}</span><span class="pg">{pages.get(cid, "")}</span></li>')
        if subs:
            items.append('<li class="sub"><span class="t">' + ' · '.join(x.split(' ', 1)[1] if x[0].isdigit() or x[:2] == 'A.' else x for x in subs) + '</span></li>')
    return '<section class="tocpage"><h1><span class="num">Índice</span>Contenido</h1><ul class="toc">' + ''.join(items) + '</ul>' + \
      CALLOUT('Píldoras ámbar «PENDIENTE EQ-0X»: cifra o hecho que depende de una decisión del equipo. Píldoras grises «POR CONFIRMAR»: dato que confirma una persona. Píldoras con borde punteado «BORRADOR»: texto en primera persona que su autor debe revisar. Todas se listan en el Anexo B.', 'note', 'Cómo leer los marcadores.') + '</section>'

def render(pages):
    body = cover() + toc(pages)
    for cid, num, title, subs, lead, b in CH:
        n = f'<span class="num">{"Capítulo " + num if num and num.isdigit() else ("Anexo " + num if num else "Síntesis")}</span>'
        body += f'<section class="chap" id="{cid}"><h1 data-mark="§{cid}§">{n}{title}</h1><div class="lead">{md(lead)}</div>{b}</section>'
    css = DOC_CSS + '.refs p{text-align:left;padding-left:8mm;text-indent:-8mm;font-size:8.6pt;margin-bottom:1.4mm;line-height:1.4}.tocpage{break-after:page}'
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
