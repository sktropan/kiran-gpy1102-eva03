"""Preguntas probables del docente (gestión de proyectos) con respuesta modelo y quién responde. MD + PDF."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _comun import *

Q = [
 ('Alcance', '¿Qué hace Kiran y qué no hace? ¿Dónde está escrito?', 'Kiran es el software de operación del piloto: inventario de kits, tablero, tickets e informe de impacto, más accesos y capacitación. No fabrica ni instala paneles, no hace tendido eléctrico ni microfinanzas, y no tiene aplicación para cada familia. Las exclusiones están en el acta y en el documento de alcance y EDT de la Evaluación 1.', 'Giannina'),
 ('Alcance', '¿Qué es la regla del 100 % y cómo la aplicaron?', 'Que la EDT contenga todo el trabajo y nada más. Tiene siete cuentas, de la dirección del proyecto a la capacitación y transición. Lo que no está en la EDT no se hace en el piloto: se escribe como exclusión o entra por control de cambios.', 'Giannina'),
 ('Alcance', '¿Dónde termina el proyecto y empieza la operación?', 'Con el traspaso operativo (paquete 7.3). Desde que el técnico atiende tickets todos los días con Kiran y la empresa social tiene la guía, los accesos y el informe mensual, eso es operación. Está en la lámina 1 como frontera.', 'Skarlett'),
 ('Cronograma', '¿Cuál es la ruta crítica y por qué?', 'El camino A: inventario, tablero, tickets, prueba en terreno, primer reporte y traspaso (1.1-2.1-2.2-2.3-3.1-3.2-4.2-4.3-4.4-5.4-7.3), 63 días con holgura cero. Cada paquete depende del anterior: sin inventario no hay tablero y sin tickets en terreno no hay reporte.', 'Nicolás'),
 ('Cronograma', '¿Qué diferencia hay entre holgura y reserva de contingencia?', 'La holgura sale de la red: cuánto puede atrasarse una actividad sin mover el cierre (23 días en privacidad y despliegue; 25 en indicadores de impacto). La reserva es una decisión de dirección para riesgos identificados, como el PERT de la prueba en terreno (5 / 7 / 13 días, se planifican 8).', 'Ari'),
 ('Cronograma', '¿El avance y el gasto de cada corte coinciden con el plan?', 'Sí. Fue el acuerdo del equipo: cifras conformes al plan en cada corte. 54,9 % y US$ 10.346 al 19 de octubre, 78,2 % y US$ 14.672 al 9 de noviembre, 97,7 % y US$ 18.434 al 4 de diciembre, y 100 % y US$ 18.810 al 9 de diciembre. SPI y CPI quedaron en 1,00 y la desviación, en 0 %. Los cuatro hitos se aceptaron en fecha.', 'Giannina'),
 ('Cronograma', '¿Las cifras posteriores al 19 de octubre son reales?', 'Kiran es un proyecto ficticio del curso. Lo informado en la Evaluación 2 llega al 19 de octubre. Desde el 9 de noviembre, las cifras son el acuerdo del equipo: conformes al plan, con los valores del Tablero-KPI de la Evaluación 2. Cada acuerdo y su fuente están en el Anexo B del informe.', 'Skarlett'),
 ('Costos y techo', '¿Cuánto llevaban gastado y cómo saben que está bien?', 'Cerramos con US$ 18.810, igual a la base y dentro del techo de US$ 20.700, sin usar la contingencia. Lo sabemos por el valor ganado: el CPI nunca bajó de 1, así que el gasto nunca se adelantó al trabajo hecho.', 'Ari'),
 ('Costos y techo', '¿La contingencia es 10 % o 12 %?', '10 %: US$ 1.890 sobre la base de US$ 18.810. La Evaluación 1 la rotuló como 12 %; lo registramos como corrección de la línea base, sin cambiar montos. De ahí sale una lección: una sola fuente por cifra.', 'Ari'),
 ('Costos y techo', 'Si había sobrecarga de capacidad, ¿cómo la desviación es 0 %?', 'La sobrecarga es de la matriz de recursos, no del gasto ni del cronograma informado. Giannina llegó a 133,3 % en la fase del tablero, Nicolás a 115,4 % en la de inventario y el técnico local a 144,7 % en la de tickets. Lo mitigamos con la regla C-04 y con el taller repartido, y el avance y el gasto siguieron el plan: SPI y CPI 1,00, desviación 0 %. El margen estrecho quedó en las personas, no en las cifras de cierre.', 'Ari'),
 ('Costos y techo', '¿Qué hacen si el gasto se desvía?', 'Si la desviación supera el 10 % del techo, se detiene el gasto no comprometido y se analiza la causa. Si la medida cambia la línea base, pasa al registro de cambios.', 'Ari'),
 ('Costos y techo', '¿Cuánto ahorra el canal de asistencia?', 'No declaramos un ahorro fijo porque no está medido. La regla es medir primero una línea base de consultas con el tablero en uso y después comparar el soporte evitado con el gasto real de nube. Si dos revisiones seguidas muestran que cuesta más de lo que ahorra, se suspende.', 'Ari'),
 ('Cambios (C-05)', '¿Qué pasó con C-05?', 'Pedía un canal de asistencia con preguntas frecuentes y subir el techo a US$ 21.040. En la revisión del 9 de noviembre lo diferimos a una segunda fase: el S2 había quedado en 81 %, el técnico local venía planificado en 144,7 % y no había capacidad para 13 a 22 días-persona. Como no se construyó, el techo siguió en US$ 20.700 y la API cerró en US$ 0.', 'Nicolás'),
 ('Cambios (C-05)', 'Explíquenme su proceso de control de cambios con un ejemplo.', 'Identificar, evaluar en alcance, tiempo, costo, calidad y riesgo, decidir y, si se aprueba, actualizar el plan antes de construir (PMBOK 4.6). Ejemplo: la foto en el ticket (C-01) movía el modelo de datos y el almacenamiento y empujaba el 4 de diciembre; se rechazó y entró solo la prioridad con nota de texto, reemplazando una historia equivalente.', 'Giannina'),
 ('Cambios (C-05)', '¿Por qué la priorización visual va antes del canal de asistencia?', 'Porque lo que el canal no resuelve escala a una persona, y esa persona necesita ver en la cola qué atender primero. Sin cola, el canal solo traslada el desorden.', 'Nicolás'),
 ('Calidad y KPI', '¿Qué significa 1 defecto por cada 1.000 líneas al cierre?', 'Que por cada mil líneas de código agregadas o modificadas en el periodo encontramos 1 defecto, sin bloqueantes. En los cuatro cortes fueron 3, 4, 2 y 1; el 4 del tablero vino de dos ajustes de usabilidad. La meta es 5 o menos y cero bloqueantes; si se pasa, el periodo siguiente parte corrigiendo.', 'Skarlett'),
 ('Calidad y KPI', '¿Cómo evitan que Trello, Project Libre y el Excel digan cosas distintas?', 'Con un paso fijo al cerrar cada corte: Nicolás exporta Trello, Giannina confirma Project Libre, Ari el gasto, y yo cruzo las tres fuentes en el tablero de KPI. Si no calzan, la cifra no se publica hasta explicar la diferencia.', 'Skarlett'),
 ('Calidad y KPI', '¿Qué indicadores usan para aceptar un hito?', 'Puntaje de contraparte de al menos 4 de 5, atraso de hasta 3 días hábiles con causa escrita, desviación bajo 10 %, defectos bajo el umbral sin bloqueantes y sprint con al menos 80 % de lo comprometido.', 'Skarlett'),
 ('Calidad y KPI', '¿Por qué el primer hito se aceptó con 4 y no con 5?', 'Porque la contraparte evaluó el inventario validado con el mínimo de aceptación. El hito se cerró, pero con poco margen. Nuestra lectura es que en los cortes siguientes conviene validar antes con el soporte local (paquete 2.4), para no llegar justo al mínimo.', 'Giannina'),
 ('Riesgos', '¿Cuál fue el recurso más frágil del proyecto?', 'El técnico local, a 0,4 de jornada. En la fase de tickets e informe llegaba a 144,7 % de su capacidad. Por eso hicimos el taller en tres sesiones, el 19 de noviembre y el 2 y 3 de diciembre, y la prueba en terreno tomó un día más de lo planificado. Es el riesgo principal para una segunda fase.', 'Nicolás'),
 ('Riesgos', '¿Qué pasa si en terreno no hay señal?', 'El técnico registra sin conexión y se sincroniza por lotes cuando vuelve la red. Si esa carga falla, el inventario miente; por eso la validación con el soporte local está en el plan.', 'Ari'),
 ('Integración', '¿Cómo se relacionan los componentes de Kiran con los flujos de la empresa social?', 'El técnico registra el estado del kit; el inventario alimenta el tablero; el soporte local prioriza y asigna tickets; los tickets cerrados alimentan el informe que la dirección envía a donantes. Kiran reemplaza flujos informales, como la lista de kits y la mensajería del soporte, pero no al técnico.', 'Giannina'),
 ('Integración', '¿Qué procesos del PMBOK de integración aplicaron?', 'Acta (4.1), plan y línea base (4.2), dirección del trabajo con sprints (4.3), conocimiento en el repositorio y las lecciones (4.4), monitoreo con el tablero de KPI (4.5), control integrado de cambios (4.6) y cierre (4.7).', 'Skarlett'),
 ('Cierre', '¿Qué documentos dejan para el cierre?', 'Informe final, documentación técnica (módulos, estados, pruebas), manual breve para técnico, soporte local y dirección, registro de cambios, tablero de KPI, lecciones aprendidas y acta de cierre con firmas de la dirección, la directora del proyecto y la contraparte.', 'Skarlett'),
 ('Cierre', '¿Cuál es el balance de cierre?', 'Cerramos el 9 de diciembre con el 100 % del plan y US$ 18.810, igual a la base, sin usar la contingencia, con los cuatro hitos aceptados en fecha y C-05 diferido a una segunda fase. En cada corte el avance y el gasto fueron conformes al plan (SPI y CPI 1,00, desviación 0 %). Áreas de éxito: hitos en fecha, gasto igual a la base y control de cambios.', 'Giannina'),
 ('Lecciones', '¿Cuál es la lección más importante del equipo?', 'Medir la capacidad por rol desde la línea base. Giannina llegó a 133,3 %, Nicolás a 115,4 % y el técnico a 144,7 %. En el próximo proyecto, la matriz rol por fase se arma con la línea base y se revisa antes de aceptar cada cambio.', 'Skarlett'),
 ('Lecciones', '¿Qué técnica de retrospectiva usaron y por qué?', 'La estrella de mar, que propone el material del curso: separa lo que conviene seguir, hacer más, hacer menos, dejar y empezar. Así salen acciones y no solo quejas. Terminamos con un plan de acción con responsable.', 'Skarlett'),
 ('Rol de cada uno', 'Giannina, ¿qué fue lo más difícil de dirigir?', 'Asumir dirección y frontend sin medir la carga desde el inicio. Lo corregimos con reasignación formal y con el límite de dos trabajos en curso por persona.', 'Giannina'),
 ('Rol de cada uno', 'Nicolás, ¿qué habría pasado sin control de cambios en el backend?', 'Pedidos como la foto en el ticket o el lago de datos completo habrían entrado al backlog sin capacidad, desplazando las pruebas o el primer informe.', 'Nicolás'),
 ('Rol de cada uno', 'Ari, ¿qué parte del gasto es de proyecto y cuál de operación?', 'La puesta en marcha (ambientes, despliegue, integración) cierra con el proyecto. El consumo recurrente de nube y API, y el soporte humano, pasan a la operación de la empresa social.', 'Ari'),
 ('Rol de cada uno', 'Skarlett, ¿cómo aseguraste la calidad de cada incremento?', 'Con la definición de terminado: un incremento no se cerraba sin mi evidencia de prueba. Además medí la densidad de defectos en cada periodo y sincronicé el tablero de KPI antes de cada corte.', 'Skarlett'),
]

def to_md():
    lines = ['# Preguntas probables del docente · Reunión de cierre de Kiran', '',
             'GPY1102 Gestión de Proyectos de Software · Docente Juan Bautista Sáez Fernández · Equipo Kiran.', '',
             f'{len(Q)} preguntas que podría hacer un profesor de gestión, con respuesta modelo breve y quién del equipo responde primero. Las respuestas no sustituyen el estudio del conjunto: cualquiera puede recibir cualquier pregunta. Desde el 9 de noviembre, las cifras son el escenario de cierre del Anexo B del informe (Kiran es un proyecto ficticio).', '']
    area = None; k = 0
    for a, q, r, who in Q:
        if a != area: lines += [f'## {a}', '']; area = a
        k += 1; lines += [f'**{k}. {q}**', '', f'> {r}', '', f'*Responde: {who}.*', '']
    return '\n'.join(lines)

CSS = DOC_CSS.replace('Documentación y cierre', 'Preguntas probables del docente') + r'''
.q{border-bottom:1px solid var(--line-soft);padding:2.6mm 0;break-inside:avoid;display:grid;grid-template-columns:9mm 1fr 22mm;gap:3mm}
.q .k{font:700 12pt var(--fd);color:var(--amber)}
.q .t{font:600 10.4pt/1.35 var(--fd);color:var(--navy);margin-bottom:1.2mm}
.q .r{font-size:9.7pt;line-height:1.5;color:#2a3a48}
.q .w{font:600 8pt var(--fm);text-transform:uppercase;letter-spacing:.06em;color:var(--navy);text-align:right;padding-top:.6mm}
.q .w span{display:inline-block;border:1px solid var(--navy);padding:.6mm 1.6mm;border-radius:10px}
h2.ar{border:0;background:var(--ivory);padding:1.6mm 3mm;font-size:10.5pt;margin-top:4mm;break-after:avoid}
'''
def to_html():
    h = ('<h1><span class="num">Evaluación 3 · Preparación de la defensa</span>Preguntas probables del docente</h1>'
         f'<div class="lead" style="border-left:3px solid var(--amber);padding-left:4mm;color:#33475a;margin-bottom:4mm">{len(Q)} preguntas por área, con respuesta modelo breve y quién responde primero. Cualquiera del equipo puede recibir cualquier pregunta: estudien el conjunto.</div>')
    h += TABLE(['Área', 'Preguntas', 'Lidera'], [[a, str(sum(1 for x in Q if x[0] == a)), ', '.join(sorted({x[3] for x in Q if x[0] == a}))] for a in dict.fromkeys(x[0] for x in Q)], None, (40, 15, 45))
    area = None
    for k, (a, q, r, who) in enumerate(Q, 1):
        if a != area: h += f'<h2 class="ar">{a}</h2>'; area = a
        h += f'<div class="q"><div class="k">{k:02d}</div><div><div class="t">{md(q)}</div><div class="r">{md(r)}</div></div><div class="w"><span>{who}</span></div></div>'
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Kiran · Preguntas probables</title><style>{CSS}</style></head><body>{h}</body></html>'

(FINAL / 'Preguntas-probables-profesor.md').write_text(to_md(), encoding='utf-8')
hp = FUENTE / 'preguntas-probables.html'; hp.write_text(to_html(), encoding='utf-8')
chrome_pdf(hp, FINAL / 'Preguntas-probables-profesor.pdf')
print('ok', len(Q))
