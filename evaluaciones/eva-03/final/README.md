# Eva 3 · Entrega final del equipo Kiran

GPY1102 Gestión de Proyectos de Software · Duoc UC · sección 001-V · docente Juan Bautista Sáez Fernández.

**Kiran es un proyecto ficticio.** Las cifras al 19-oct-2026 son las que el equipo informó en la Evaluación 2. Desde el 9-nov, el cierre se arma con un escenario supuesto, coherente con la línea base, las reglas y los valores planificados de la Evaluación 2 y con el material de Giannina. Cada supuesto y su fuente están en el Anexo B del documento.

## Piezas

| Pieza | Archivo | Detalle |
|---|---|---|
| Documento completo | `Eva03-Kiran-Final.pdf` | 31 páginas. Portada, índice, resumen, capítulos 1 a 8 (contexto, integración con estrategia, plan de acción y actas, documentación técnica con pruebas, código y continuidad, manual de usuario, resultados con valor ganado y curva S, retrospectiva, cierre formal con acta, comunicación, decisiones de cierre) y anexos A (respuestas de los 4) y B (supuestos del escenario de cierre, validaciones y referencias APA). |
| Presentación | `presentacion/index.html` | Autocontenida, con fuentes locales. Se navega con ← →, se ve una lámina sola con `?solo&slide=N` y se imprime con Ctrl+P. Tiene las 3 láminas centrales más una portada y un cierre marcados como apoyo. |
| Presentación exportada | `presentacion/export/Presentacion-cierre-Kiran.pdf` + 5 PNG de 1920×1080 | |
| Guion de la reunión | `Guion-reunion-cierre-4-integrantes.pdf` / `.docx` | 15 bloques, unos 10:45 en total, con relevos, texto hablado, tiempos por persona, reparto de preguntas y checklist de ensayo. |
| Preguntas probables | `Preguntas-probables-profesor.pdf` / `.md` | 31 preguntas en 10 áreas, cada una con respuesta modelo y quién responde. Incluye SPI/CPI y «¿las cifras son reales?». |
| Autorrevisión | `REVISION.md` | Revisión en tres roles y nota estimada por criterio. |
| Checklist contra la Eva 3 | `CHECKLIST-RUBRICA.md` / `.pdf` | Matriz por IL 3.1–3.4, pasos de las actividades 3.x.2 y criterios del BACKLOG, con dónde se cumple, nivel y qué falta. **No hay rúbrica oficial de la Eva 3 en la máquina**: se usó la mejor fuente disponible y está dicho al inicio. |

## Escenario de cierre (resumen)

| Corte | Avance plan | Avance real | PV | EV | AC | SPI | CPI | Hito |
|---|---|---|---|---|---|---|---|---|
| 19 oct (real Eva 2) | 54,9 % | 54,9 % | 10.346 | 10.346 | 10.346 | 1,00 | 1,00 | 4 / 5 |
| 9 nov | 78,2 % | 76,7 % | 14.672 | 14.484 | 14.380 | 0,99 | 1,01 | 4 / 5 en fecha |
| 4 dic | 97,7 % | 96,2 % | 18.434 | 18.058 | 17.930 | 0,98 | 1,01 | 4 / 5 en fecha |
| 9 dic | 100 % | 100 % | 18.810 | 18.810 | 18.810 | 1,00 | 1,00 | 5 / 5, acta firmada |

C-05 se difirió a una segunda fase (techo US$ 20.700, API US$ 0). La contingencia de US$ 1.890 no se usó. Formato de la reunión: mixto, con el HTML proyectado y la lámina 2 en papel kraft.

## Cómo regenerar

```bash
cd evaluaciones/eva-03/final/fuente
./build_all.sh
```

Regenera `final/` (incluido el PDF del checklist), las láminas y el informe de `equipo/` y la parte de `skarlett/`. Necesita Python 3 con `python-docx`, Google Chrome (PDF y PNG en modo headless) y LibreOffice (docx → PDF). Los datos del escenario están una sola vez en `fuente/_comun.py` (`HITOS`, `EVM`, `SPRINTS`, `CALIDAD`, `CAMBIOS`, `SUPUESTOS`); el informe del equipo los importa de ahí.

## Marcadores que quedan (a propósito)

- **Borrador · nombre revisa**: texto en primera persona de Nicolás, Ari o Skarlett, para que cada uno lo diga con sus palabras.
- **Propuesta · validar en la reunión**: resultados simulados de la retrospectiva y plan de acción.
- **Por confirmar · equipo**: solo la fecha del ensayo general, que es una decisión real del equipo.

## Antes de presentar

1. Que cada integrante revise sus borradores (Anexo A, lámina 3 y guion).
2. Validar o ajustar la retrospectiva propuesta.
3. Fijar la fecha del ensayo y armar el papel kraft de la lámina 2.
4. Opcional para Giannina: su tabla 3 del guion muestra los valores planificados del 9-nov y 4-dic; los reales del escenario son 76,7 % y 96,2 %.
