# Eva 3 · Entrega final del equipo Kiran

GPY1102 Gestión de Proyectos de Software · Duoc UC · sección 001-V · docente Juan Bautista Sáez Fernández.

## Piezas

| Pieza | Archivo | Detalle |
|---|---|---|
| Documento completo | `Eva03-Kiran-Final.pdf` | 25 páginas. Portada, índice, resumen, capítulos 1 a 8 (contexto, integración, documentación técnica y manual, resultados, retrospectiva, cierre formal, comunicación, decisiones) y anexos A (respuestas de los 4) y B (pendientes y referencias APA). |
| Presentación | `presentacion/index.html` | Autocontenida, con fuentes locales. Se navega con ← →, se ve una lámina sola con `?solo&slide=N` y se imprime con Ctrl+P. Tiene las 3 láminas centrales más una portada y un cierre marcados como apoyo. |
| Presentación exportada | `presentacion/export/Presentacion-cierre-Kiran.pdf` + 5 PNG de 1920×1080 | |
| Guion de la reunión | `Guion-reunion-cierre-4-integrantes.pdf` / `.docx` | 15 bloques, unos 10:45 en total. Incluye relevos, texto hablado, tiempos por persona, reparto de preguntas y checklist de ensayo. |
| Preguntas probables | `Preguntas-probables-profesor.pdf` / `.md` | 29 preguntas en 10 áreas, cada una con respuesta modelo y quién responde. |
| Autorrevisión | `REVISION.md` | Revisión en tres roles y nota estimada por criterio. |

## Cómo regenerar

```bash
cd evaluaciones/eva-03/final/fuente
./build_all.sh        # o cada script: build_presentacion.py, build_documento.py, build_guion.py, build_preguntas.py
```

Necesita Python 3 con `python-docx` y Google Chrome (para el PDF y los PNG en modo headless). Los datos y textos compartidos están en `fuente/_comun.py`: si cambia una cifra, se cambia ahí una sola vez.

## Marcadores

- **Pendiente EQ-0X**: decisión del equipo que falta. EQ-01 es la fecha de corte, EQ-02 las cifras posteriores al 19-oct, EQ-03 el C-05 y el techo, y EQ-04 el formato del apoyo análogo.
- **Por confirmar · nombre**: dato que la persona indicada tiene que confirmar.
- **Borrador · nombre revisa**: texto redactado para que esa persona lo revise y lo diga con sus palabras. No es una experiencia vivida.

Las cifras reales son solo las del corte del 19-oct-2026 (Eva 2). El resto son valores planificados del Tablero-KPI o quedan marcados.

## Pendientes del equipo

1. EQ-01 a EQ-04 (ver capítulo 8 y Anexo B del documento).
2. Cifras reales de los cortes del 9-nov y del 4-dic (avance, gasto, hito y defectos).
3. Por confirmar. Skarlett: sesiones 2 y 3 del taller y la guía. Ari: ambientes y accesos. Nicolás: stack y el dato de la lámina 3 (Q4). Equipo: fecha de la retro, del ensayo y duración de la presentación.
4. Hacer la retrospectiva y reemplazar los borradores con lo que salga de ella.
5. Que cada integrante revise sus borradores en el Anexo A y en el guion.
6. El material de Giannina asume el cierre el 9-dic: hay que alinearlo con EQ-01.
