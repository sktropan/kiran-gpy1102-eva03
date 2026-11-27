#!/usr/bin/env bash
# Regenera toda la entrega final de la Eva 3. Requiere Python 3 con python-docx y Google Chrome.
set -e
cd "$(dirname "$0")"
python3 ../../equipo/insumos/_build_laminas.py
python3 build_presentacion.py
python3 build_documento.py
python3 build_guion.py
python3 build_preguntas.py
rm -rf __pycache__ ../../equipo/insumos/__pycache__
