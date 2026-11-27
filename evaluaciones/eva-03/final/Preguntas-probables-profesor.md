# Preguntas probables del docente · Reunión de cierre de Kiran

GPY1102 Gestión de Proyectos de Software · Docente Juan Bautista Sáez Fernández · Equipo Kiran.

29 preguntas que podría hacer un profesor de gestión, con respuesta modelo breve y quién del equipo responde primero. Las respuestas no sustituyen el estudio del conjunto: cualquiera puede recibir cualquier pregunta. Los marcadores `[PENDIENTE EQ-0X]` se reemplazan por la cifra real cuando el equipo resuelva la decisión.

## Alcance

**1. ¿Qué hace Kiran y qué no hace? ¿Dónde está escrito?**

> Kiran es el software de operación del piloto: inventario de kits, tablero, tickets e informe de impacto, más accesos y capacitación. No fabrica ni instala paneles, no hace tendido eléctrico ni microfinanzas, y no tiene aplicación para cada familia. Las exclusiones están en el acta y en el documento de alcance y EDT de la Evaluación 1.

*Responde: Giannina.*

**2. ¿Qué es la regla del 100 % y cómo la aplicaron?**

> Que la EDT contenga todo el trabajo y nada más. Tiene siete cuentas, de la dirección del proyecto a la capacitación y transición. Lo que no está en la EDT no se hace en el piloto: se escribe como exclusión o entra por control de cambios.

*Responde: Giannina.*

**3. ¿Dónde termina el proyecto y empieza la operación?**

> Con el traspaso operativo (paquete 7.3). Desde que el técnico atiende tickets todos los días con Kiran y la empresa social tiene la guía, los accesos y el informe mensual, eso es operación. Está en la lámina 1 como frontera.

*Responde: Skarlett.*

## Cronograma

**4. ¿Cuál es la ruta crítica y por qué?**

> El camino A: inventario, tablero, tickets, prueba en terreno, primer reporte y traspaso (1.1-2.1-2.2-2.3-3.1-3.2-4.2-4.3-4.4-5.4-7.3), 63 días con holgura cero. Cada paquete depende del anterior: sin inventario no hay tablero y sin tickets en terreno no hay reporte.

*Responde: Nicolás.*

**5. ¿Qué diferencia hay entre holgura y reserva de contingencia?**

> La holgura sale de la red: cuánto puede atrasarse una actividad sin mover el cierre (23 días en privacidad y despliegue; 25 en indicadores de impacto). La reserva es una decisión de dirección para riesgos identificados, como el PERT de la prueba en terreno (5 / 7 / 13 días, se planifican 8).

*Responde: Ari.*

**6. Si la reunión es antes del 9 de diciembre, ¿cómo pueden hablar de cierre?**

> Lo decimos explícitamente: informamos como cumplidos los hitos que ya ocurrieron con su registro y los demás como compromiso vigente. La fecha de corte la acordó el equipo [PENDIENTE EQ-01].

*Responde: Giannina.*

## Costos y techo

**7. ¿Cuánto llevaban gastado y cómo saben que está bien?**

> Al 19 de octubre, US$ 10.346, el 55 % de la base de US$ 18.810, con 54,9 % de avance. El gasto acompaña al trabajo hecho, con 0 % de desviación. Las cifras de cierre son [PENDIENTE EQ-02].

*Responde: Ari.*

**8. ¿La contingencia es 10 % o 12 %?**

> 10 %: US$ 1.890 sobre la base de US$ 18.810. La Evaluación 1 la rotuló como 12 %; lo registramos como corrección de la línea base, sin cambiar montos. De ahí sale una lección: una sola fuente por cifra.

*Responde: Ari.*

**9. ¿Qué hacen si el gasto se desvía?**

> Si la desviación supera el 10 % del techo, se detiene el gasto no comprometido y se analiza la causa. Si la medida cambia la línea base, pasa al registro de cambios.

*Responde: Ari.*

**10. ¿Cuánto ahorra el canal de asistencia?**

> No declaramos un ahorro fijo porque no está medido. La regla es medir primero una línea base de consultas con el tablero en uso y después comparar el soporte evitado con el gasto real de nube. Si dos revisiones seguidas muestran que cuesta más de lo que ahorra, se suspende.

*Responde: Ari.*

## Cambios (C-05)

**11. ¿Qué pasó con C-05?**

> Pedía un canal de asistencia con preguntas frecuentes y subir el techo a US$ 21.040. Quedó condicionado a la priorización visual, al tope de API, a un corpus curado y a la autorización del financiamiento. Sin autorización no se construye. Decisión final: [PENDIENTE EQ-03].

*Responde: Nicolás.*

**12. Explíquenme su proceso de control de cambios con un ejemplo.**

> Identificar, evaluar en alcance, tiempo, costo, calidad y riesgo, decidir y, si se aprueba, actualizar el plan antes de construir (PMBOK 4.6). Ejemplo: la foto en el ticket (C-01) movía el modelo de datos y el almacenamiento y empujaba el 4 de diciembre; se rechazó y entró solo la prioridad con nota de texto, reemplazando una historia equivalente.

*Responde: Giannina.*

**13. ¿Por qué la priorización visual va antes del canal de asistencia?**

> Porque lo que el canal no resuelve escala a una persona, y esa persona necesita ver en la cola qué atender primero. Sin cola, el canal solo traslada el desorden.

*Responde: Nicolás.*

## Calidad y KPI

**14. ¿Qué significa 3 defectos por cada 1.000 líneas?**

> Que por cada mil líneas de código agregadas o modificadas en el periodo encontramos 3 defectos, todos menores y corregidos, sin bloqueantes. La meta es 5 o menos y cero bloqueantes; si se pasa, el periodo siguiente parte corrigiendo.

*Responde: Skarlett.*

**15. ¿Cómo evitan que Trello, Project Libre y el Excel digan cosas distintas?**

> Con un paso fijo al cerrar cada corte: Nicolás exporta Trello, Giannina confirma Project Libre, Ari el gasto, y yo cruzo las tres fuentes en el tablero de KPI. Si no calzan, la cifra no se publica hasta explicar la diferencia.

*Responde: Skarlett.*

**16. ¿Qué indicadores usan para aceptar un hito?**

> Puntaje de contraparte de al menos 4 de 5, atraso de hasta 3 días hábiles con causa escrita, desviación bajo 10 %, defectos bajo el umbral sin bloqueantes y sprint con al menos 80 % de lo comprometido.

*Responde: Skarlett.*

**17. ¿Por qué el primer hito se aceptó con 4 y no con 5?**

> Porque la contraparte evaluó el inventario validado con el mínimo de aceptación. El hito se cerró, pero con poco margen. Nuestra lectura es que en los cortes siguientes conviene validar antes con el soporte local (paquete 2.4), para no llegar justo al mínimo.

*Responde: Giannina.*

## Riesgos

**18. ¿Cuál fue el recurso más frágil del proyecto?**

> El técnico local, a 0,4 de jornada. En la fase de tickets e informe llegaba a 144,7 % de su capacidad. Propusimos mantener la primera sesión del taller el 19 de noviembre y mover las otras dos al 2 y 3 de diciembre, donde había holgura.

*Responde: Nicolás.*

**19. ¿Qué pasa si en terreno no hay señal?**

> El técnico registra sin conexión y se sincroniza por lotes cuando vuelve la red. Si esa carga falla, el inventario miente; por eso la validación con el soporte local está en el plan.

*Responde: Ari.*

## Integración

**20. ¿Cómo se relacionan los componentes de Kiran con los flujos de la empresa social?**

> El técnico registra el estado del kit; el inventario alimenta el tablero; el soporte local prioriza y asigna tickets; los tickets cerrados alimentan el informe que la dirección envía a donantes. Kiran reemplaza flujos informales, como la lista de kits y la mensajería del soporte, pero no al técnico.

*Responde: Giannina.*

**21. ¿Qué procesos del PMBOK de integración aplicaron?**

> Acta (4.1), plan y línea base (4.2), dirección del trabajo con sprints (4.3), conocimiento en el repositorio y las lecciones (4.4), monitoreo con el tablero de KPI (4.5), control integrado de cambios (4.6) y cierre (4.7).

*Responde: Skarlett.*

## Cierre

**22. ¿Qué documentos dejan para el cierre?**

> Informe final, documentación técnica (módulos, estados, pruebas), manual breve para técnico, soporte local y dirección, registro de cambios, tablero de KPI, lecciones aprendidas y acta de cierre con firmas de la dirección, la directora del proyecto y la contraparte.

*Responde: Skarlett.*

**23. ¿Cuál es el balance de cierre?**

> Al 19 de octubre, todo en verde: avance y gasto según plan, hito aceptado y calidad bajo el umbral. El balance final, con los cuatro hitos y el estado de C-05, es [PENDIENTE EQ-01 · EQ-02 · EQ-03]. Áreas de éxito: control de cambios, gasto al ritmo del avance y calidad.

*Responde: Giannina.*

## Lecciones

**24. ¿Cuál es la lección más importante del equipo?**

> Medir la capacidad por rol desde la línea base. Giannina llegó a 133,3 %, Nicolás a 115,4 % y el técnico a 144,7 %. En el próximo proyecto, la matriz rol por fase se arma con la línea base y se revisa antes de aceptar cada cambio.

*Responde: Skarlett.*

**25. ¿Qué técnica de retrospectiva usaron y por qué?**

> La estrella de mar, que propone el material del curso: separa lo que conviene seguir, hacer más, hacer menos, dejar y empezar. Así salen acciones y no solo quejas. Terminamos con un plan de acción con responsable.

*Responde: Skarlett.*

## Rol de cada uno

**26. Giannina, ¿qué fue lo más difícil de dirigir?**

> Asumir dirección y frontend sin medir la carga desde el inicio. Lo corregimos con reasignación formal y con el límite de dos trabajos en curso por persona.

*Responde: Giannina.*

**27. Nicolás, ¿qué habría pasado sin control de cambios en el backend?**

> Pedidos como la foto en el ticket o el lago de datos completo habrían entrado al backlog sin capacidad, desplazando las pruebas o el primer informe.

*Responde: Nicolás.*

**28. Ari, ¿qué parte del gasto es de proyecto y cuál de operación?**

> La puesta en marcha (ambientes, despliegue, integración) cierra con el proyecto. El consumo recurrente de nube y API, y el soporte humano, pasan a la operación de la empresa social.

*Responde: Ari.*

**29. Skarlett, ¿cómo aseguraste la calidad de cada incremento?**

> Con la definición de terminado: un incremento no se cerraba sin mi evidencia de prueba. Además medí la densidad de defectos en cada periodo y sincronicé el tablero de KPI antes de cada corte.

*Responde: Skarlett.*
