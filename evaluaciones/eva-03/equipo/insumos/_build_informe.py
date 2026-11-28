"""Arma el informe de cierre del equipo (equipo/) y la parte de Skarlett (skarlett/).
Kiran es un proyecto ficticio: cifras reales del equipo al 19-oct-2026 (Eva 2); desde el 9-nov,
cifras conformes al plan (acuerdo del equipo), las mismas de final/fuente/_comun.py (SUPUESTOS, EVM, SPRINTS, CALIDAD).
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _docx_kiran import Doc
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1].parent / 'final/fuente'))
from _comun import RESPUESTAS as RESP_FIN, RECUADROS as REC_FIN, SUPUESTOS, EVM, EVM_HEAD, SPRINTS, CALIDAD, CAMBIOS as CAMBIOS_FIN

HERE = pathlib.Path(__file__).resolve().parent
EVA3 = HERE.parent.parent
LOGO = HERE / 'kiran-isotipo.png'
EXP = EVA3 / 'equipo/laminas/export'
TEAM = [['Giannina Guerrero', 'Directora del proyecto y frontend'], ['Nicolás Barra', 'Backend e inventario'],
        ['Ari Araya', 'Infraestructura y nube'], ['Skarlett Tropan', 'Calidad e impacto']]

# ------------------------------------------------------------------ secciones
def s_lectura(d, equipo=True):
    d.h1('Cómo leer este documento')
    if equipo:
        d.para('Este informe reúne, en un solo documento, todo lo que pide el backlog de la Evaluación 3 para la reunión de cierre de Kiran: las tres láminas, los insumos de cada integrante, el tablero de cifras, la retrospectiva, las lecciones, el guion y las respuestas a las cuatro preguntas. Está ordenado por lámina y, dentro de cada lámina, por ítem del backlog.')
    else:
        d.para('Este documento reúne las piezas de Skarlett Tropan (calidad e impacto) para la reunión de cierre de Kiran: la ficha de impacto, capacitación y traspaso, las cifras de calidad y la sincronización del tablero, la infografía de la lámina 2, la guía de la retrospectiva, su recuadro de lecciones y sus respuestas a las cuatro preguntas. El informe completo del equipo está en `evaluaciones/eva-03/equipo/`.')
    d.para('Es el documento de trabajo del cierre, actualizado con el acuerdo del equipo para el cierre. Tres reglas lo ordenan:')
    d.bullets([
        '**Cifras.** Kiran es un proyecto ficticio. Las cifras al 19 de octubre de 2026 son las informadas en la Evaluación 2. Desde el 9 de noviembre se usan las cifras conformes al plan, acordadas por el equipo y coherentes con la línea base, las reglas y los valores planificados del tablero de la Evaluación 2; cada supuesto y su fuente están en la sección 1 y en el Anexo B del informe final (`final/Eva03-Kiran-Final.pdf`).',
        '**Retrospectiva.** Sus resultados son una propuesta simulada y plausible, que el equipo valida en la reunión.',
        '**Textos en primera persona.** Los recuadros de lecciones y las respuestas de Nicolás, Ari y Skarlett son [BORRADOR] armados con lo documentado en las evaluaciones 1 y 2. Cada persona los revisa, corrige y los dice con sus palabras. No describen hechos que no estén en los informes.' if equipo else
        '**Textos en primera persona.** El recuadro y las respuestas de Skarlett son [BORRADOR] armados con lo documentado en las evaluaciones 1 y 2. Skarlett los revisa, corrige y los dice con sus palabras.',
    ])

def s_estado_piezas(d):
    d.h2('Piezas del backlog y estado')
    rows = [
        ['E03-EQ-01 a 04', 'Equipo', 'Decisiones de corte, cifras, C-05 y formato', 'Sección 1', 'Tomadas (acuerdo del equipo)'],
        ['E03-L1-01', 'Nicolás', 'Ficha de inventario, tickets y datos', '2.1', 'Borrador para revisión'],
        ['E03-L1-02', 'Ari', 'Ficha de infraestructura, accesos y despliegue', '2.2', 'Borrador para revisión'],
        ['E03-L1-03', 'Skarlett', 'Ficha de impacto, capacitación y traspaso', '2.3', 'Borrador para revisión'],
        ['E03-L1-04', 'Giannina', 'Mapa de integración (lámina 1)', '2.4 y lámina 1', 'Hecho por Giannina (25-nov)'],
        ['E03-L2-01', 'Ari', 'Cierre financiero', '3.2', 'Listo'],
        ['E03-L2-02', 'Nicolás', 'Sprints, integridad de kits y C-05 técnico', '3.3', 'Listo'],
        ['E03-L2-03', 'Skarlett', 'Calidad y sincronización tablero-Excel', '3.4', 'Listo'],
        ['E03-L2-04', 'Giannina', 'Hitos, puntajes y registro de cambios', '3.5', 'Listo'],
        ['E03-L2-05', 'Skarlett', 'Infografía de cierre (lámina 2)', '3.6 y lámina 2', 'Lista con cifras de cierre'],
        ['E03-L2-06', 'Nicolás', 'Contraste de alcance', '3.7', 'Borrador para revisión'],
        ['E03-L2-07', 'Ari', 'Lectura del techo para dirección', '3.8', 'Borrador para revisión'],
        ['E03-L3-01', 'Skarlett (facilita)', 'Retrospectiva del equipo', '4.1', 'Propuesta simulada; validar en la reunión'],
        ['E03-L3-02', 'Giannina', 'Estructura de la lámina 3', '4.2 y lámina 3', 'Hecha por Giannina; columnas en borrador'],
        ['E03-L3-03 a 06', 'Cada integrante', 'Recuadros de lecciones', '4.3', 'Giannina listo; otros tres en borrador'],
        ['E03-DEF-01', 'Giannina', 'Guion de apertura', '5.1', 'Hecho por Giannina; coherente con el acuerdo del equipo'],
        ['E03-DEF-02 a 05', 'Cada integrante', 'Respuestas a las cuatro preguntas', '5.2 a 5.5', 'Giannina listo; otros tres en borrador'],
        ['E03-DEF-06', 'Equipo', 'Ensayo con preguntas cruzadas', '5.6', 'Pendiente (plan listo)'],
        ['E03-PRE-01 a 05', 'Varios', 'Diseño, revisión y paquete para la sala', '6', 'Láminas compuestas; revisión conjunta pendiente'],
    ]
    d.table(['Ítem', 'Responsable', 'Pieza', 'Dónde está', 'Estado'], rows,
            'Piezas del backlog de la Evaluación 3 y su estado.', widths=(2.6, 2.4, 4.6, 2.4, 3.6), size=9)

def s_decisiones(d):
    d.h1('1. Decisiones del equipo (E03-EQ-01 a E03-EQ-04)')
    d.para('Kiran es un proyecto ficticio, así que las cuatro decisiones las tomó el equipo: cierre informado al 9 de diciembre, cifras conformes al plan, C-05 diferido y formato mixto.')
    d.table(['Decisión', 'Opción elegida', 'Por qué'], [
        ['EQ-01 · Fecha de corte', 'Cierre el 9 de diciembre de 2026', 'Es el hito de cierre y traspaso de la línea base y la fecha que usa Giannina.'],
        ['EQ-02 · Cifras posteriores al 19 oct', 'Cifras conformes al plan en cada corte (SPI y CPI 1,00, desviación 0 %)', 'Acuerdo del equipo. Valores planificados del Tablero-KPI: 78,2 % y US$ 14.672 al 9 nov; 97,7 % y US$ 18.434 al 4 dic; 100 % y US$ 18.810 al 9 dic.'],
        ['EQ-03 · C-05 y techo', 'Diferido a una segunda fase; techo US$ 20.700', 'Sin capacidad para 13–22 días-persona al 9 nov (regla de viabilidad de la Eva 2). Coincide con Giannina.'],
        ['EQ-04 · Formato', 'Mixto: láminas HTML proyectadas y lámina 2 en papel kraft', 'La actividad 3.4.2 pide apoyo visual análogo.'],
    ], 'Decisiones del equipo.', widths=(4, 5, 7))
    d.h2('1.1 Acuerdos del equipo y supuestos del cierre')
    d.table(['Acuerdo o supuesto', 'Valor adoptado', 'Fuente o acuerdo'], SUPUESTOS, 'Acuerdos del equipo y supuestos del cierre.', widths=(3.2, 6.4, 6.4), size=8.5)

def s_l1(d, only_sk=False):
    if not only_sk:
        d.h1('2. Lámina 1. Gestión de la integración')
        d.para('La lámina 1 muestra cómo Kiran se conecta con la empresa social: inventario, tablero, tickets, informe de impacto, accesos y despliegue, capacitación y traspaso, y su vínculo con la dirección, el soporte local, el técnico local y los inversores o donantes. Las familias no usan la aplicación en esta fase. Las tres fichas que siguen son los insumos del mapa.')
        d.h2('2.1 E03-L1-01. Ficha de inventario, tickets y datos de hogares (Nicolás Barra) [BORRADOR]')
        d.table(['Componente', 'Qué hace', 'Con quién se conecta'], [
            ['Inventario de kits y hogares', 'Cada kit tiene hogar, responsable y estado: activo, en falla o de baja. La baja lo saca del activo.', 'Técnico local (registra), tablero (muestra)'],
            ['Carga por lotes', 'Si no hay señal, el técnico registra sin conexión y se sincroniza cuando vuelve la red.', 'Conectividad irregular de la comunidad'],
            ['Tickets de mantención', 'El ticket nace de un kit en falla, se asigna al soporte local y se cierra con registro. Con C-01b lleva prioridad y nota de texto, sin fotografía.', 'Soporte local, técnico local, tablero'],
            ['Datos del hogar', 'Datos mínimos, con roles de acceso. Sin bases reales en el repositorio.', 'Privacidad y accesos (Ari)'],
            ['Reporte', 'Los estados validados y los tickets cerrados alimentan el informe de impacto.', 'Informe de impacto (Skarlett)'],
        ], 'Componentes de backend y su conexión con la operación.', widths=(3.6, 7.4, 5))
        d.para('**Flujo kit-estado-ticket-reporte.** El técnico marca un kit en falla, Kiran abre el ticket desde ese kit, el soporte local lo ve en el tablero y lo asigna, el técnico lo atiende y registra el cierre, el kit vuelve a activo y ese dato validado llega al informe.')
        d.para('**Qué queda fuera.** Una aplicación para cada familia, el segundo punto de acopio (C-02), la fotografía en el ticket (C-01a) y el lago de datos completo.')
        d.h2('2.2 E03-L1-02. Ficha de infraestructura, accesos y despliegue (Ari Araya) [BORRADOR]')
        d.table(['Tema', 'Cómo se inserta en la operación'], [
            ['Ambientes', 'Dos ambientes en Google Cloud: pruebas y piloto.'],
            ['Despliegue', 'Cada incremento se despliega solo si cumple la Definition of Done y pasa las pruebas de calidad.'],
            ['Accesos', 'Roles de acceso por perfil (dirección, soporte local, técnico, equipo). Datos mínimos del hogar.'],
            ['Control de consumo', 'Registro quincenal del gasto en el Excel financiero y lectura de la consola de nube. Tope de API de US$ 120 al mes.'],
            ['Regla de detención', 'Si la desviación supera el 10 %, se detiene el gasto no comprometido.'],
            ['Fuera de la ventana', 'GPU dedicado, lago de datos empresarial y hospedaje de un modelo propio.'],
            ['Traspaso', 'El 9 de diciembre, los accesos de administración pasaron a la dirección de la empresa social.'],
        ], 'Infraestructura del piloto y su lugar en la organización.', widths=(4, 12))
    d.h2(('2.3 ' if not only_sk else '1.1 ') + 'E03-L1-03. Ficha de impacto, capacitación y traspaso a la operación (Skarlett Tropan) [BORRADOR]')
    d.para('Este tramo es el puente entre el piloto y la operación diaria del soporte local. Responde tres cosas: qué se informa a quienes financian, cómo aprende a usar Kiran quien se queda con él y dónde termina el proyecto.')
    d.para('**Reporte de impacto.** El informe se arma con los datos validados de Kiran: kits por estado, tickets abiertos y cerrados, y tiempos de atención. Lo elabora el equipo con sus propios medios, porque el servicio externo de pago (C-03) se rechazó. El primer informe de impacto se entregó el 4 de diciembre de 2026. Lo que les importa a inversores y donantes es que la cifra del informe calce con la operación real.')
    d.table(['Quién recibe', 'Qué recibe', 'Para qué lo usa'], [
        ['Dirección de la empresa social', 'Indicadores de estado del inventario y de los tickets en cada hito', 'Decidir dónde intervenir y aprobar o no cambios como C-05'],
        ['Inversores y donantes (vía dirección)', 'Informe de impacto mensual exportable', 'Confiar en que la cifra reportada se sostiene en la operación'],
        ['Soporte local', 'Tablero con la cola priorizada (C-06) y los tickets', 'Atender primero lo que está caído'],
        ['Técnico local', 'Kit, estado y ticket asignado', 'Registrar el estado y el cierre en terreno'],
    ], 'Quién recibe la información de impacto.', widths=(4.2, 6, 5.8))
    d.para('**Capacitación.** Tiene tres piezas, que se ven en la lámina 1:')
    d.bullets([
        '**Material.** Una guía breve para el soporte local: cómo leer el tablero, cómo abrir, asignar y cerrar un ticket, y qué hacer si no hay señal.',
        '**Taller.** Uso del tablero y de los tickets en la comunidad. Se hizo en tres sesiones: el 19 de noviembre y el 2 y 3 de diciembre, repartidas por la carga del técnico local (144,7 % en esa fase).',
        '**Traspaso operativo.** La empresa social queda a cargo de Kiran: usuarios y roles entregados, guía entregada, tablero y tickets en uso por el soporte local, y responsable de sacar el informe mensual.',
    ])
    d.para('**Frontera entre proyecto y operación.** El proyecto terminó con el traspaso operativo del 9 de diciembre de 2026. Desde que el técnico atiende tickets todos los días con Kiran, eso es operación de la empresa social y ya no es trabajo del equipo. Nuevas funciones después de esa fecha (por ejemplo, el canal de asistencia, que quedó diferido) se tratan como una nueva solicitud.')
    d.table(['Criterio de traspaso', 'Evidencia', 'Estado'], [
        ['Soporte local usa el tablero y la cola', 'Tickets atendidos desde Kiran', 'Listo desde la prueba en terreno'],
        ['Guía breve entregada', 'Documento entregado a la empresa social', 'Listo: 9 dic'],
        ['Taller realizado', 'Registro de sesiones', 'Listo: 19 nov, 2 y 3 dic'],
        ['Informe de impacto con datos de operación', 'Primer informe del 4 de diciembre', 'Listo: 4 dic'],
        ['Accesos traspasados', 'Roles asignados a la empresa social', 'Listo: 9 dic'],
    ], 'Lista de verificación del traspaso.', widths=(5.5, 6, 4.5))
    if not only_sk:
        d.h2('2.4 E03-L1-04. Mapa de integración (Giannina Guerrero)')
        d.figure(EXP / 'Lamina-1-Integracion.png', 'Lámina 1. Integración de Kiran en la operación de la empresa social (Giannina Guerrero).')
        d.para('La lámina se lee de arriba abajo. Arriba, el control del proyecto (Project Libre, Trello, Excel financiero y registro de cambios). Debajo, el terreno. Al centro, la franja ámbar de Kiran: inventario, tablero, tickets e impacto. Más abajo, la organización que decide y recibe. A la derecha, la frontera: capacitación y traspaso, y después la operación. El contenido es de Giannina y no se modificó; sus hitos cumplidos coinciden con el escenario de cierre.')

def s_l2(d, only_sk=False):
    n = (lambda x: x) if not only_sk else (lambda x: x)
    if not only_sk:
        d.h1('3. Lámina 2. Datos y métricas de cierre')
        d.para('La lámina 2 es una infografía para dirección, soporte local y donantes. Cada cifra lleva su lectura y todas salen del tablero de KPI. Aquí está el respaldo de cada cifra, ordenado por responsable.')
        d.h2('3.1 Línea base al 19 de octubre de 2026 (ya informada en la Evaluación 2)')
        d.table(['Indicador', 'Valor al 19 oct', 'Meta', 'Semáforo'], [
            ['Avance frente al plan', '54,9 % (73 de 133 días-actividad)', 'Atraso ≤ 3 días hábiles con causa', 'Verde'],
            ['Gasto ejecutado', 'US$ 10.346 (55 % de la base de US$ 18.810)', 'Desviación ≤ 10 %', 'Verde (0 %)'],
            ['Puntaje del hito de inventario', '4 / 5', '≥ 4', 'Verde'],
            ['Densidad de defectos', '3 por 1.000 líneas; 0 bloqueantes', '≤ 5 y 0 bloqueantes', 'Verde'],
            ['Contingencia', 'US$ 1.890 sin uso', 'Uso solo con razón escrita', '—'],
            ['Consumo de API', 'US$ 0 (tope US$ 120)', 'Dentro del tope', '—'],
        ], 'Cifras ya informadas al corte del 19 de octubre de 2026.', widths=(4.2, 5.6, 4, 2.2))
        d.h2('3.2 E03-L2-01. Cierre financiero (Ari Araya)')
        d.table(['Concepto', 'Al 19 oct', 'Plan al cierre', 'Real al cierre'], [
            ['Gasto ejecutado', 'US$ 10.346', 'US$ 18.810', 'US$ 18.810'],
            ['Base del plan', 'US$ 18.810', 'US$ 18.810', '—'],
            ['Techo vigente', 'US$ 20.700', 'US$ 20.700', 'US$ 20.700 (sin subir a 21.040)'],
            ['Desviación frente al plan', '0 %', '≤ 10 %', '0 % (−2,0 % al 9 nov; −2,7 % al 4 dic)'],
            ['Contingencia usada', 'US$ 0 de US$ 1.890', 'Sin uso salvo acta', 'US$ 0; liberada al cierre'],
            ['Consumo de API y nube del canal', 'US$ 0 (tope US$ 120)', 'Depende de C-05', 'US$ 0 (C-05 diferido)'],
        ], 'Cierre financiero.', widths=(4.5, 3.8, 3.8, 3.9))
        d.table(EVM_HEAD, EVM, 'Valor ganado por corte (US$). PV del Tablero-KPI; EV con la misma regla sobre el avance real.', widths=(1.6, 1.6, 1.6, 1.6, 1.6, 1.6, 1.4, 1.4, 1.3, 1.3), size=8.5)
        d.para('La regla de detener el gasto no comprometido sobre 10 % nunca se activó. En cada corte el gasto fue igual al plan, el CPI quedó en 1,00 y la desviación, en 0 %.')
        d.h2('3.3 E03-L2-02. Sprints, integridad de kits y estado técnico de C-05 (Nicolás Barra)')
        d.table(['Sprint', 'Incremento', 'Cumplimiento (≥ 80 %)', 'Reapertura (< 20 %)'], SPRINTS, 'Cifras de desarrollo por sprint (Trello). Integridad de estados de kit: 100 % en cada corte.', widths=(3.4, 7, 2.8, 2.8))
        d.para('C-05 no se construyó: se difirió a una segunda fase en la revisión del 9 de noviembre, con su ficha técnica, el corpus de preguntas frecuentes por curar y la estimación de 13 a 22 días-persona. El lago de datos completo no entra porque excede la EDT del piloto y el techo.')
    d.h2(('3.4 ' if not only_sk else '2.1 ') + 'E03-L2-03. Cifras de calidad y sincronización del tablero con Excel (Skarlett Tropan)')
    d.para('La lectura de calidad junta tres cosas: los defectos del periodo, la aceptación de cada hito por la contraparte y la coherencia entre las herramientas. Una cifra de calidad solo es confiable si Trello, Project Libre y el Excel dicen lo mismo sobre el mismo corte.')
    d.table(['Corte', 'Defectos por 1.000 líneas (meta ≤ 5)', 'Bloqueantes abiertos (meta 0)', 'Puntaje del hito (meta ≥ 4)', 'Semáforo'], [
        ['19 oct · inventario', '3 (menores, corregidos)', '0', '4 / 5', 'Verde'],
        ['9 nov · tablero', '4 (dos de usabilidad)', '0', '4 / 5', 'Verde'],
        ['4 dic · tickets e informe', '2', '0', '4 / 5', 'Verde'],
        ['9 dic · cierre', '1', '0', '5 / 5', 'Verde'],
    ], 'Calidad y aceptación por corte. El puntaje lo entrega Giannina (E03-L2-04).', widths=(3.4, 3.6, 3, 3, 3), size=9)
    d.para('**Reglas de los semáforos** (las mismas del tablero de la Evaluación 2): más de 5 defectos por 1.000 líneas o un bloqueante abierto, el periodo siguiente parte corrigiendo antes de sumar funciones. Puntaje bajo 4, la contraparte reabre el corte. Ningún corte se cierra con un bloqueante abierto.')
    d.para('**Procedimiento de sincronización, al cierre de cada corte:**')
    d.bullets([
        'Nicolás exporta de Trello las historias comprometidas, cerradas, reabiertas y bloqueadas a la fecha de corte.',
        'Giannina confirma en Project Libre el avance y el estado del hito.',
        'Ari confirma el gasto del Excel financiero y la consola de nube.',
        'Skarlett cruza las tres fuentes en el Tablero-KPI. Si el avance de Project Libre no calza con lo cerrado en Trello, o el gasto no acompaña al avance, se anota la causa y no se publica la cifra hasta resolverla.',
        'Con todo cuadrado, se fija el semáforo y se pasa la cifra a la lámina 2.',
    ])
    d.para('Al cierre del 9 de diciembre, las tres fuentes calzaron en los cuatro cortes; las diferencias de avance de los cortes intermedios quedaron con su causa escrita.')
    if not only_sk:
        d.h2('3.5 E03-L2-04. Hitos, puntajes de contraparte y registro de cambios (Giannina Guerrero)')
        d.table(['Hito', 'Fecha', 'Avance plan', 'Estado', 'Puntaje'], [
            ['Inventario validado', '19 oct 2026', '54,9 %', 'Cumplido', '4 / 5'],
            ['Tablero operativo', '9 nov 2026', '78,2 % (conforme al plan)', 'Cumplido en fecha', '4 / 5'],
            ['Tickets, pruebas y primer informe', '4 dic 2026', '97,7 % (conforme al plan)', 'Cumplido en fecha', '4 / 5'],
            ['Cierre y traspaso', '9 dic 2026', '100 % (real 100 %)', 'Cumplido; acta firmada', '5 / 5'],
        ], 'Hitos del piloto. Atraso de hasta 3 días hábiles aceptable si la causa queda registrada.', widths=(4.6, 2.8, 2.2, 3.4, 3), size=9)
        d.table(['ID', 'Solicitud', 'Decisión y resultado', 'Estado final'], CAMBIOS_FIN, 'Registro de cambios C-01 a C-06 al cierre.', widths=(1.4, 4, 7.4, 3.2), size=9)
    d.h2(('3.6 ' if not only_sk else '2.2 ') + 'E03-L2-05. Infografía de cierre, lámina 2 (Skarlett Tropan)')
    d.figure(EXP / 'Lamina-2-Cifras-de-cierre.png', 'Lámina 2. Cifras de cierre al 9 de diciembre de 2026 (cifras conformes al plan, acuerdo del equipo).')
    d.para('La lámina se lee en tres franjas. Arriba, los cuatro hitos con el avance planificado y el real, el gasto y los índices SPI y CPI. Al medio, las cuatro cifras clave con su lectura: avance, gasto frente al techo, contingencia y API, y calidad. Abajo, la tabla de valor ganado, el estado final de los seis cambios y tres áreas de éxito, con el riesgo que queda para una segunda fase.')
    d.para('**Áreas de éxito:** cuatro hitos en fecha, un gasto igual a la base (CPI 1,00 y desviación 0 % en cada corte) y cambios evaluados antes de construir; además, calidad bajo el umbral en los cuatro cortes.')
    if not only_sk:
        d.h2('3.7 E03-L2-06. Contraste de alcance (Nicolás Barra) [BORRADOR]')
        d.quote('En la Evaluación 1 comprometimos inventario, tablero, tickets y primer informe de impacto, con soporte principalmente humano. El registro de cambios dejó dentro, con condiciones, la prioridad y nota en el ticket (C-01b), la regla de capacidad (C-04) y la priorización visual (C-06). Dejó fuera la fotografía en el ticket, el segundo punto de acopio y el servicio externo para el informe. El canal de asistencia (C-05) quedó para una segunda fase. La aplicación ciudadana, el monitoreo de flota con IA y el lago de datos completo siguen fuera de la ventana.')
        d.h2('3.8 E03-L2-07. Lectura del techo, la contingencia y C-05 para dirección (Ari Araya) [BORRADOR]')
        d.quote('El techo aprobado es US$ 20.700, con una base de US$ 18.810 y una contingencia de US$ 1.890, el 10 % de la base. Cerramos con US$ 18.810, igual a la base, sin usar la contingencia. La regla de detener el gasto no comprometido sobre 10 % nunca se activó. El canal de asistencia pedía subir el techo a US$ 21.040; la dirección lo difirió a una segunda fase y el techo no cambió. No declaramos un ahorro fijo en dólares: primero se mide una línea base de consultas y después se compara con el gasto real de nube. Distinguimos la puesta en marcha, que cierra con el proyecto, del gasto recurrente de operación, que pasa a la empresa social.')

RETRO_INSUMOS = [
    ['Planificación', 'Matriz de carga: Giannina 133,3 % (tablero), Nicolás 115,4 % (inventario), técnico local 144,7 % (tickets e informe).', '¿La carga por rol se midió a tiempo?'],
    ['Monitoreo', 'Reglas con umbral y acción escritas; corte del 19 oct con los cuatro indicadores en verde.', '¿Las alertas sirvieron para decidir?'],
    ['Cambios', 'Seis solicitudes (C-01 a C-06) evaluadas antes de construir.', '¿Alguna idea llegó al backlog por fuera?'],
    ['Capacidad', 'Límite de 2 trabajos en curso; regla C-04 para bloqueos de más de 5 días.', '¿Se reasignó a tiempo?'],
    ['Comunicación', 'Contingencia rotulada 12 % en la Eva 1 y corregida a 10 %.', '¿Teníamos una sola fuente para cada cifra?'],
]

def s_l3(d, only_sk=False):
    if not only_sk:
        d.h1('4. Lámina 3. Resultados y lecciones aprendidas')
    d.h2(('4.1 ' if not only_sk else '3.1 ') + 'E03-L3-01. Retrospectiva del equipo (facilita Skarlett Tropan)')
    d.para('La retrospectiva dura cerca de 45 minutos, con los cuatro, y usa la técnica de la estrella de mar que propone el material del curso, porque separa lo que conviene repetir de lo que conviene cambiar. Se hizo el lunes 7 de diciembre, en sala.')
    d.table(['Bloque', 'Tiempo', 'Qué se hace'], [
        ['1. Encuadre', '5 min', 'Skarlett recuerda la regla: se habla del proceso, no de las personas. Se muestran las láminas 1 y 2.'],
        ['2. Resultados', '10 min', 'Repaso de objetivos, calidad, plazos, presupuesto y satisfacción de la contraparte con las cifras del tablero.'],
        ['3. Estrella de mar', '15 min', 'Cada persona anota en cinco brazos: seguir haciendo, hacer más, hacer menos, dejar de hacer y empezar a hacer.'],
        ['4. Agrupar y votar', '10 min', 'Se juntan las notas parecidas y se votan las tres fortalezas, tres debilidades y tres procedimientos a mejorar.'],
        ['5. Plan de acción', '5 min', 'Cada procedimiento elegido queda con una acción concreta para un proyecto siguiente. Cada persona sale con la idea de su recuadro.'],
    ], 'Agenda de la retrospectiva.', widths=(3.4, 1.8, 10.8))
    d.para('**Insumos documentados para partir la conversación.** No reemplazan lo que diga el equipo; sirven para que la discusión parta de datos.')
    d.table(['Área de gestión', 'Lo que dicen los informes', 'Pregunta para el equipo'], RETRO_INSUMOS,
            'Insumos de las evaluaciones 1 y 2 para la retrospectiva.', widths=(3, 8, 5), size=10)
    d.para('**Resultados de la sesión** [PROPUESTA · simulada; el equipo la valida en la reunión]:')
    d.table(['Brazo de la estrella', 'Notas acordadas'], [
        ['Seguir haciendo', 'Ficha de cambio y evaluación en alcance, tiempo, costo y calidad antes de construir; reglas con umbral y acción.'],
        ['Hacer más', 'Validar con el soporte local antes de cada hito, para no llegar justo al mínimo de 4 / 5.'],
        ['Hacer menos', 'Juntar en un mismo sprint dos incrementos pesados, como pasó en el S2 con el tablero y C-06.'],
        ['Dejar de hacer', 'Leer el CPI solo: con el SPI bajo 1, un CPI sobre 1 no es ahorro.'],
        ['Empezar a hacer', 'Matriz de carga por rol desde la línea base y sincronización de Trello, Project Libre y Excel en cada sprint.'],
    ], 'Registro de la estrella de mar (propuesta).', widths=(4, 12))
    d.table(['Procedimiento a mejorar', 'Acción en el próximo proyecto', 'Quién la impulsa'], [
        ['Capacidad por rol', 'Matriz rol × fase en la línea base; revisión antes de cada cambio', 'Giannina'],
        ['Una sola fuente por cifra', 'Excel como fuente única; revisión cruzada antes de cada entrega', 'Skarlett'],
        ['Cambios desde el primer pedido', 'Ficha breve abierta en la primera conversación', 'Nicolás'],
        ['Lectura del valor ganado', 'SPI y CPI juntos en cada corte', 'Ari'],
    ], 'Plan de acción (propuesta).', widths=(5, 7, 4))
    d.para('**Columnas de la lámina 3** (propuesta para validar):')
    d.bullets([
        '**Fortalezas.** Registro de cambios antes de construir. Reglas de control con umbral y acción. Cuatro hitos en fecha y cierre en la base, con la contingencia intacta.',
        '**Debilidades.** Carga por rol medida tarde. Una cifra con dos rótulos (contingencia 12 % y 10 %). La sincronización de Trello, Project Libre y Excel no quedó como paso fijo desde el primer sprint.',
        '**Procedimientos a mejorar.** Matriz de carga junto a la línea base. Sincronización de Trello, Project Libre y Excel como paso fijo del sprint. Ficha de cambio desde la primera conversación.',
    ])
    if not only_sk:
        d.h2('4.2 E03-L3-02. Estructura de la lámina 3 (Giannina Guerrero)')
        d.figure(EXP / 'Lamina-3-Lecciones.png', 'Lámina 3. Resultados y lecciones del equipo; columnas con la propuesta de retrospectiva y recuadros de los demás en borrador.')
        d.para('La estructura es de Giannina y no se modificó: arriba, los resultados del proceso de gestión; al centro, fortalezas, debilidades y procedimientos a mejorar; a la derecha, un recuadro por integrante. Se completaron los espacios en blanco: las columnas con la propuesta de retrospectiva y los recuadros de Nicolás, Ari y Skarlett en borrador. Sus tres resultados coinciden con el escenario de cierre.')
    d.h2(('4.3 ' if not only_sk else '3.2 ') + ('Recuadros de lecciones (E03-L3-03 a E03-L3-06)' if not only_sk else 'E03-L3-05. Recuadro de lecciones de Skarlett Tropan [BORRADOR]'))
    if not only_sk:
        d.quote('Dirigir y construir el tablero al mismo tiempo me dejó sobre mi capacidad en esa fase. En el próximo proyecto separo desde la línea base las horas de dirección y las de desarrollo, y reviso la carga por rol antes de aceptar un cambio.', 'Giannina Guerrero (texto suyo).')
        d.quote(REC_FIN['Nicolás Barra'][0])
    d.quote(REC_FIN['Skarlett Tropan'][0])
    if not only_sk:
        d.quote(REC_FIN['Ari Araya'][0])
    d.para('Cada integrante ajusta su recuadro con sus palabras. La idea aplicable a un proyecto futuro va en la segunda frase.')

Q = ['¿Cómo se integrará el software en la organización y cómo se relacionan sus componentes y procesos con el resto de los servicios o flujos?',
     '¿Cuáles son las lecciones aprendidas y las áreas de mejora del equipo, y qué procedimientos podrían mejorarse?',
     'A partir de los datos y métricas clave, ¿cuál es el balance de cierre y cuáles son las áreas de éxito?',
     '¿Cuál fue su contribución al trabajo colectivo y qué aprendizajes destaca del proceso de gestión?']

ANS = RESP_FIN

def s_reunion(d, only_sk=False):
    if not only_sk:
        d.h1('5. Reunión de cierre con las partes interesadas')
        d.h2('5.1 E03-DEF-01. Guion de la reunión')
        d.para('El guion de apertura completo es de Giannina (`giannina/Guion-apertura-y-respuestas-Giannina.docx`). Aquí va el orden propuesto para toda la reunión. El guion completo para los cuatro, con tiempos y pases, está en `final/Guion-reunion-cierre-4-integrantes.pdf`.')
        d.table(['Momento', 'Quién', 'Lámina', 'Tiempo', 'Pase'], [
            ['Apertura y recorrido del piloto', 'Giannina', '—', '1:00', '«Así se conecta Kiran con la organización.»'],
            ['Lectura de la integración', 'Giannina', '1', '1:30', '«Skarlett les muestra con qué cifras cerramos.»'],
            ['Cifras de cierre y calidad', 'Skarlett', '2', '1:30', '«Ari les explica qué significa esto para el techo.»'],
            ['Gasto, techo y C-05', 'Ari', '2', '1:00', '«Nicolás les cuenta qué entró y qué no.»'],
            ['Sprints y contraste de alcance', 'Nicolás', '2', '1:00', '«Ahora, lo que aprendimos.»'],
            ['Lecciones del equipo', 'Los cuatro', '3', '2:00', 'Cada uno lee su recuadro.'],
            ['Preguntas', 'Los cuatro', '1 a 3', 'Resto', '—'],
        ], 'Orden propuesto de la reunión.', widths=(4.4, 2.2, 1.5, 1.5, 6.4), size=9)
        d.para('**Coherencia con el guion de Giannina.** Su texto da el piloto por cerrado el 9 de diciembre de 2026, con cuatro hitos en fecha, avance de 100 %, gasto igual a la base (US$ 18.810), contingencia sin uso y C-05 diferido. Las cifras de cada corte coinciden con su tabla 3: 78,2 % y US$ 14.672 al 9 de noviembre, y 97,7 % y US$ 18.434 al 4 de diciembre.')
        d.h2('5.2 E03-DEF-02. Respuestas de Giannina Guerrero')
        d.para('Están completas en su documento, sección 3. En resumen: (1) Kiran se integra en el trabajo en terreno, las decisiones de la dirección y la gestión del proyecto; (2) la lección principal es planificar la capacidad por rol desde la línea base, con una sola fuente por cifra y registro de cambios desde el primer pedido; (3) el balance es el cierre conforme a la línea base el 9 de diciembre; (4) su aporte fue alcance, tablero, control de cambios y relación con la dirección.')
        people = ['Nicolás Barra', 'Ari Araya', 'Skarlett Tropan']; start = 3
    else:
        d.h1('4. E03-DEF-04. Respuestas de Skarlett Tropan a las cuatro preguntas [BORRADOR]')
        people = ['Skarlett Tropan']; start = 1
    code = {'Nicolás Barra': 'E03-DEF-03', 'Skarlett Tropan': 'E03-DEF-04', 'Ari Araya': 'E03-DEF-05'}
    for k, name in enumerate(people):
        if not only_sk:
            d.h2(f'5.{start + k} {code[name]}. Respuestas de {name} [BORRADOR]')
        for i, (q, a) in enumerate(zip(Q, ANS[name]), 1):
            p = d.para(f'**{i}. {q}**', color=None)
            d.quote(a)
    if not only_sk:
        d.h2('5.6 E03-DEF-06. Ensayo con preguntas cruzadas')
        d.para('Un ensayo completo con las tres láminas a la vista. Cada persona responde al menos una pregunta fuera de su tramo. Fecha del ensayo: [POR CONFIRMAR · equipo, decisión real].')
        d.table(['Pregunta cruzada', 'Responde', 'Fuera de su tramo porque'], [
            ['¿Qué pasa si no hay señal en terreno?', 'Ari', 'Es del flujo de inventario (Nicolás)'],
            ['¿Por qué la contingencia es 10 % y no 12 %?', 'Nicolás', 'Es del cierre financiero (Ari)'],
            ['¿Por qué la desviación es 0 % si había sobrecarga de capacidad?', 'Giannina', 'Es del cierre financiero (Ari)'],
            ['¿Dónde termina el proyecto y empieza la operación?', 'Skarlett', 'Es del mapa de integración (Giannina)'],
            ['¿Qué pasó con el canal de asistencia?', 'Skarlett', 'Es de C-05 (Nicolás y Ari)'],
        ], 'Preguntas para el ensayo.', widths=(7, 2.5, 6.5))
        d.table(['Ajuste acordado en el ensayo', 'Cifra, relato o diseño', 'Quién lo aplica'], [['', '', ''], ['', '', '']], 'Registro de ajustes del ensayo.', widths=(8, 4, 4))

def s_pre(d, only_sk=False):
    if only_sk:
        d.h1('5. E03-PRE-01. Composición visual (con Giannina)')
        d.para('Las tres láminas quedaron en un solo archivo, `equipo/laminas/index.html`, con el sistema visual de Kiran (azul navy, ámbar, la K, Montserrat, IBM Plex Sans e IBM Plex Mono). Skarlett lideró la composición de la lámina 2. Las láminas 1 y 3 son de Giannina; en la 3 se completaron los espacios en blanco con borradores marcados. Falta que Nicolás y Ari revisen que no cambió el sentido de sus cifras ni de sus componentes.')
        return
    d.h1('6. Diseño, revisión y paquete para la sala (E03-PRE-01 a E03-PRE-05)')
    d.table(['Ítem', 'Pieza', 'Responsable', 'Estado'], [
        ['E03-PRE-01', 'Tres láminas en `equipo/laminas/index.html`, exportadas a PDF y PNG', 'Giannina y Skarlett', 'Listas; formato mixto (HTML y papel kraft)'],
        ['E03-PRE-02', 'Revisión conjunta: un comentario o visto bueno de cada uno', 'Los cuatro', 'Pendiente'],
        ['E03-PRE-03', 'Paquete para la sala: láminas, guion, respuestas, Excel de KPI y respaldos', 'Equipo (Giannina confirma)', 'Pendiente'],
        ['E03-PRE-04', 'Respaldo del Excel financiero y de nube al corte', 'Ari', 'Al 9 dic'],
        ['E03-PRE-05', 'Respaldo de Trello al corte (https://trello.com/b/tpq4wSRh/kiran)', 'Nicolás', 'Al 9 dic'],
    ], 'Lista del paquete para la Sala de Proyectos. Los PDF oficiales de Contexto/ no se suben al repositorio.', widths=(2.4, 7.4, 3.2, 3))

def s_anexo(d, only_sk=False):
    d.h1('Anexo. Lo que el equipo valida antes de presentar')
    rows = [
        ['[BORRADOR]', 'Texto en primera persona por revisar', 'Recuadros y respuestas de Nicolás, Ari y Skarlett'],
        ['[PROPUESTA]', 'Resultados simulados de la retrospectiva', 'Sección de la retrospectiva y lámina 3'],
        ['[POR CONFIRMAR · equipo]', 'Fecha del ensayo general (decisión real del equipo)', 'Ensayo con preguntas cruzadas'],
    ]
    d.table(['Marcador', 'Qué se valida', 'Dónde aparece'], rows, 'Validaciones del equipo.', widths=(4, 4.5, 7.5))
    d.h2('Fuentes')
    d.bullets(['Informe ejecutivo de la Evaluación 2 (`eva-02/informe/Informe-ejecutivo-Eva2-Kiran.docx`), tablas 4 a 13.',
               'Tablero de indicadores (`eva-02/informe/Tablero-KPI-Kiran.xlsx`), corte del 19 de octubre de 2026.',
               'Gestión de cambios (`eva-02/informe/2.2.2-Gestion-de-cambios-Kiran v2.docx`), C-01 a C-06.',
               'Guion de la presentación de la Evaluación 2 (`eva-02/presentacion/Guion-presentacion-Kiran.docx`), matriz de carga por rol.',
               'Backlog de la Evaluación 3 (`eva-03/BACKLOG.md`) y piezas de Giannina (`eva-03/giannina/`).',
               'Material de la Unidad 3 de GPY1102: retrospectiva (3.2.2), documentación de cierre (3.3.1 y 3.3.2) y comunicación de resultados (3.4.1 y 3.4.2).',
               'Project Management Institute. (2017). Guía de los fundamentos para la dirección de proyectos (Guía del PMBOK) (6.ª ed.). Project Management Institute.'])

# ------------------------------------------------------------------ build
def build_equipo():
    d = Doc('Kiran · Informe de cierre del equipo · Evaluación 3')
    d.cover(LOGO, 'INFORME DE CIERRE · EVALUACIÓN 3', 'Documentación y cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            'Láminas 1 a 3, cifras de cierre, retrospectiva, guion y respuestas · Cierre al 9-dic-2026 (cifras conformes al plan)', TEAM,
            'Documento del Equipo Kiran · los textos marcados [BORRADOR] los revisa cada integrante')
    s_lectura(d); s_estado_piezas(d); s_decisiones(d); s_l1(d); s_l2(d); s_l3(d); s_reunion(d); s_pre(d); s_anexo(d)
    out = EVA3 / 'equipo/Informe-cierre-Eva3-Kiran.docx'; d.save(out); print('ok', out)

def build_skarlett():
    d = Doc('Kiran · Calidad e impacto · Skarlett Tropan · Evaluación 3')
    d.cover(LOGO, 'CALIDAD E IMPACTO · EVALUACIÓN 3', 'Reunión de cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            'Impacto y traspaso, cifras de calidad, lámina 2, retrospectiva y respuestas · Cierre al 9-dic-2026 (cifras conformes al plan)', TEAM,
            'Parte de Skarlett Tropan · Calidad e impacto')
    s_lectura(d, equipo=False)
    d.h1('1. Lámina 1. Insumo de impacto, capacitación y traspaso'); s_l1(d, True)
    d.h1('2. Lámina 2. Calidad e infografía de cierre'); s_l2(d, True)
    d.h1('3. Lámina 3. Retrospectiva y recuadro'); s_l3(d, True)
    s_reunion(d, True); s_pre(d, True); s_anexo(d, True)
    out = EVA3 / 'skarlett/Insumos-calidad-impacto-Skarlett.docx'; d.save(out); print('ok', out)

if __name__ == '__main__':
    build_equipo(); build_skarlett()
