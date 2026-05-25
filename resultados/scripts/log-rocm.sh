#!/usr/bin/env bash
# Grava rocm-smi a cada 1s na pasta do modelo, por teste (Ctrl+C para parar).
#
# Uso:
#   ./log-rocm.sh <modelo> <teste>
#   ./log-rocm.sh list
#
# Exemplos:
#   ./log-rocm.sh deepseek-r1-8b 1
#   ./log-rocm.sh hermes3-8b 3
#
# Saída:
#   resultados/<modelo>/teste<N>/logs/rocm-YYYYMMDD-HHMMSS.log
#   resultados/<modelo>/teste<N>/logs/rocm-latest.log
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RESULTADOS_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

# Pasta em resultados/ | tag Ollama (referência)
# Aliases aceitos no 1º argumento (minúsculas, sem espaços)
declare -A MODEL_FOLDER=(
  ["qwen2.5-coder-7b"]="qwen2.5-coder-7b"
  ["qwen2.5-coder:7b"]="qwen2.5-coder-7b"
  ["qwen"]="qwen2.5-coder-7b"
  ["mistral-7b"]="mistral-7b"
  ["mistral:7b"]="mistral-7b"
  ["mistral"]="mistral-7b"
  ["llama3.1-8b"]="llama3.1-8b"
  ["llama3.1:8b"]="llama3.1-8b"
  ["llama"]="llama3.1-8b"
  ["deepseek-r1-8b"]="deepseek-r1-8b"
  ["deepseek-r1:8b"]="deepseek-r1-8b"
  ["deepseek"]="deepseek-r1-8b"
  ["nous-hermes2-10.7b"]="nous-hermes2-10.7b"
  ["nous-hermes2:10.7b"]="nous-hermes2-10.7b"
  ["hermes2-10.7b"]="nous-hermes2-10.7b"
  ["hermes3-8b"]="hermes3-8b"
  ["hermes3:8b"]="hermes3-8b"
  ["hermes3"]="hermes3-8b"
  ["nous-hermes2-mistral-7b"]="nous-hermes2-mistral-7b"
  ["nous-hermes2-mistral:7b"]="nous-hermes2-mistral-7b"
  ["hermes-mistral"]="nous-hermes2-mistral-7b"
)

# Lista canônica (pastas oficiais) — ordem do benchmark
CANONICAL_FOLDERS=(
  qwen2.5-coder-7b
  mistral-7b
  llama3.1-8b
  deepseek-r1-8b
  hermes3-8b
  nous-hermes2-mistral-7b
  nous-hermes2-10.7b
)

usage() {
  cat <<EOF
Uso: $(basename "$0") <modelo> <teste>
     $(basename "$0") list

  <teste>     Número de 1 a 5 (Teste 1 = conversação … Teste 5 = long context)

  Modelos (pasta em resultados/ — aliases entre parênteses):

EOF
  local folder tag
  for folder in "${CANONICAL_FOLDERS[@]}"; do
    case "$folder" in
      qwen2.5-coder-7b)       tag="qwen2.5-coder:7b";  alias="qwen" ;;
      mistral-7b)             tag="mistral:7b";        alias="mistral" ;;
      llama3.1-8b)            tag="llama3.1:8b";       alias="llama" ;;
      deepseek-r1-8b)         tag="deepseek-r1:8b";  alias="deepseek" ;;
      hermes3-8b)             tag="hermes3:8b";        alias="hermes3" ;;
      nous-hermes2-mistral-7b) tag="nous-hermes2-mistral:7b"; alias="hermes-mistral" ;;
      nous-hermes2-10.7b)     tag="nous-hermes2:10.7b"; alias="hermes2-10.7b" ;;
      *) tag="?"; alias="?" ;;
    esac
    printf "    %-28s  ollama: %-26s  alias: %s\n" "$folder" "$tag" "$alias"
  done
  cat <<EOF

  Exemplo:
    cd $(dirname "$RESULTADOS_DIR")
    ./resultados/scripts/log-rocm.sh deepseek-r1-8b 2

  Arquivo gerado:
    resultados/<pasta>/teste<N>/logs/rocm-<timestamp>.log
EOF
}

resolve_folder() {
  local key="${1,,}"
  key="${key// /}"
  if [[ -n "${MODEL_FOLDER[$key]:-}" ]]; then
    echo "${MODEL_FOLDER[$key]}"
    return 0
  fi
  return 1
}

if [[ "${1:-}" == "" ]] || [[ "${1:-}" == "-h" ]] || [[ "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ "${1:-}" == "list" ]]; then
  usage
  exit 0
fi

MODEL_ARG="${1:-}"
TESTE_ARG="${2:-}"

if [[ -z "$TESTE_ARG" ]]; then
  echo "Erro: informe o número do teste (1 a 5)." >&2
  echo "Ex.: $(basename "$0") $MODEL_ARG 1" >&2
  exit 1
fi

if ! [[ "$TESTE_ARG" =~ ^[1-5]$ ]]; then
  echo "Erro: teste deve ser 1, 2, 3, 4 ou 5 (recebido: $TESTE_ARG)" >&2
  exit 1
fi

FOLDER="$(resolve_folder "$MODEL_ARG")" || {
  echo "Erro: modelo desconhecido: $MODEL_ARG" >&2
  echo "Rode: $(basename "$0") list" >&2
  exit 1
}

MODEL_DIR="$RESULTADOS_DIR/$FOLDER"
LOG_DIR="$MODEL_DIR/teste${TESTE_ARG}/logs"
mkdir -p "$LOG_DIR"

STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="$LOG_DIR/rocm-${STAMP}.log"

# Atalho “último log deste teste” (sobrescreve a cada execução)
LATEST="$LOG_DIR/rocm-latest.log"

echo "Modelo (pasta): $FOLDER"
echo "Teste:          $TESTE_ARG"
echo "Gravando em:    $OUT"
echo "Espelho:        $LATEST  (mesmo conteúdo, nome fixo)"
echo "Pare com Ctrl+C"
echo "---"

trap 'echo; echo "Encerrado. Log em: '"$OUT"'"' INT

: >"$OUT"
while true; do
  printf '\n===== %s =====\n' "$(date -Iseconds)" >>"$OUT"
  rocm-smi >>"$OUT" 2>&1 || echo "(rocm-smi falhou)" >>"$OUT"
  cp -f "$OUT" "$LATEST"
  sleep 1
done
