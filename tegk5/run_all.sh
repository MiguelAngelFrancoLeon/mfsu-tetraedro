#!/usr/bin/env bash
# Ejecuta todos los scripts y guarda la salida en resultados/. Con TEG_QUICK=1 reduce los conteos (solo prueba de humo).
set -e
cd "$(dirname "$0")"
mkdir -p resultados
for f in scripts/0[1-5]*.py scripts/07*.py scripts/08*.py scripts/09*.py scripts/1*.py; do
  b=$(basename "$f" .py); echo ">> $b"; python "$f" > "resultados/$b.log"
done
echo ">> 06_tabla7 (ferro)"; python scripts/06_tabla7_barrido_Jc_T.py ferro > resultados/06_tabla7_ferro.log
echo ">> 06_tabla7 (same, opcional; no se cita en el documento)"; python scripts/06_tabla7_barrido_Jc_T.py same > resultados/06_tabla7_same.log
echo "Listo. Compare resultados/ con resultados_referencia/."
