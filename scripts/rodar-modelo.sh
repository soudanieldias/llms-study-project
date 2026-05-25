#!/usr/bin/env bash
# Roda os 5 testes de um modelo (chama rodar-teste.sh em sequência).
#
# Uso:
#   ./scripts/rodar-modelo.sh qwen2.5-coder-7b
#
# Testes 1,2,4,5 → Ollama (texto direto). Teste 3 → OpenClaw (tools).
# Para forçar OpenClaw em tudo: CANAL=openclaw ./scripts/rodar-modelo.sh ...
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
FOLDER="${1:?Uso: $0 <pasta-modelo>}"

for n in 1 2 3 4 5; do
  echo ""
  echo ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>"
  echo " Modelo: $FOLDER — Teste $n/5"
  echo ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>"
  if [[ -n "${CANAL:-}" ]]; then
    CANAL="$CANAL" "$ROOT/scripts/rodar-teste.sh" "$FOLDER" "$n" "$CANAL"
  else
    "$ROOT/scripts/rodar-teste.sh" "$FOLDER" "$n"
  fi
  sleep 2
done

echo ""
echo "Modelo $FOLDER: 5 testes concluídos."
echo "Respostas: resultados/$FOLDER/testeN/respostas/resposta-latest.txt"
