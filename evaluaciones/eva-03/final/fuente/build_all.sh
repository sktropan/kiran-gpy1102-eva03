#!/usr/bin/env bash
# Regenera toda la entrega de la Eva 3 (final/, equipo/ y skarlett/).
# Requiere Python 3 con python-docx, Google Chrome y LibreOffice.
set -e
cd "$(dirname "$0")"
python3 ../../equipo/insumos/_build_laminas.py
python3 ../../equipo/insumos/_build_informe.py
python3 ../../equipo/insumos/_build_skarlett_piezas.py
python3 export_equipo.py
python3 build_presentacion.py
python3 build_documento.py
python3 build_guion.py
python3 build_preguntas.py
python3 build_checklist.py
rm -rf __pycache__ ../../equipo/insumos/__pycache__
