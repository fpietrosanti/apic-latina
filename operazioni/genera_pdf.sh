#!/bin/sh
# Rigenera documenti/pdf/ dai DOCX correnti (richiede libreoffice-writer e fonts-noto-cjk).
set -e
cd "$(dirname "$0")/.."
soffice --headless --convert-to pdf --outdir documenti/pdf documenti/docx/*.docx
