# Autorrevisión de la entrega final · Eva 3 · Kiran

Revisé la entrega tres veces, cada vez desde un rol distinto: estudiante de informática, diseñadora y profesor de gestión. Este archivo deja registro de lo que se vio y de lo que se corrigió. La pauta oficial de la Eva 3 no está en el repo (`pericles/pendientes.md` lo confirma), así que el rol docente evalúa con los indicadores IL3.1 a IL3.4 de la Unidad 3 y los ítems del `BACKLOG.md`, con la misma escala de niveles que usaba la pauta de la Eva 2.

## a) Estudiante de informática · coherencia técnica

| Revisión | Resultado |
|---|---|
| Flujo de datos de la lámina 1 frente al capítulo 2 y al manual | Es la misma cadena en las tres piezas: terreno → inventario → tablero → tickets → impacto → traspaso. El ejemplo del kit en falla se repite igual. |
| Estados del kit | Se usan los mismos estados en el capítulo 3, el manual y las respuestas. C-06 solo cambia la visualización, no los estados. |
| C-05 (canal de asistencia) | No aparece como algo construido. Queda como cambio en evaluación, con su costo estimado (US$ 200–340) y con el techo pendiente en EQ-03. |
| Stack tecnológico | No se inventó. Queda como `[POR CONFIRMAR · Nicolás y Ari]` en el capítulo 3. |
| Cifras | Las comparé con el Tablero-KPI y el informe de la Eva 2: 54,9 % (73/133), US$ 10.346, contingencia de 10 % (US$ 1.890), PERT 5/7/13 → 7,67 → 8 d, ruta crítica de 63 d. |
| Hitos | La Eva 1 tenía un hito "tickets en terreno · 1-dic". La Eva 2 lo consolidó en "tickets, pruebas y primer informe · 4-dic". Se usó la versión de la Eva 2, que es la línea base vigente. Conviene saberlo por si el docente lo pregunta. |
| Ajuste hecho | En la pregunta "¿por qué 4 de 5?" se quitó una interpretación que no tenía respaldo ("nos dijo que necesitaba más validación"). La reemplacé por una lectura prudente: el hito se cumplió con poco margen y conviene validar antes con el soporte local. |
| Ajuste hecho | Capacidad del técnico local: el dato es 144,7 % y en el guion se dice "casi 145 %", para no presentar un redondeo como cifra exacta. |
| Ajuste hecho | Respuesta 3 de Giannina en el Anexo A: estaba escrita en tercera persona dentro de una respuesta en primera persona. Quedó en primera persona. |

## b) Diseñadora · jerarquía, legibilidad y consistencia

| Revisión | Resultado |
|---|---|
| Sistema visual | Las cuatro piezas usan la paleta Kiran (navy #10263d, ámbar #e59a24, papel), Montserrat e IBM Plex con fuentes locales, el isotipo K y el mismo encabezado y pie. |
| Marcadores | Se ven igual en todas las piezas: ámbar para *Pendiente EQ*, borde punteado para *Borrador* y gris para *Por confirmar*. |
| Corrección | El marcador en la barra de corte de la lámina 2 heredaba la caja de `.cutbar b` y salía con doble borde. Se le quitó esa herencia. |
| Corrección | Los marcadores se cortaban a mitad de línea en tablas y preguntas, con el punto separado del texto. Ahora usan `inline-block` y bajan completos a la línea siguiente. |
| Corrección | El índice ocupaba 2 páginas; se compactó en una. La última página tenía una sola referencia huérfana; se ajustó el tamaño de las referencias y el documento quedó en 25 páginas. |
| Corrección | Logo de la portada agrandado a 380 px. En la lámina de cierre se bajó el bloque de preguntas para que no quedara vacía la mitad inferior. Los números de los círculos de "áreas de éxito" vuelven a verse. |
| Corrección | En el Anexo A, el título y el marcador de cada integrante quedaron separados, para que el `**` no rompa el estilo. |
| Revisión a ojo | Revisé los 5 PNG de 1920×1080 y no hay texto cortado ni desbordado. Revisé todas las páginas del PDF en miniatura y a 75 dpi las páginas con tablas: no hay celdas desbordadas. |
| Observación aceptada | Algunos capítulos terminan con espacio libre porque cada capítulo parte en página nueva. Es intencional, para que se lea mejor. |

## c) Profesor de gestión · evaluación estimada

Escala de 1 a 7. La columna "Hoy" evalúa la entrega tal como está. La columna "Con pendientes resueltos" supone que el equipo llenó los marcadores EQ, hizo la retrospectiva y ensayó.

| Criterio (fuente) | Evidencia en la entrega | Hoy | Con pendientes resueltos |
|---|---|---|---|
| Integración del proyecto · IL3.1, lámina 1 | Mapa de integración, procesos PMBOK 4.1–4.7, dependencias, requisitos (compatibilidad, interoperabilidad, escalabilidad) y riesgos de integración | 6,5 | 7,0 |
| Datos y métricas de cierre · lámina 2 | Corte real al 19-oct, valores planificados por hito y cambios C-01 a C-06. Faltan las cifras posteriores al 19-oct. | 5,0 | 6,8 |
| Retrospectiva y lecciones · IL3.2, lámina 3 | Método estrella de mar, plan de acción y los cuatro recuadros. La sesión de retro aún no se hizo y los resultados son borrador. | 5,6 | 6,8 |
| Documentación de cierre · IL3.3 | Documentación técnica, manual breve, checklist y acta de cierre. Falta confirmar el stack y no hay firmas. | 6,2 | 6,9 |
| Comunicación de resultados · IL3.4 | Deck, guion para los 4, audiencias y apoyo analógico propuesto. El formato está pendiente (EQ-04). | 6,2 | 6,9 |
| Reunión y respuestas individuales | 4 respuestas por integrante y 29 preguntas probables con quién responde. Las respuestas son borradores. | 5,8 | 6,8 |
| Coherencia, formato y referencias | Una sola fuente por cifra, APA, índice, diseño consistente | 6,7 | 7,0 |
| **Estimado global** | | **≈ 6,0** | **≈ 6,8–7,0** |

**Lo que hoy baja la nota**

1. Presentar con marcadores *Pendiente*. Al 27-nov el corte del 9-nov ya debería tener datos reales, así que hay que cerrar EQ-01 y EQ-02 antes de la reunión.
2. La retrospectiva todavía no se hace. Sin ella, la lámina 3 y la IL3.2 quedan como propuesta.
3. Sin apoyo visual análogo, la IL3.4 queda incompleta (3.4.2 lo pide). Hay que decidir EQ-04 y armar el papel kraft.
4. Si las respuestas no se ensayan, la defensa individual pierde. Cada integrante tiene que decir su borrador con sus palabras.

**Lo que se agregó para subir la nota:** la tabla PMBOK 4.1–4.7 con evidencia, los requisitos de integración de la Unidad 3.1.1, la documentación técnica y el manual (3.3.2), el acta de cierre, el plan de acción de la retro (3.2.2), la propuesta de apoyo análogo (3.4.2), la tabla de audiencias, el guion con tiempos y relevos, y el banco de preguntas.

**Riesgo de coherencia:** el material de Giannina (lámina 3, README y guion) asume que el cierre es el 9-dic, con plan igual al real y C-05 diferido. No se modificó su contenido; solo se marcó que depende de EQ-01 a EQ-03. Si el equipo decide otra fecha de corte, hay que ajustar su texto junto con ella.
