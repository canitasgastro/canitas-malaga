#!/bin/bash
# Genera la web CON la tienda encendida en preview-tienda/ (carpeta ignorada por git).
# No toca la web publicada ni la carpeta wordpress/.
set -e
cd "$(dirname "$0")/.."
mkdir -p preview-tienda
rsync -a --delete --exclude .git --exclude imagenes --exclude preview-tienda --exclude graphify-out --exclude .claude ./ preview-tienda/
CANITAS_SHOP=1 python3 preview-tienda/scripts/build.py
