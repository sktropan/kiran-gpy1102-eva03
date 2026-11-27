"""Arma el informe de cierre del equipo (equipo/) y la parte de Skarlett (skarlett/).
Regla del backlog: no se inventan cifras. Solo se escriben las informadas al 19-oct-2026 (Eva 2)
y valores planificados del tablero. Lo demás va como [PENDIENTE EQ-0X] o [POR CONFIRMAR · nombre].
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _docx_kiran import Doc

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
    d.para('Es un **borrador de trabajo al 27 de noviembre de 2026**. Tres reglas lo ordenan:')
    d.bullets([
        '**Cifras.** Solo se escriben como dato las cifras ya informadas al corte del 19 de octubre de 2026 en la Evaluación 2 y los valores planificados del tablero de KPI. Todo lo posterior depende de las decisiones del equipo y aparece así: [PENDIENTE EQ-01], [PENDIENTE EQ-02], [PENDIENTE EQ-03] o [PENDIENTE EQ-04].',
        '**Datos individuales.** Cuando falta un dato que tiene que confirmar una persona, y no una decisión del equipo, aparece como [POR CONFIRMAR · nombre].',
        '**Textos en primera persona.** Los recuadros de lecciones y las respuestas de Nicolás, Ari y Skarlett son [BORRADOR] armados con lo documentado en las evaluaciones 1 y 2. Cada persona los revisa, corrige y los dice con sus palabras. No describen hechos que no estén en los informes.' if equipo else
        '**Textos en primera persona.** El recuadro y las respuestas de Skarlett son [BORRADOR] armados con lo documentado en las evaluaciones 1 y 2. Skarlett los revisa, corrige y los dice con sus palabras.',
    ])

def s_estado_piezas(d):
    d.h2('Piezas del backlog y estado')
    rows = [
        ['E03-EQ-01 a 04', 'Equipo', 'Decisiones de corte, cifras, C-05 y formato', 'Sección 1', 'Pendiente (opciones escritas)'],
        ['E03-L1-01', 'Nicolás', 'Ficha de inventario, tickets y datos', '2.1', 'Borrador para revisión'],
        ['E03-L1-02', 'Ari', 'Ficha de infraestructura, accesos y despliegue', '2.2', 'Borrador para revisión'],
        ['E03-L1-03', 'Skarlett', 'Ficha de impacto, capacitación y traspaso', '2.3', 'Borrador para revisión'],
        ['E03-L1-04', 'Giannina', 'Mapa de integración (lámina 1)', '2.4 y lámina 1', 'Hecho por Giannina (25-nov)'],
        ['E03-L2-01', 'Ari', 'Cierre financiero', '3.2', 'Al 19 oct listo; cierre pendiente'],
        ['E03-L2-02', 'Nicolás', 'Sprints, integridad de kits y C-05 técnico', '3.3', 'Pendiente de cifras (Trello)'],
        ['E03-L2-03', 'Skarlett', 'Calidad y sincronización tablero-Excel', '3.4', 'Al 19 oct listo; cierre pendiente'],
        ['E03-L2-04', 'Giannina', 'Hitos, puntajes y registro de cambios', '3.5', 'Al 19 oct listo; cierre pendiente'],
        ['E03-L2-05', 'Skarlett', 'Infografía de cierre (lámina 2)', '3.6 y lámina 2', 'Diseñada con marcadores'],
        ['E03-L2-06', 'Nicolás', 'Contraste de alcance', '3.7', 'Borrador para revisión'],
        ['E03-L2-07', 'Ari', 'Lectura del techo para dirección', '3.8', 'Borrador para revisión'],
        ['E03-L3-01', 'Skarlett (facilita)', 'Retrospectiva del equipo', '4.1', 'Guía y plantilla listas; falta la sesión'],
        ['E03-L3-02', 'Giannina', 'Estructura de la lámina 3', '4.2 y lámina 3', 'Hecha por Giannina; columnas en borrador'],
        ['E03-L3-03 a 06', 'Cada integrante', 'Recuadros de lecciones', '4.3', 'Giannina listo; otros tres en borrador'],
        ['E03-DEF-01', 'Giannina', 'Guion de apertura', '5.1', 'Hecho por Giannina; ajustar tras EQ'],
        ['E03-DEF-02 a 05', 'Cada integrante', 'Respuestas a las cuatro preguntas', '5.2 a 5.5', 'Giannina listo; otros tres en borrador'],
        ['E03-DEF-06', 'Equipo', 'Ensayo con preguntas cruzadas', '5.6', 'Pendiente (plan listo)'],
        ['E03-PRE-01 a 05', 'Varios', 'Diseño, revisión y paquete para la sala', '6', 'Láminas compuestas; revisión pendiente'],
    ]
    d.table(['Ítem', 'Responsable', 'Pieza', 'Dónde está', 'Estado al 27-nov'], rows,
            'Piezas del backlog de la Evaluación 3 y su estado en este borrador.', widths=(2.6, 2.4, 4.6, 2.4, 3.6), size=9)

def s_decisiones(d):
    d.h1('1. Decisiones del equipo (E03-EQ-01 a E03-EQ-04)')
    d.para('Estas cuatro decisiones son de los cuatro y van primero, porque sin ellas no se cierra la lámina 2 ni el balance de la reunión. Aquí quedan escritas las opciones y lo que ya existe en el repositorio, para que el equipo solo tenga que elegir y dejar la razón.')
    d.h2('1.1 E03-EQ-01. Fecha de corte que se presenta como cierre')
    d.para('Al 27 de noviembre de 2026, el hito del 9 de noviembre ya debió ocurrir y el sprint 3 de tickets (11 al 24 de noviembre) ya terminó. El primer informe de impacto (4 de diciembre) y el cierre (9 de diciembre) todavía no llegan.')
    d.table(['Opción', 'Qué se informa como cumplido', 'Qué queda como compromiso'], [
        ['A. Último hito cumplido (9 nov)', '19 oct y 9 nov, con sus cifras reales', '4 dic y 9 dic'],
        ['B. Cierre planificado (9 dic)', 'Los cuatro hitos, si la reunión es después del 9 dic', 'Nada, salvo C-05 si se difiere'],
        ['C. Otra fecha que el equipo sostenga', 'Según la fecha', 'Según la fecha'],
    ], 'Opciones de fecha de corte.', widths=(5, 6, 5))
    d.para('Lo que hay hoy en el repositorio: las láminas y el guion de Giannina están escritos con la opción B (cierre del 9 de diciembre, cuatro hitos en fecha). Si la reunión ocurre antes del 9 de diciembre, esa redacción debe ajustarse. Decisión: [PENDIENTE EQ-01].')
    d.h2('1.2 E03-EQ-02. Cómo se completan las cifras posteriores al 19 de octubre')
    d.para('Propuesta de regla para que el equipo la apruebe o la cambie:')
    d.bullets([
        'El Excel `Tablero-KPI-Kiran.xlsx` es la fuente única. Una cifra que no está en el Excel no va a la lámina 2.',
        'Cada responsable carga su columna «Real al corte» con su fuente: Ari el gasto (Excel financiero y consola de nube), Nicolás sprints, integridad y reapertura (Trello), Giannina avance, hitos y puntaje (Project Libre y acta de contraparte) y Skarlett los defectos (registro de defectos del repositorio).',
        'Lo informado al 19 de octubre no se modifica. Si un valor posterior se aleja del plan, se escribe la causa en la columna «Causa escrita».',
        'Antes de pasar una cifra a la lámina, Skarlett la cruza con Trello y Project Libre (sección 3.4). Si no coinciden, no se publica hasta resolverlo.',
    ])
    d.para('En el borrador de Giannina las cifras de cierre son iguales a los valores planificados (avance 100 %, gasto US$ 18.810). Esa lectura es válida solo si el equipo la confirma con el registro real. Decisión: [PENDIENTE EQ-02].')
    d.h2('1.3 E03-EQ-03. Estado de C-05 y del techo')
    d.para('Al corte de la Evaluación 2, el canal de asistencia (C-05) tenía un techo solicitado de US$ 21.040, pendiente de autorización. El techo aprobado es US$ 20.700. El canal no se construye sin autorización, va después de la priorización visual (C-06) y no reemplaza al soporte humano.')
    d.table(['Si C-05 se…', 'Efecto en el techo', 'Qué dicen las láminas'], [
        ['Aprueba', 'Se mantiene US$ 20.700 con contingencia y acta, o se autoriza US$ 21.040', 'Qué entra en la ventana: fase 1, depósito mínimo, corpus de preguntas frecuentes'],
        ['Rechaza', 'Se mantiene US$ 20.700', 'Que no se construyó y por qué'],
        ['Difiere', 'Se mantiene US$ 20.700', 'Que queda para una segunda fase, sin gasto en el piloto'],
    ], 'Opciones para C-05.', widths=(3, 6.5, 6.5))
    d.para('El borrador de Giannina lo da como diferido a una segunda fase. Decisión: [PENDIENTE EQ-03].')
    d.h2('1.4 E03-EQ-04. Formato de las láminas')
    d.para('Propuesta: formato digital, con las láminas HTML del equipo (mismo sistema visual de la Evaluación 2) exportadas a PDF y PNG para proyectarlas o imprimirlas. Ya están armadas así en `equipo/laminas/`. Si el equipo prefiere PowerPoint, Canva o un formato analógico, se traspasa el contenido. Decisión: [PENDIENTE EQ-04].')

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
            ['Ambientes', 'Ambiente de pruebas y ambiente en la nube donde opera el piloto. Detalle de proveedor y nombres [POR CONFIRMAR · Ari].'],
            ['Despliegue', 'Cada incremento se despliega solo si cumple la Definition of Done y pasa las pruebas de calidad.'],
            ['Accesos', 'Roles de acceso por perfil (dirección, soporte local, técnico, equipo). Datos mínimos del hogar.'],
            ['Control de consumo', 'Registro quincenal del gasto en el Excel financiero y lectura de la consola de nube. Tope de API de US$ 120 al mes.'],
            ['Regla de detención', 'Si la desviación supera el 10 %, se detiene el gasto no comprometido.'],
            ['Fuera de la ventana', 'GPU dedicado, lago de datos empresarial y hospedaje de un modelo propio.'],
        ], 'Infraestructura del piloto y su lugar en la organización.', widths=(4, 12))
    d.h2(('2.3 ' if not only_sk else '1.1 ') + 'E03-L1-03. Ficha de impacto, capacitación y traspaso a la operación (Skarlett Tropan) [BORRADOR]')
    d.para('Este tramo es el puente entre el piloto y la operación diaria del soporte local. Responde tres cosas: qué se informa a quienes financian, cómo aprende a usar Kiran quien se queda con él y dónde termina el proyecto.')
    d.para('**Reporte de impacto.** El informe se arma con los datos validados de Kiran: kits por estado, tickets abiertos y cerrados, y tiempos de atención. Lo elabora el equipo con sus propios medios, porque el servicio externo de pago (C-03) se rechazó. El primer informe de impacto está comprometido para el 4 de diciembre de 2026 [PENDIENTE EQ-01]. Lo que les importa a inversores y donantes es que la cifra del informe calce con la operación real.')
    d.table(['Quién recibe', 'Qué recibe', 'Para qué lo usa'], [
        ['Dirección de la empresa social', 'Indicadores de estado del inventario y de los tickets en cada hito', 'Decidir dónde intervenir y aprobar o no cambios como C-05'],
        ['Inversores y donantes (vía dirección)', 'Informe de impacto mensual exportable', 'Confiar en que la cifra reportada se sostiene en la operación'],
        ['Soporte local', 'Tablero con la cola priorizada (C-06) y los tickets', 'Atender primero lo que está caído'],
        ['Técnico local', 'Kit, estado y ticket asignado', 'Registrar el estado y el cierre en terreno'],
    ], 'Quién recibe la información de impacto.', widths=(4.2, 6, 5.8))
    d.para('**Capacitación.** Tiene tres piezas, que se ven en la lámina 1:')
    d.bullets([
        '**Material.** Una guía breve para el soporte local: cómo leer el tablero, cómo abrir, asignar y cerrar un ticket, y qué hacer si no hay señal.',
        '**Taller.** Uso del tablero y de los tickets en la comunidad. En la Evaluación 2 se dejó la primera sesión el 19 de noviembre y se propuso mover las otras dos al 2 y 3 de diciembre por la carga del técnico local (144,7 % en ese corte). Sesiones realizadas y asistencia: [POR CONFIRMAR · Skarlett] [PENDIENTE EQ-01].',
        '**Traspaso operativo.** La empresa social queda a cargo de Kiran: usuarios y roles entregados, guía entregada, tablero y tickets en uso por el soporte local, y responsable de sacar el informe mensual.',
    ])
    d.para('**Frontera entre proyecto y operación.** El proyecto termina con el traspaso operativo, comprometido entre el 5 y el 9 de diciembre de 2026. Desde que el técnico atiende tickets todos los días con Kiran, eso es operación de la empresa social y ya no es trabajo del equipo. Nuevas funciones después de esa fecha (por ejemplo, el canal de asistencia si se difiere) se tratan como una nueva solicitud.')
    d.table(['Criterio de traspaso', 'Evidencia', 'Estado'], [
        ['Soporte local usa el tablero y la cola', 'Tickets atendidos desde Kiran', '[PENDIENTE EQ-01]'],
        ['Guía breve entregada', 'Documento entregado a la empresa social', '[POR CONFIRMAR · Skarlett]'],
        ['Taller realizado', 'Registro de sesiones', '[POR CONFIRMAR · Skarlett]'],
        ['Informe de impacto con datos reales', 'Primer informe del 4 de diciembre', '[PENDIENTE EQ-01]'],
        ['Accesos traspasados', 'Roles asignados a la empresa social', '[POR CONFIRMAR · Ari]'],
    ], 'Lista de verificación del traspaso.', widths=(5.5, 6, 4.5))
    if not only_sk:
        d.h2('2.4 E03-L1-04. Mapa de integración (Giannina Guerrero)')
        d.figure(EXP / 'Lamina-1-Integracion.png', 'Lámina 1. Integración de Kiran en la operación de la empresa social (Giannina Guerrero).')
        d.para('La lámina se lee de arriba abajo. Arriba, el control del proyecto (Project Libre, Trello, Excel financiero y registro de cambios). Debajo, el terreno. Al centro, la franja ámbar de Kiran: inventario, tablero, tickets e impacto. Más abajo, la organización que decide y recibe. A la derecha, la frontera: capacitación y traspaso, y después la operación. El contenido es de Giannina y no se modificó. Solo se agregó al pie el marcador [PENDIENTE EQ-01] porque los hitos posteriores al 19 de octubre aparecen como cumplidos.')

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
            ['Gasto ejecutado', 'US$ 10.346', 'US$ 18.810', '[PENDIENTE EQ-02]'],
            ['Base del plan', 'US$ 18.810', 'US$ 18.810', '—'],
            ['Techo vigente', 'US$ 20.700', 'US$ 20.700', '[PENDIENTE EQ-03]'],
            ['Desviación frente al techo', '0 %', '≤ 10 %', '[PENDIENTE EQ-02]'],
            ['Contingencia usada', 'US$ 0 de US$ 1.890', 'Sin uso salvo acta', '[PENDIENTE EQ-02]'],
            ['Consumo de API y nube', 'US$ 0 (tope US$ 120)', 'Depende de C-05', '[PENDIENTE EQ-03]'],
        ], 'Cierre financiero. Gasto planificado por corte: US$ 14.672 al 9 nov y US$ 18.434 al 4 dic.', widths=(4.5, 3.8, 3.8, 3.9))
        d.para('Si la desviación supera el 10 %, se anota la acción ya definida: detener el gasto no comprometido.')
        d.h2('3.3 E03-L2-02. Sprints, integridad de kits y estado técnico de C-05 (Nicolás Barra)')
        d.table(['Indicador', 'Meta', 'Valor al corte de cierre', 'Fuente'], [
            ['Cumplimiento de sprint', '≥ 80 % de historias comprometidas', '[PENDIENTE EQ-02]', 'Trello'],
            ['Integridad de estados de kit', 'Hogar, responsable y estado coherente', '[PENDIENTE EQ-02]', 'Inventario Kiran'],
            ['Tasa de reapertura', '< 20 %', '[PENDIENTE EQ-02]', 'Trello'],
            ['Estado técnico de C-05', 'Según la decisión del equipo', '[PENDIENTE EQ-03]', 'Registro de cambios'],
        ], 'Cifras de desarrollo que entrega Nicolás.', widths=(4.2, 4.8, 4, 3))
        d.para('Párrafo de C-05 para la lámina y la reunión, según lo que se decida: el canal no se da por construido si no está autorizado. El lago de datos completo no entra en la ventana porque excede la EDT del piloto y el techo [PENDIENTE EQ-03].')
    d.h2(('3.4 ' if not only_sk else '2.1 ') + 'E03-L2-03. Cifras de calidad y sincronización del tablero con Excel (Skarlett Tropan)')
    d.para('La lectura de calidad junta tres cosas: los defectos del periodo, la aceptación de cada hito por la contraparte y la coherencia entre las herramientas. Una cifra de calidad solo es confiable si Trello, Project Libre y el Excel dicen lo mismo sobre el mismo corte.')
    d.table(['Corte', 'Defectos por 1.000 líneas (meta ≤ 5)', 'Bloqueantes abiertos (meta 0)', 'Puntaje del hito (meta ≥ 4)', 'Semáforo'], [
        ['19 oct · inventario', '3 (menores, corregidos)', '0', '4 / 5', 'Verde'],
        ['9 nov · tablero', '[PENDIENTE EQ-02]', '[PENDIENTE EQ-02]', '[PENDIENTE EQ-02]', 'Sin registro'],
        ['4 dic · tickets e informe', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', 'Sin registro'],
        ['9 dic · cierre', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-01]', 'Sin registro'],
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
    d.para('Estado de la sincronización al corte de cierre: [PENDIENTE EQ-01] [PENDIENTE EQ-02].')
    if not only_sk:
        d.h2('3.5 E03-L2-04. Hitos, puntajes de contraparte y registro de cambios (Giannina Guerrero)')
        d.table(['Hito', 'Fecha', 'Avance plan', 'Estado', 'Puntaje'], [
            ['Inventario validado', '19 oct 2026', '54,9 %', 'Cumplido', '4 / 5'],
            ['Tablero operativo', '9 nov 2026', '78,2 %', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-02]'],
            ['Tickets, pruebas y primer informe', '4 dic 2026', '97,7 %', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-02]'],
            ['Cierre y traspaso', '5 al 9 dic 2026', '100 %', '[PENDIENTE EQ-01]', '[PENDIENTE EQ-02]'],
        ], 'Hitos del piloto. Atraso de hasta 3 días hábiles aceptable si la causa queda registrada.', widths=(4.6, 2.8, 2.2, 3.4, 3), size=9)
        d.table(['Solicitud', 'Qué se pidió', 'Decisión registrada (Eva 2)'], [
            ['C-01', 'Prioridad y fotografía en cada ticket', 'Fotografía (C-01a) cerrada. Prioridad y nota de texto (C-01b) aprobada si reemplaza una historia.'],
            ['C-02', 'Segundo punto de acopio', 'Sin implementación en la ventana del piloto.'],
            ['C-03', 'Servicio externo de pago para el informe de impacto', 'Rechazado. El informe lo hace el equipo.'],
            ['C-04', 'Regla de capacidad ante bloqueos', 'Vigente: bloqueo de más de 5 días se resuelve o se reasigna.'],
            ['C-05', 'Canal de asistencia con preguntas frecuentes', 'Abierto, condicionado a C-06 y a financiamiento. Techo solicitado US$ 21.040. Estado final [PENDIENTE EQ-03].'],
            ['C-06', 'Priorización visual en el tablero', 'Aprobada con condición, sin mover el 9 de noviembre.'],
        ], 'Registro de cambios C-01 a C-06.', widths=(1.8, 5.2, 9), size=9)
    d.h2(('3.6 ' if not only_sk else '2.2 ') + 'E03-L2-05. Infografía de cierre, lámina 2 (Skarlett Tropan)')
    d.figure(EXP / 'Lamina-2-Cifras-de-cierre.png', 'Lámina 2. Cifras de cierre con lo medido al 19 de octubre y los marcadores pendientes.')
    d.para('La lámina se lee en tres franjas. Arriba, los cuatro hitos con lo esperado (avance y gasto planificado) y lo logrado; solo el del 19 de octubre tiene valor real. Al medio, las cuatro cifras clave con su lectura: avance, gasto frente al techo, contingencia y API, y calidad. Abajo, el estado de los seis cambios y tres áreas de éxito. El recuadro navy del balance se escribe cuando el equipo resuelva EQ-01 a EQ-03. Cuando lleguen las cifras, se reemplaza cada marcador ámbar por su valor, sin cambiar el diseño.')
    d.para('**Áreas de éxito que ya se pueden sostener con datos:** los cambios se evaluaron antes de construir, el gasto acompañó al avance (55 % de gasto con 54,9 % de avance) y la calidad quedó bajo el umbral (3 por 1.000 líneas, sin bloqueantes).')
    if not only_sk:
        d.h2('3.7 E03-L2-06. Contraste de alcance (Nicolás Barra) [BORRADOR]')
        d.quote('En la Evaluación 1 comprometimos inventario, tablero, tickets y primer informe de impacto, con soporte principalmente humano. El registro de cambios dejó dentro, con condiciones, la prioridad y nota en el ticket (C-01b), la regla de capacidad (C-04) y la priorización visual (C-06). Dejó fuera la fotografía en el ticket, el segundo punto de acopio y el servicio externo para el informe. El canal de asistencia (C-05) quedó [PENDIENTE EQ-03]. La aplicación ciudadana, el monitoreo de flota con IA y el lago de datos completo siguen fuera de la ventana.')
        d.h2('3.8 E03-L2-07. Lectura del techo, la contingencia y C-05 para dirección (Ari Araya) [BORRADOR]')
        d.quote('El techo aprobado es US$ 20.700, con una base de US$ 18.810 y una contingencia de US$ 1.890, el 10 % de la base. Al 19 de octubre el gasto iba en US$ 10.346, con 0 % de desviación y sin usar la contingencia. La regla es detener el gasto no comprometido si la desviación pasa del 10 %. El canal de asistencia pedía subir el techo a US$ 21.040; lo que decidió la dirección es [PENDIENTE EQ-03]. No declaramos un ahorro fijo en dólares: primero se mide una línea base de consultas y después se compara con el gasto real de nube. Distinguimos la puesta en marcha, que cierra con el proyecto, del gasto recurrente de operación, que pasa a la empresa social.')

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
    d.para('La retrospectiva dura cerca de 45 minutos, con los cuatro, por videollamada o en sala. Usa la técnica de la estrella de mar que propone el material del curso, porque separa lo que conviene repetir de lo que conviene cambiar. Fecha y modalidad: [POR CONFIRMAR · equipo].')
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
    d.para('**Plantilla de resultados (la completan los cuatro en la sesión):**')
    d.table(['Brazo de la estrella', 'Notas acordadas'], [
        ['Seguir haciendo', ''], ['Hacer más', ''], ['Hacer menos', ''], ['Dejar de hacer', ''], ['Empezar a hacer', ''],
    ], 'Registro de la estrella de mar.', widths=(4, 12))
    d.table(['Procedimiento a mejorar', 'Acción en el próximo proyecto', 'Quién la impulsa'], [['', '', ''], ['', '', ''], ['', '', '']],
            'Plan de acción acordado.', widths=(5, 7, 4))
    d.table(['Integrante', 'Idea para su recuadro'], [[t[0], ''] for t in TEAM], 'Idea de cada integrante al salir de la retrospectiva.', widths=(4, 12))
    d.para('**Borrador de partida para la lámina 3** (se muestra en las columnas y se valida en la sesión):')
    d.bullets([
        '**Fortalezas.** Registro de cambios antes de construir. Reglas de control con umbral y acción. Gasto conforme al avance al 19 de octubre.',
        '**Debilidades.** Carga por rol medida tarde. Una cifra con dos rótulos (contingencia 12 % y 10 %). Primer hito aceptado justo en el mínimo.',
        '**Procedimientos a mejorar.** Matriz de carga junto a la línea base. Sincronización de Trello, Project Libre y Excel como paso fijo del sprint. Ficha de cambio desde la primera conversación.',
    ])
    if not only_sk:
        d.h2('4.2 E03-L3-02. Estructura de la lámina 3 (Giannina Guerrero)')
        d.figure(EXP / 'Lamina-3-Lecciones.png', 'Lámina 3. Resultados y lecciones del equipo, con las columnas y los recuadros en borrador.')
        d.para('La estructura es de Giannina y no se modificó: arriba, los resultados del proceso de gestión; al centro, fortalezas, debilidades y procedimientos a mejorar; a la derecha, un recuadro por integrante. Se completaron los espacios en blanco con los borradores marcados y se agregaron marcadores en los tres resultados, que usan cifras posteriores al 19 de octubre.')
    d.h2(('4.3 ' if not only_sk else '3.2 ') + ('Recuadros de lecciones (E03-L3-03 a E03-L3-06)' if not only_sk else 'E03-L3-05. Recuadro de lecciones de Skarlett Tropan [BORRADOR]'))
    if not only_sk:
        d.quote('Dirigir y construir el tablero al mismo tiempo me dejó sobre mi capacidad en esa fase. En el próximo proyecto separo desde la línea base las horas de dirección y las de desarrollo, y reviso la carga por rol antes de aceptar un cambio.', 'Giannina Guerrero (texto suyo).')
        d.quote('Sostuve el inventario con 115,4 % de carga sin mover la ruta crítica, pero lo vimos cuando ya estaba encima. En el próximo proyecto estimo cada cambio técnico, como C-05, antes de que entre al backlog y reviso la carga del sprint antes de comprometer historias.', 'Nicolás Barra [BORRADOR].')
    d.quote('Medir la calidad con un umbral fijo, 5 defectos por 1.000 líneas y cero bloqueantes, nos dejó cerrar el primer corte con evidencia y no con opinión. En el próximo proyecto dejo la sincronización de Trello con el Excel como paso fijo de cada sprint y saco el informe de impacto de esa misma fuente.', 'Skarlett Tropan [BORRADOR].')
    if not only_sk:
        d.quote('Registrar el gasto cada quincena y tener escrita la regla de detener el gasto no comprometido sobre 10 % nos dejó en 0 % de desviación al 19 de octubre. En el próximo proyecto fijo el tope de API y la lectura de consumo antes de habilitar cualquier servicio de nube.', 'Ari Araya [BORRADOR].')
    d.para('Cada recuadro se ajusta después de la retrospectiva. La idea aplicable a un proyecto futuro va en la segunda frase.')

Q = ['¿Cómo se integrará el software en la organización y cómo se relacionan sus componentes y procesos con el resto de los servicios o flujos?',
     '¿Cuáles son las lecciones aprendidas y las áreas de mejora del equipo, y qué procedimientos podrían mejorarse?',
     'A partir de los datos y métricas clave, ¿cuál es el balance de cierre y cuáles son las áreas de éxito?',
     '¿Cuál fue su contribución al trabajo colectivo y qué aprendizajes destaca del proceso de gestión?']

Q3_COMUN = 'Al 19 de octubre, el avance era 54,9 %, igual al plan; el gasto, US$ 10.346, el 55 % de la base, con 0 % de desviación; el hito de inventario se aceptó con 4 de 5, y la calidad quedó en 3 defectos por 1.000 líneas, sin bloqueantes. El balance al corte de cierre es [PENDIENTE EQ-01 · EQ-02 · EQ-03].'

ANS = {
 'Skarlett Tropan': [
  'Kiran se integra donde ya pasaba el trabajo: en terreno, en el soporte local y en la dirección. Mi tramo es el último de la cadena. Los estados validados del inventario y los tickets cerrados alimentan el informe de impacto, que llega a inversores y donantes a través de la dirección. Después viene la capacitación, con guía, taller y traspaso, para que el soporte local se quede con el tablero y los tickets. **Ejemplo.** Un kit pasa a falla, se abre el ticket, el técnico lo cierra y el kit vuelve a activo; esa cifra de kits activos es la que se reporta. Cuando el técnico atiende tickets todos los días con Kiran, eso ya es operación y no proyecto.',
  'Lo que mejor funcionó fue evaluar cada cambio antes de construir y tener reglas con umbral y acción. Lo que más hay que mejorar es medir la carga por rol desde la línea base: Giannina llegó a 133,3 %, Nicolás a 115,4 % y el técnico local a 144,7 % en su fase. Desde calidad, el procedimiento que yo mejoraría es la sincronización: que Trello, Project Libre y el Excel se crucen como paso fijo al cerrar cada sprint, con responsable y fecha, y que haya una sola fuente para cada cifra. Lo aprendimos con la contingencia, que figuró como 12 % y era 10 %. Ajustar con lo que salga de la retrospectiva [PENDIENTE retrospectiva E03-L3-01].',
  Q3_COMUN + ' Las áreas de éxito que ya se sostienen con datos son tres: cambios evaluados antes de construir, gasto al ritmo del avance y calidad bajo el umbral. **Cómo leo la lámina 2.** Arriba lo esperado frente a lo logrado por hito, al medio las cuatro cifras clave y abajo el estado de los cambios. Cada cifra lleva su lectura, para que la dirección no tenga que abrir el Excel.',
  'Mi rol fue calidad e impacto: pruebas, densidad de defectos, informe de impacto y traspaso. En la Evaluación 2 presenté los hitos y el método de control de cambios, y medí los defectos del primer corte. En esta evaluación armé la infografía de cierre, la ficha de impacto y traspaso, y facilité la retrospectiva. En la Evaluación 2 también se me propuso definir el contenido de los indicadores de estado para bajar la carga de Giannina [POR CONFIRMAR · Skarlett]. Lo que más aprendí es que una cifra sin fuente no sirve para decidir; por eso insistí en que el Excel fuera la fuente única de la lámina 2.',
 ],
 'Nicolás Barra': [
  'Kiran parte en terreno. El técnico registra el estado de cada kit y, si no hay señal, carga por lotes. Ese registro alimenta el inventario, donde cada kit tiene hogar, responsable y estado. Del inventario salen el tablero y los tickets, y de los tickets cerrados sale el dato del informe de impacto. **Ejemplo.** Un kit en falla abre un ticket con prioridad y nota de texto (C-01b), el soporte local lo ve en la cola (C-06) y se lo asigna al técnico. Lo que no entra es una aplicación para cada familia ni el segundo punto de acopio.',
  'Medimos tarde la carga por rol. Yo llegué a 115,4 % en la fase de inventario; se absorbió sin mover la ruta crítica, pero con poco margen. El procedimiento que mejoraría es estimar cada cambio técnico antes de que entre al backlog, como hicimos con C-05, y revisar la carga del sprint antes de comprometer historias. También dejaría fijo el respaldo de Trello en cada corte.',
  Q3_COMUN + ' Desde backend aporto el cumplimiento de sprint (meta 80 %), la integridad de estados de kit y la tasa de reapertura (meta bajo 20 %) [PENDIENTE EQ-02]. El estado técnico de C-05 depende de la decisión del equipo [PENDIENTE EQ-03].',
  'Mi rol fue backend e inventario: el modelo de kits y hogares, el flujo de tickets y las integraciones. Llevé la parte técnica de C-01b y, con Ari, la evaluación técnica de C-05 y del depósito mínimo de información. Aprendí que el control de cambios protege al que construye: sin una ficha previa, un pedido como el lago de datos completo habría entrado al backlog sin capacidad [POR CONFIRMAR · Nicolás].',
 ],
 'Ari Araya': [
  'La infraestructura es la base de la lámina 1. Ambientes, despliegue y roles de acceso sostienen inventario, tablero, tickets e impacto. El consumo de nube se controla cada quincena en el Excel financiero, que conversa con Project Libre y Trello en cada hito. **Ejemplo.** Antes de habilitar un servicio, como el del canal de asistencia, se fija el tope de API (US$ 120) y se revisa la consola. Fuera de la ventana quedan el GPU dedicado, el lago de datos empresarial y un modelo propio.',
  'Lo que funcionó fue registrar el gasto cada quincena y tener la regla de detención sobre 10 % escrita antes de necesitarla. Lo que mejoraría es revisar la carga por rol junto con la línea base y validar los montos entre documentos antes de cada entrega, para no repetir lo del rótulo de la contingencia (12 % en lugar de 10 %).',
  Q3_COMUN + ' La contingencia de US$ 1.890 estaba sin uso y la API en US$ 0. El efecto de C-05 en el techo (US$ 20.700 o US$ 21.040) es [PENDIENTE EQ-03]. Las cifras financieras de cierre son [PENDIENTE EQ-02].',
  'Mi rol fue infraestructura y nube: ambientes, accesos, despliegue y control del gasto. Llevé el Excel financiero, los topes de API y la lectura de consumo, y la estimación del costo variable de C-05 (US$ 200 a 340, estimación interna). En la Evaluación 2 se propuso que tomara la infraestructura del canal, el ambiente de pruebas y los despliegues desde el 20 de octubre [POR CONFIRMAR · Ari]. Aprendí que un beneficio sin forma de medirlo no sirve para decidir; por eso no declaramos un ahorro fijo en dólares.',
 ],
}

def s_reunion(d, only_sk=False):
    if not only_sk:
        d.h1('5. Reunión de cierre con las partes interesadas')
        d.h2('5.1 E03-DEF-01. Guion de la reunión')
        d.para('El guion de apertura completo es de Giannina (`giannina/Guion-apertura-y-respuestas-Giannina.docx`). Aquí va el orden propuesto para toda la reunión. Los tiempos son una propuesta; el tiempo por equipo no está informado [POR CONFIRMAR · equipo].')
        d.table(['Momento', 'Quién', 'Lámina', 'Tiempo', 'Pase'], [
            ['Apertura y recorrido del piloto', 'Giannina', '—', '1:00', '«Así se conecta Kiran con la organización.»'],
            ['Lectura de la integración', 'Giannina', '1', '1:30', '«Skarlett les muestra con qué cifras cerramos.»'],
            ['Cifras de cierre y calidad', 'Skarlett', '2', '1:30', '«Ari les explica qué significa esto para el techo.»'],
            ['Gasto, techo y C-05', 'Ari', '2', '1:00', '«Nicolás les cuenta qué entró y qué no.»'],
            ['Sprints y contraste de alcance', 'Nicolás', '2', '1:00', '«Ahora, lo que aprendimos.»'],
            ['Lecciones del equipo', 'Los cuatro', '3', '2:00', 'Cada uno lee su recuadro.'],
            ['Preguntas', 'Los cuatro', '1 a 3', 'Resto', '—'],
        ], 'Orden propuesto de la reunión.', widths=(4.4, 2.2, 1.5, 1.5, 6.4), size=9)
        d.para('**Ajustes que necesita el guion de Giannina después de EQ-01 a EQ-03.** Su texto da el piloto por cerrado el 9 de diciembre de 2026, con cuatro hitos en fecha, avance de 100 %, gasto igual a la base (US$ 18.810), contingencia sin uso y C-05 diferido. Si el equipo elige otra fecha o el registro real difiere del plan, hay que ajustar las secciones 2.2, 3.3 y las preguntas de seguimiento de su guion [PENDIENTE EQ-01 · EQ-02 · EQ-03].')
        d.h2('5.2 E03-DEF-02. Respuestas de Giannina Guerrero')
        d.para('Están completas en su documento, sección 3. En resumen: (1) Kiran se integra en el trabajo en terreno, las decisiones de la dirección y la gestión del proyecto; (2) la lección principal es planificar la capacidad por rol desde la línea base, con una sola fuente por cifra y registro de cambios desde el primer pedido; (3) el balance que propone es el cierre conforme a la línea base [PENDIENTE EQ-01 · EQ-02]; (4) su aporte fue alcance, tablero, control de cambios y relación con la dirección.')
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
        d.para('Un ensayo completo con las tres láminas a la vista. Cada persona responde al menos una pregunta fuera de su tramo. Fecha del ensayo: [POR CONFIRMAR · equipo].')
        d.table(['Pregunta cruzada', 'Responde', 'Fuera de su tramo porque'], [
            ['¿Qué pasa si no hay señal en terreno?', 'Ari', 'Es del flujo de inventario (Nicolás)'],
            ['¿Por qué la contingencia es 10 % y no 12 %?', 'Nicolás', 'Es del cierre financiero (Ari)'],
            ['¿Qué significa 3 defectos por cada 1.000 líneas?', 'Giannina', 'Es de calidad (Skarlett)'],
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
        ['E03-PRE-01', 'Tres láminas en `equipo/laminas/index.html`, exportadas a PDF y PNG', 'Giannina y Skarlett', 'Compuestas; formato [PENDIENTE EQ-04]'],
        ['E03-PRE-02', 'Revisión conjunta: un comentario o visto bueno de cada uno', 'Los cuatro', 'Pendiente'],
        ['E03-PRE-03', 'Paquete para la sala: láminas, guion, respuestas, Excel de KPI y respaldos', 'Equipo (Giannina confirma)', 'Pendiente'],
        ['E03-PRE-04', 'Respaldo del Excel financiero y de nube al corte', 'Ari', '[PENDIENTE EQ-01]'],
        ['E03-PRE-05', 'Respaldo de Trello al corte (https://trello.com/b/tpq4wSRh/kiran)', 'Nicolás', '[PENDIENTE EQ-01]'],
    ], 'Lista del paquete para la Sala de Proyectos. Los PDF oficiales de Contexto/ no se suben al repositorio.', widths=(2.4, 7.4, 3.2, 3))

def s_anexo(d, only_sk=False):
    d.h1('Anexo. Marcadores pendientes' if not only_sk else 'Anexo. Marcadores pendientes en esta parte')
    rows = [
        ['[PENDIENTE EQ-01]', 'Fecha de corte del cierre', 'Estado de los hitos del 9 nov, 4 dic y 9 dic; primer informe de impacto; traspaso; respaldos'],
        ['[PENDIENTE EQ-02]', 'Regla para cifras posteriores al 19 oct', 'Avance, gasto, desviación, contingencia, puntajes, defectos, sprints, integridad, reapertura'],
        ['[PENDIENTE EQ-03]', 'Estado de C-05 y techo', 'Techo vigente, consumo de API, párrafo técnico de C-05, contraste de alcance'],
        ['[PENDIENTE EQ-04]', 'Formato de las láminas', 'Paquete para la sala'],
        ['[POR CONFIRMAR · nombre]', 'Dato que confirma una persona', 'Taller y guía (Skarlett), ambientes y accesos (Ari), aportes en Q4'],
        ['[BORRADOR]', 'Texto en primera persona por revisar', 'Recuadros y respuestas de Nicolás, Ari y Skarlett'],
    ]
    d.table(['Marcador', 'Qué falta', 'Dónde aparece'], rows, 'Marcadores que quedan por resolver.', widths=(4, 4.5, 7.5))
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
            'Láminas 1 a 3, cifras de cierre, retrospectiva, guion y respuestas · Borrador al 27-nov-2026', TEAM,
            'Documento del Equipo Kiran · los textos marcados [BORRADOR] los revisa cada integrante')
    s_lectura(d); s_estado_piezas(d); s_decisiones(d); s_l1(d); s_l2(d); s_l3(d); s_reunion(d); s_pre(d); s_anexo(d)
    out = EVA3 / 'equipo/Informe-cierre-Eva3-Kiran.docx'; d.save(out); print('ok', out)

def build_skarlett():
    d = Doc('Kiran · Calidad e impacto · Skarlett Tropan · Evaluación 3')
    d.cover(LOGO, 'CALIDAD E IMPACTO · EVALUACIÓN 3', 'Reunión de cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            'Impacto y traspaso, cifras de calidad, lámina 2, retrospectiva y respuestas · Borrador al 27-nov-2026', TEAM,
            'Parte de Skarlett Tropan · Calidad e impacto')
    s_lectura(d, equipo=False)
    d.h1('1. Lámina 1. Insumo de impacto, capacitación y traspaso'); s_l1(d, True)
    d.h1('2. Lámina 2. Calidad e infografía de cierre'); s_l2(d, True)
    d.h1('3. Lámina 3. Retrospectiva y recuadro'); s_l3(d, True)
    s_reunion(d, True); s_pre(d, True); s_anexo(d, True)
    out = EVA3 / 'skarlett/Insumos-calidad-impacto-Skarlett.docx'; d.save(out); print('ok', out)

if __name__ == '__main__':
    build_equipo(); build_skarlett()
