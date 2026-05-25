#!/usr/bin/env bash
# Roda benchmark completo (7 modelos × 5 testes) e importa para testes.md
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$ROOT/scripts/benchmark-run.log"
exec > >(tee -a "$LOG") 2>&1

echo "======== INÍCIO $(date -Iseconds) ========"
cd "$ROOT"

MODELS=(
  qwen2.5-coder-7b
  mistral-7b
  llama3.1-8b
  deepseek-r1-8b
  hermes3-8b
  nous-hermes2-mistral-7b
  nous-hermes2-10.7b
)

for m in "${MODELS[@]}"; do
  echo ""
  echo "################################################################"
  echo "# MODELO: $m — $(date -Iseconds)"
  echo "################################################################"
  if ! ./scripts/rodar-modelo.sh "$m"; then
    echo "AVISO: falha em $m (continuando)"
  fi
  sleep 3
done

echo ""
echo "======== IMPORTANDO PARA testes.md $(date -Iseconds) ========"
python3 "$ROOT/scripts/popular-testes-md.py"

echo "======== FIM $(date -Iseconds) ========"
echo "Log: $LOG"
echo "Re-importar só métricas: python3 scripts/popular-testes-md.py"
