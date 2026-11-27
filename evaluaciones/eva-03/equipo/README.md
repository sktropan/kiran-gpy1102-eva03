# Eva 03 · Paquete del Equipo Kiran

Documentación y cierre del proyecto Kiran para la reunión con las partes interesadas. GPY1102 Gestión de Proyectos de Software, sección 001-V. Docente Juan Bautista Sáez Fernández.

**Estado: borrador del equipo al 27-nov-2026.** Cubre todos los ítems de `../BACKLOG.md`. Las cifras posteriores al 19-oct-2026 no están inventadas: van como marcadores ámbar `[PENDIENTE EQ-0X]` hasta que el equipo resuelva E03-EQ-01 a E03-EQ-04. Los textos en primera persona de Nicolás, Ari y Skarlett están marcados `[BORRADOR]` y cada persona los revisa.

| Pieza | Archivo | Estado |
| --- | --- | --- |
| Láminas 1, 2 y 3 (presentación) | `laminas/index.html` | Compuestas; formato `[PENDIENTE EQ-04]` |
| Láminas en PDF | `laminas/export/Laminas-1-2-3-Kiran.pdf` | Exportadas |
| Láminas en PNG | `laminas/export/Lamina-1-Integracion.png`, `Lamina-2-Cifras-de-cierre.png`, `Lamina-3-Lecciones.png` | Exportadas |
| Informe de cierre del equipo | `Informe-cierre-Eva3-Kiran.docx` y `.pdf` | Borrador con marcadores |
| Scripts que generan todo | `insumos/_build_laminas.py`, `insumos/_build_informe.py`, `insumos/_docx_kiran.py` | — |

## Qué tiene el informe

1. Decisiones EQ-01 a EQ-04 con opciones escritas (sin decidir).
2. Lámina 1: fichas L1-01 (Nicolás), L1-02 (Ari), L1-03 (Skarlett) y el mapa de Giannina (L1-04).
3. Lámina 2: línea base al 19-oct, cierre financiero (L2-01), sprints y C-05 (L2-02), calidad y sincronización (L2-03), hitos y cambios (L2-04), infografía (L2-05), contraste de alcance (L2-06) y lectura del techo (L2-07).
4. Lámina 3: guía y plantilla de la retrospectiva (L3-01), estructura (L3-02) y los cuatro recuadros (L3-03 a L3-06).
5. Reunión: orden y pases (DEF-01), respuestas de los cuatro (DEF-02 a DEF-05) y plan de ensayo (DEF-06).
6. Paquete para la sala (PRE-01 a PRE-05) y anexo de marcadores.

## Láminas

Abrir `laminas/index.html` en el navegador; las flechas cambian de lámina. Las fuentes están en `laminas/assets/fonts` (funciona sin conexión). Las láminas 1 y 3 son de Giannina y su texto no se cambió: en la 1 se agregó un marcador al pie; en la 3, marcadores en los tres resultados y borradores en los espacios en blanco (columnas y recuadros de Nicolás, Skarlett y Ari). La lámina 2 es nueva (E03-L2-05, Skarlett).

Para regenerar: `python3 insumos/_build_laminas.py` y `python3 insumos/_build_informe.py`; exportar con Chrome headless y LibreOffice.

## Aviso sobre el material de Giannina

Su lámina 3, su README y su guion dan el piloto por cerrado el 9-dic-2026 con cifras iguales al plan (100 %, US$ 18.810, cuatro hitos en fecha, C-05 diferido). Al 27-nov esos cortes no han ocurrido o no tienen registro real, así que esa lectura depende de EQ-01 a EQ-03.
