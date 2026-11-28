"""Piezas individuales de Skarlett Tropan (E03-L3-05, E03-DEF-04, E03-L3-01)
en el mismo formato del guion de Giannina (Times New Roman, portada Kiran).
Los textos en primera persona van como [BORRADOR · Skarlett revisa]."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'final/fuente'))
from _comun import TEAM, Q4, EVA3
from _docx_kiran import Doc

SK = EVA3 / 'skarlett'
LOGO = HERE / 'kiran-isotipo.png'
MARK = '[BORRADOR · Skarlett revisa]'

RECUADRO = (
    'Medir la calidad con un umbral fijo, 5 defectos por 1.000 líneas y cero bloqueantes, '
    'nos dejó cerrar cada corte con evidencia y no con opinión. En el próximo proyecto dejo '
    'la sincronización de Trello con el Excel como paso fijo de cada sprint y saco el informe '
    'de impacto de esa misma fuente.'
)

def recuadro_md():
    (SK / 'Recuadro-leccion-Skarlett.md').write_text(f"""# Recuadro de lección · Skarlett Tropan

E03-L3-05 · Lámina 3 de Kiran · {MARK}

Texto para pegar en el recuadro de Skarlett de la lámina 3 (plantilla de Giannina). Está en primera persona, es breve y deja una idea aplicable a un próximo proyecto.

> {RECUADRO}

**Cómo se usa.** Giannina ya dejó escrito su recuadro. Este texto completa el de Skarlett. Después de revisarlo, se copia a `equipo/laminas/` (lámina 3) y se quita el marcador de borrador.
""", encoding='utf-8')
    print('ok', SK / 'Recuadro-leccion-Skarlett.md')

def tareas_md():
    (SK / 'TAREAS-BACKLOG.md').write_text("""# Tareas de Skarlett en el BACKLOG de la Eva 3

Fuente: `../BACKLOG.md` (commit `04b48bb` / `origin/dev`). Los ítems de equipo (EQ-01 a EQ-04, DEF-06, PRE-02, PRE-03) los resuelven los cuatro. E03-PRE-01 lo co-lideran Giannina y Skarlett.

Cifras de cierre (acuerdo del equipo): corte informado al 9-dic; conformes al plan (78,2 % / US$ 14.672 al 9-nov, 97,7 % / US$ 18.434 al 4-dic, 100 % / US$ 18.810 al 9-dic; SPI y CPI 1,00; desviación 0 %); C-05 diferido a segunda fase.

| Ítem | Qué pide | Estado en nuestro paquete | Qué queda |
| --- | --- | --- | --- |
| E03-L1-03 | Insumo de impacto, capacitación y traspaso a la operación | **Hecho** en `Insumos-calidad-impacto-Skarlett.docx` (sección 1) y en el informe final, §2.6 | Que Skarlett lo revise y que Giannina confirme que su tramo está bien conectado en la lámina 1 |
| E03-L2-03 | Cifras de calidad y sincronización del tablero con Excel | **Hecho** en el informe (§4.4), en los insumos (sección 2) y en la lámina 2 (calidad 3 → 4 → 2 → 1, cero bloqueantes, procedimiento de sincronización) | — |
| E03-L2-05 | Infografía de cierre (lámina 2) | **Hecho** en `../equipo/laminas/index.html` (lámina 2, etiqueta `02 · Cierre`, mismo sistema visual y numeración que las láminas 1 y 3 de Giannina) y en `export/Lamina-2-Cifras-de-cierre.png` | Revisión de Ari, Nicolás y Giannina de su tramo en la infografía |
| E03-L3-01 | Facilitar la retrospectiva del equipo | **Hecho como propuesta:** guía de facilitación (`Guia-retrospectiva-Skarlett.docx`) y resultados simulados en la lámina 3 y el capítulo 5 del informe | Facilitar la sesión y validar o corregir la propuesta |
| E03-L3-05 | Recuadro de lecciones de Skarlett | **Hecho como borrador** en `Recuadro-leccion-Skarlett.md`, en la lámina 3 y en el informe (§5.4) | Que Skarlett lo revise y lo deje con sus palabras |
| E03-DEF-04 | Respuestas a las cuatro preguntas de la defensa | **Hecho como borrador** en `Guion-respuestas-Skarlett.docx`, en el formato del guion de Giannina | Que Skarlett lo revise y pueda decirlo sin leerlo de corrido |
| E03-PRE-01 | Composición visual de las tres láminas (con Giannina) | **Hecho** el encaje visual (01 · Integración, 02 · Cierre, 03 · Lecciones; mismas tipografías, navy, ámbar y K) | Revisión de Nicolás y Ari |

**Ítems de equipo en los que participa**

| Ítem | Estado |
| --- | --- |
| E03-EQ-01 a EQ-04 (fecha, cifras, C-05, formato) | Tomadas: 9-dic, cifras conformes al plan, C-05 diferido, formato mixto |
| E03-DEF-06 Ensayo con preguntas cruzadas | Pendiente (fecha por confirmar) |
| E03-PRE-02 Revisión conjunta de las tres láminas | Parcial (hay autorrevisión; falta la de los cuatro) |
| E03-PRE-03 Paquete para la Sala de Proyectos | Parcial (el paquete está armado; subir al AVA y llevar el kraft es del equipo) |
""", encoding='utf-8')
    print('ok', SK / 'TAREAS-BACKLOG.md')

def guion():
    d = Doc('Kiran · Guion de respuestas · Skarlett Tropan · Evaluación 3')
    d.cover(LOGO, 'GUION DE RESPUESTAS',
            'Reunión de cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            'Respuestas de Skarlett Tropan a las cuatro preguntas de la defensa  ·  ' + MARK,
            [list(t) for t in TEAM],
            'Parte de Skarlett Tropan · Calidad e impacto · cierre al 9-dic-2026 (cifras conformes al plan)')
    d.h1('1. Propósito del documento')
    d.para('Este documento reúne la parte de Skarlett Tropan en la reunión de cierre del proyecto Kiran. Sigue el mismo formato del guion de apertura y respuestas de Giannina Guerrero: cada respuesta abre con la idea central, sigue con el desarrollo y cierra con un ejemplo. Al final de cada una van los datos que conviene tener a mano si piden más detalle.')
    d.para('Las cifras corresponden al cierre del proyecto, el 9 de diciembre de 2026, y son el acuerdo del equipo: conformes al plan, con desviación 0 % y el canal de asistencia diferido a una segunda fase. El texto está en primera persona y lleva el marcador ' + MARK + ', para que Skarlett lo revise y lo diga con sus palabras.')
    d.h2('1.1 Piezas a cargo')
    d.table(['Pieza', 'Contenido', 'Archivo'], [
        ['Lámina 2', 'Infografía de cifras de cierre', 'laminas/index.html (lámina 2) y export/Lamina-2-Cifras-de-cierre.png'],
        ['Retrospectiva', 'Facilitación y guía de la sesión', 'Guia-retrospectiva-Skarlett.docx'],
        ['Recuadro de la lámina 3', 'Lección en primera persona', 'Recuadro-leccion-Skarlett.md y lámina 3'],
        ['Respuestas', 'Cuatro preguntas de la reunión de cierre', 'Este documento, sección 2'],
    ], 'Piezas de la parte de Skarlett Tropan.', widths=(4.2, 5.5, 6.3))

    d.h1('2. Respuestas a las preguntas de la reunión')
    d.para('Cualquier integrante puede recibir cualquiera de las cuatro preguntas. Skarlett lidera de preferencia las lecciones del equipo y la lectura de las métricas de cierre, y también sostiene la integración en su tramo (impacto, capacitación y traspaso) y su aporte individual.')

    d.h2('2.1 ' + Q4[0])
    d.para('**Idea central.** Kiran se integra donde ya pasaba el trabajo: en terreno, en el soporte local y en la dirección. Mi tramo es el último de esa cadena: el informe de impacto, la capacitación y el traspaso, para que el software deje de ser proyecto y pase a ser operación.')
    d.para('En terreno, el técnico registra el estado de cada kit. Ese dato alimenta el inventario, el inventario alimenta el tablero, el tablero ordena los tickets y los tickets cerrados alimentan el informe de impacto. Ese informe lo elabora el equipo, porque el servicio externo se rechazó, y llega a inversores y donantes a través de la dirección. La cifra que se reporta tiene que calzar con el tablero del mismo día: si no calza, no se envía.')
    d.para('Después de entregar el primer informe, el 4 de diciembre, vino la capacitación. Tuvo tres piezas: una guía breve para el soporte local, un taller en la comunidad repartido en tres sesiones (19 de noviembre, 2 y 3 de diciembre, por la carga del técnico) y el traspaso operativo del 9 de diciembre. Ese día los accesos de administración pasaron a la dirección de la empresa social.')
    d.para('**Ejemplo.** Un kit deja de cargar. El técnico lo marca en falla, Kiran abre el ticket, el soporte lo ve en la cola priorizada y el técnico lo cierra. El kit vuelve a activo, y esa cifra de kits activos es la que aparece en el informe. Cuando el técnico atiende tickets todos los días con Kiran, eso ya es operación de la empresa social y deja de ser proyecto.')
    d.para('**Si piden más detalle.** El canal de asistencia quedó diferido a una segunda fase, así que en el piloto el soporte siguió siendo humano. Los datos del hogar se minimizan y se alinean con los roles de acceso. La frontera del 9 de diciembre está escrita en el acta de cierre.')

    d.h2('2.2 ' + Q4[1])
    d.para('**Idea central.** El equipo controló bien el costo, los cambios y la calidad. Lo que más hay que mejorar es planificar la capacidad de cada rol desde la línea base, y dejar la sincronización de las herramientas como un paso fijo, no como un arreglo de último minuto.')
    d.para('Facilité la retrospectiva con dos técnicas: las notas de las retrospectivas de sprint, al cierre de S1 a S4, y una estrella de mar de 45 minutos el 7 de diciembre, para mirar el proceso completo. Los resultados que mostramos en la lámina 3 son una propuesta: el equipo los valida, los corrige o los reemplaza.')
    d.bullets([
        '**Capacidad por rol.** Medimos tarde la carga: Giannina llegó a 133,3 % en la fase del tablero, Nicolás a 115,4 % en la de inventario y el técnico local a 144,7 % en la de tickets e informe. En un próximo proyecto, la matriz de rol por fase se arma junto con la línea base y se revisa antes de aceptar cada cambio.',
        '**Una sola fuente para cada cifra.** La contingencia figuró como 12 % y es el 10 % de la base. La mejora es usar el Excel como fuente única y cruzar Trello, Project Libre y el Excel como paso fijo del cierre de sprint, con responsable y fecha.',
        '**Cambios desde el primer pedido.** Evaluar cada solicitud en alcance, tiempo, costo y calidad antes de construir nos protegió el plan. La mejora es abrir la ficha en la primera conversación, para que nada llegue al backlog por fuera.',
    ])
    d.para('**Para cerrar la respuesta.** En la lámina 3 están las fortalezas, las debilidades y los procedimientos que proponemos, junto con la lección de cada integrante. La mía es esta: ' + RECUADRO)

    d.h2('2.3 ' + Q4[2])
    d.para('**Idea central.** El piloto cerró el 9 de diciembre de 2026 conforme a la línea base. Los cuatro hitos se cumplieron en fecha, el avance llegó al 100 % y el gasto fue igual a la base, sin usar la contingencia. En cada corte el avance y el gasto coincidieron con el plan.')
    d.table(['Indicador', 'Valor al cierre', 'Umbral o regla', 'Lectura'], [
        ['Avance del proyecto', '100 % (133 de 133 días-actividad)', 'Conforme a la línea base', 'Plan completo'],
        ['Hitos', '4 de 4 cumplidos en fecha', 'Atraso máximo de 3 días hábiles', 'Sin atrasos'],
        ['Aceptación de la contraparte', '4, 4, 4 y 5 / 5', 'Puntaje mínimo 4 / 5', 'Ningún corte reabierto'],
        ['Gasto ejecutado', 'US$ 18.810, igual a la base', 'Desviación hasta 10 %', 'Desviación 0 %'],
        ['SPI y CPI', '1,00 en los cuatro cortes', 'Lectura conjunta de ambos', 'PV, EV y AC coinciden'],
        ['Contingencia', 'Sin uso (US$ 1.890)', 'Uso solo con razón escrita', 'Techo US$ 20.700 no superado'],
        ['Densidad de defectos', '3, 4, 2 y 1 por 1.000 líneas', 'Hasta 5 y ningún bloqueante', 'Dentro de umbral'],
        ['Cumplimiento de sprint', '88, 81, 84 y 90 %', 'Al menos 80 %', 'Meta cumplida'],
        ['Canal de asistencia y API', 'Diferido a fase 2; API US$ 0', 'Tope de US$ 120', 'Sin gasto en el piloto'],
    ], 'Cifras clave al cierre del 9 de diciembre de 2026 (acuerdo del equipo).', widths=(4, 4.2, 3.8, 4), size=9)
    d.para('El gasto siguió el plan en cada corte: US$ 10.346 al 19 de octubre, US$ 14.672 al 9 de noviembre, US$ 18.434 al 4 de diciembre y US$ 18.810 al cierre. El SPI y el CPI quedaron en 1,00. Esa lectura está en la lámina 2, que armé como infografía para dirección, soporte local y donantes, con el mismo sistema visual de las láminas 1 y 3.')
    d.para('Los márgenes más estrechos no estuvieron en el cronograma ni en el gasto, sino en las personas: el primer hito se aceptó justo en el mínimo, con 4 de 5, y el técnico local quedó planificado en 144,7 % en la fase de tickets. Una segunda fase debe partir por ahí.')
    d.para('**Áreas de éxito.** Cuatro hitos en fecha, gasto igual a la base, cambios evaluados antes de construir y calidad bajo el umbral en los cuatro cortes.')
    d.para('**Si piden más detalle.** Todas las cifras de la lámina 2 salen del Tablero-KPI, que es la fuente única. Si Trello, Project Libre y el Excel no calzan, la cifra no se publica hasta resolverla. El procedimiento está escrito en el informe, sección 4.4.')

    d.h2('2.4 ' + Q4[3])
    d.para('**Idea central.** Mi aporte fue sostener la evidencia: que cada corte se cerrara con datos, no con opinión, y que el informe de impacto y la capacitación dejaran a la empresa social en condiciones de operar.')
    d.para('Como calidad e impacto, y como Scrum Master en la capa adaptativa, me tocó la Definition of Done, la densidad de defectos, la sincronización del tablero con el Excel, el primer informe de impacto y el traspaso. En la Evaluación 2 presenté los hitos y el método de control de cambios. En el cierre armé la infografía de la lámina 2, entregué el informe el 4 de diciembre, hice las tres sesiones del taller con la guía breve y facilité la retrospectiva.')
    d.para('**Ejemplo.** Un incremento no pasa a piloto si no se muestra en el ambiente, no cumple el criterio del paquete o me falta la evidencia de prueba. Esa misma regla nos dejó cerrar los cuatro cortes con entre 1 y 4 defectos por 1.000 líneas y cero bloqueantes abiertos.')
    d.para('Aprendí que una cifra sin fuente no sirve para decidir. Por eso insistí en que el Excel fuera la fuente única de la lámina 2 y en que la sincronización de Trello, Project Libre y el Excel quede como paso fijo de cada sprint. Esa es también la lección de mi recuadro en la lámina 3.')

    d.h1('3. Preguntas de seguimiento probables')
    d.para('¿Las cifras posteriores al 19 de octubre son reales? Kiran es un proyecto ficticio del curso. Lo informado en la Evaluación 2 llega al 19 de octubre. Desde el 9 de noviembre, las cifras son el acuerdo del equipo: conformes al plan. Cada acuerdo y su fuente están en el Anexo B del informe.')
    d.para('¿Cómo se cruzan Trello y el Excel? Nicolás exporta de Trello las historias; Giannina confirma avance e hito en Project Libre; Ari confirma el gasto. Yo cruzo las tres fuentes en el Tablero-KPI. Si no calzan, se anota la causa y la cifra no se publica.')
    d.para('¿Qué umbral de calidad usaron? 5 o menos defectos por cada 1.000 líneas cambiadas y cero bloqueantes abiertos al corte. Por corte: 3, 4, 2 y 1, todos dentro de la meta.')
    d.para('¿Quién facilita la retrospectiva? Yo. La guía está en Guia-retrospectiva-Skarlett.docx. Los resultados de la lámina 3 son una propuesta para validar en la reunión.')
    out = SK / 'Guion-respuestas-Skarlett.docx'
    d.save(out); print('ok', out)

def guia():
    d = Doc('Kiran · Guía de retrospectiva · Skarlett Tropan · Evaluación 3')
    d.cover(LOGO, 'GUÍA PARA FACILITAR LA RETROSPECTIVA',
            'Reunión de cierre del proyecto Kiran',
            'Empresa social de energía solar comunitaria. Comunidad piloto, India',
            'E03-L3-01  ·  Skarlett Tropan facilita; participan los cuatro  ·  ' + MARK.replace('Skarlett revisa', 'propuesta para validar'),
            [list(t) for t in TEAM],
            'Parte de Skarlett Tropan · Calidad e impacto · sesión del 7 de diciembre de 2026')
    d.h1('1. Propósito')
    d.para('Esta guía sirve para dirigir la retrospectiva del equipo (actividad 3.2.2 e ítem E03-L3-01 del backlog). El objetivo no es evaluar a las personas, sino el proceso de gestión: qué funcionó, qué costó y qué haríamos distinto en un próximo proyecto. El producto de la sesión alimenta la lámina 3, cuya plantilla (franja de resultados, columnas de fortalezas, debilidades y mejoras, y un recuadro por integrante) ya la dejó Giannina.')
    d.para('Los resultados que hoy aparecen en la lámina 3 y en el capítulo 5 del informe son una [PROPUESTA] simulada y plausible, armada con las cifras de cierre. El equipo los valida, los corrige o los reemplaza en esta reunión.')

    d.h1('2. Antes de la sesión')
    d.bullets([
        'Fecha y duración propuestas: lunes 7 de diciembre de 2026, 45 minutos, en sala.',
        'Material: las láminas 1 y 2 (ya con las cifras acordadas), la plantilla de la lámina 3 de Giannina, un reloj visible y notas adhesivas o un pizarrón.',
        'Cifras a la vista, sin discutirlas de nuevo: cierre el 9 de diciembre, 100 % y US$ 18.810, desviación 0 %, SPI y CPI 1,00 en cada corte, C-05 diferido. Si alguien trae otra cifra, se anota y no se improvisan números.',
        'Cada integrante llega con un borrador de su recuadro (el de Giannina ya está escrito; los de Nicolás, Ari y Skarlett están en borrador).',
        'La facilitadora no decide sola las conclusiones. Propone el marco, guarda el tiempo y formula las preguntas; el equipo vota y redacta.',
    ])

    d.h1('3. Reglas de la conversación')
    d.bullets([
        'Se habla del proceso, no de las personas.',
        'Una voz a la vez. Se escucha antes de responder.',
        'Las lecciones tienen que poder aplicarse en un proyecto futuro, no solo narrar lo ocurrido.',
        'Si no hay acuerdo, se deja escrito el disenso y no se fuerza un consenso de fachada.',
    ])

    d.h1('4. Agenda (45 minutos)')
    d.table(['Bloque', 'Tiempo', 'Qué se hace', 'Pregunta que abre'], [
        ['1. Encuadre', '5 min', 'Recordar las reglas, mostrar las láminas 1 y 2 y el propósito de la lámina 3.', '¿Venimos a mirar el proceso o a defendernos?'],
        ['2. Resultados', '10 min', 'Revisar objetivos, calidad, plazos, presupuesto y aceptación de la contraparte, con las cifras del tablero.', '¿Qué se cumplió y dónde estuvo el margen más estrecho?'],
        ['3. Estrella de mar', '15 min', 'Cinco brazos: seguir haciendo, hacer más, hacer menos, dejar de hacer y empezar a hacer. Cada persona anota y después se agrupa.', '¿Qué haríamos igual en el próximo piloto?'],
        ['4. Agrupar y votar', '10 min', 'Quedan tres fortalezas, tres debilidades y tres procedimientos a mejorar, que se copian a las columnas de la lámina 3.', '¿Cuáles tres cambios sí vamos a sostener?'],
        ['5. Plan de acción y recuadros', '5 min', 'Cada procedimiento queda con una acción, un indicador y quien la impulsa. Se leen los cuatro recuadros.', '¿Qué cambia, concretamente, la próxima vez?'],
    ], 'Agenda de la retrospectiva de proyecto.', widths=(3.2, 2.0, 6.0, 4.8), size=9)

    d.h1('5. Cómo usar las dos técnicas')
    d.para('Se combinan las dos técnicas que pide la actividad 3.2.2. Las **retrospectivas de sprint** (capa Scrum, al cierre de S1 a S4) ya dejaron notas breves sobre carga, bloqueos y sincronización. La facilitadora las trae impresas o anotadas y las pone sobre la mesa en el bloque 2, para no partir de cero.')
    d.para('La **estrella de mar** mira el proceso completo, no un sprint. En cada brazo se pide un ejemplo concreto, no una frase general. Si alguien dice «comunicamos mal», se pregunta: ¿en qué corte, con qué cifra o con qué cambio se notó?')

    d.h1('6. Cómo se llena la lámina 3')
    d.para('La lámina de Giannina tiene tres partes y no se redibuja:')
    d.bullets([
        '**Franja de resultados (arriba).** Síntesis del proceso de gestión: hitos en fecha, gasto igual a la base, calidad bajo el umbral, C-05 diferido. Se confirma con las cifras de la lámina 2.',
        '**Columnas (centro).** Fortalezas, debilidades y procedimientos a mejorar, salidas de la votación del bloque 4. Tres por columna, redactadas en una línea que se lea de pie, a un metro de la lámina.',
        '**Recuadros (derecha).** Uno por integrante, en primera persona, con una lección aplicable a un próximo proyecto. El de Giannina no se modifica. Los demás se confirman o se ajustan al final del bloque 5.',
    ])

    d.h1('7. Propuesta que se lleva a la sala (para validar)')
    d.para('Si la sesión no alcanza a reescribirlo todo, esta es la base que ya está en la lámina 3 y en el informe. Se puede adoptar, corregir o reemplazar:')
    d.table(['Columna', 'Texto propuesto'], [
        ['Fortalezas', 'Evaluamos cada solicitud (C-01 a C-06) antes de construir. Reglas de control con umbral y acción escritos. Gasto igual a la base y contingencia intacta. Cuatro hitos en fecha, con SPI y CPI de 1,00.'],
        ['Debilidades', 'Medimos tarde la carga por rol (133,3 %, 115,4 % y 144,7 %). Una cifra con dos rótulos (contingencia 12 % y 10 %). El primer hito se aceptó justo en el mínimo (4 / 5). La sincronización de herramientas se formalizó en el camino.'],
        ['Procedimientos a mejorar', 'Matriz de carga por rol junto con la línea base. Sincronización de Trello, Project Libre y Excel como paso fijo del cierre de sprint. Ficha de cambio desde la primera conversación.'],
    ], 'Resultados propuestos de la retrospectiva.', widths=(4.2, 11.8), size=9)
    d.para('El plan de acción propuesto deja cada procedimiento con un impulsor: Giannina (capacidad), Skarlett (una sola fuente por cifra), Nicolás (ficha de cambio) y Ari (tope de API y lectura de consumo).')

    d.h1('8. Cierre de la facilitación')
    d.bullets([
        'Leer en voz alta lo que quedó en las tres columnas y preguntar: «¿Alguien no se reconoce en esto?»',
        'Fotografiar el pizarrón o las notas y transcribir el mismo día a la lámina 3 y al capítulo 5 del informe.',
        'Si hay cambios de cifra o de relato, avisar al equipo antes de ensayar la reunión de cierre.',
        'La fecha del ensayo general con cronómetro sigue por confirmar entre los cuatro.',
    ])
    out = SK / 'Guia-retrospectiva-Skarlett.docx'
    d.save(out); print('ok', out)

if __name__ == '__main__':
    SK.mkdir(parents=True, exist_ok=True)
    recuadro_md(); tareas_md(); guion(); guia()
