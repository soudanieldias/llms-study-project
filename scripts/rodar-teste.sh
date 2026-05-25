#!/usr/bin/env bash
# Roda UM teste: log unificado + modelo + resposta legível (Ollama por padrão nos testes simples).
#
# Uso:
#   ./scripts/rodar-teste.sh hermes3-8b 1
#   ./scripts/rodar-teste.sh hermes3-8b 1 openclaw   # força OpenClaw (pode chamar tools)
#   CANAL=ollama ./scripts/rodar-teste.sh qwen2.5-coder-7b 2
set -euo pipefail

extract_openclaw_text() {
  local f="$1"
  [[ -s "$f" ]] || return 1
  if command -v jq >/dev/null 2>&1; then
    jq -r '
      .result.meta.finalAssistantVisibleText // empty,
      (.result.payloads[]?.text // empty)
    ' "$f" 2>/dev/null | awk 'NF{p=0} {if(!p && length($0)>0){print; p=1}}'
    return 0
  fi
  grep -o '"finalAssistantVisibleText": *"[^"]*"' "$f" | head -1 | sed 's/.*": *"\(.*\)"/\1/' | sed 's/\\n/\n/g'
}

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

FOLDER="${1:?Uso: $0 <pasta-modelo> <1-5> [ollama|openclaw]}"
TESTE="${2:?Uso: $0 <pasta-modelo> <1-5>}"
CANAL_OVERRIDE="${3:-}"

declare -A TAG=(
  [qwen2.5-coder-7b]="qwen2.5-coder:7b"
  [mistral-7b]="mistral:7b"
  [llama3.1-8b]="llama3.1:8b"
  [deepseek-r1-8b]="deepseek-r1:8b"
  [hermes3-8b]="hermes3:8b"
  [nous-hermes2-mistral-7b]="nous-hermes2-mistral:7b"
  [nous-hermes2-10.7b]="nous-hermes2:10.7b"
)

if [[ -z "${TAG[$FOLDER]:-}" ]]; then
  echo "Pasta de modelo desconhecida: $FOLDER"
  exit 1
fi
if ! [[ "$TESTE" =~ ^[1-5]$ ]]; then
  echo "Teste deve ser 1 a 5"
  exit 1
fi

OLLAMA_TAG="${TAG[$FOLDER]}"
OUT_DIR="$ROOT/resultados/$FOLDER"
TESTE_DIR="$OUT_DIR/teste${TESTE}"
LOG_DIR="$TESTE_DIR/logs"
RESP_DIR="$TESTE_DIR/respostas"
mkdir -p "$LOG_DIR" "$RESP_DIR"

STAMP="$(date +%Y%m%d-%H%M%S)"
UNIFIED="$LOG_DIR/unificado-${STAMP}.log"
UNIFIED_LATEST="$LOG_DIR/unificado-latest.log"
RESP_JSON="$RESP_DIR/resposta-${STAMP}.json"
RESP_TXT="$RESP_DIR/resposta-${STAMP}.txt"
RESP_LATEST="$RESP_DIR/resposta-latest.txt"

log() {
  printf '[%s] %s\n' "$(date -Iseconds)" "$*" | tee -a "$UNIFIED"
}

section() {
  printf '\n======== %s — %s ========\n' "$(date -Iseconds)" "$1" | tee -a "$UNIFIED"
}

PROMPT1='Explique o que é um agente de IA em até 5 linhas.'
PROMPT2='Crie uma API REST em Node.js com rota /health usando Express.'
PROMPT3='Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.'
PROMPT4='Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.'

PROMPT5="$(cat <<'EOF'
Com base APENAS no documento abaixo, liste em 10 bullet points os temas principais e cite um risco de segurança mencionado ou inferido.

--- DOCUMENTO ---
EOF
)"
if [[ -f "$ROOT/01-EXERCICIO-PROPOSTO.md" ]]; then
  PROMPT5+=$(head -c 60000 "$ROOT/01-EXERCICIO-PROPOSTO.md")
fi
PROMPT5+=$'\n--- FIM ---'

case "$TESTE" in
  1) PROMPT="$PROMPT1" ;;
  2) PROMPT="$PROMPT2" ;;
  3) PROMPT="$PROMPT3" ;;
  4) PROMPT="$PROMPT4" ;;
  5) PROMPT="$PROMPT5" ;;
esac

# Teste 3 = OpenClaw (tools). Demais = Ollama (resposta direta), salvo override.
if [[ -n "$CANAL_OVERRIDE" ]]; then
  CANAL="$CANAL_OVERRIDE"
elif [[ -n "${CANAL:-}" ]]; then
  CANAL="${CANAL}"
elif [[ "$TESTE" == "3" ]]; then
  CANAL="openclaw"
else
  CANAL="ollama"
fi

: >"$UNIFIED"
log "INÍCIO benchmark | pasta=$FOLDER | ollama=$OLLAMA_TAG | teste=$TESTE | canal=$CANAL"

section "PROMPT ENVIADO"
echo "$PROMPT" | tee -a "$UNIFIED"

# Log GPU em background (arquivo rocm separado + amostras no unificado)
"$ROOT/scripts/log-rocm.sh" "$FOLDER" "$TESTE" &
LOG_PID=$!
sleep 1

section "MODELO (openclaw models set)"
openclaw models set "ollama/$OLLAMA_TAG" 2>&1 | tee -a "$UNIFIED" || true

section "EXECUÇÃO ($CANAL)"
T0=$(date +%s)

if [[ "$CANAL" == "ollama" ]]; then
  log "Comando: ollama run $OLLAMA_TAG \"<prompt>\""
  export OLLAMA_NO_SPINNER=1
  ollama run "$OLLAMA_TAG" "$PROMPT" 2>>"$UNIFIED" | sed 's/\x1b\[[0-9;]*[a-zA-Z]//g' >"$RESP_TXT" || true
  echo '{"source":"ollama-cli"}' >"$RESP_JSON"
else
  log "Comando: openclaw agent --agent main --message \"<prompt>\" --json"
  log "Aviso: OpenClaw pode responder com tool-call em JSON; para texto direto use canal ollama."
  cd "$ROOT"
  openclaw agent --agent main --message "$PROMPT" --json --timeout 900 >"$RESP_JSON" 2>>"$UNIFIED" || true
  extract_openclaw_text "$RESP_JSON" >"$RESP_TXT" || true
fi

T1=$(date +%s)
log "Duração: $((T1 - T0)) segundos"

section "RESPOSTA DO MODELO (texto legível)"
if [[ -s "$RESP_TXT" ]]; then
  cat "$RESP_TXT" | tee -a "$UNIFIED"
  if [[ "$CANAL" == "openclaw" ]] && grep -qE '"name"[[:space:]]*:[[:space:]]*"(read|write|web_search|sessions_send|exec)"' "$RESP_TXT" 2>/dev/null; then
    log "AVISO: resposta parece tool-call JSON, não texto. Re-rode com: ./scripts/rodar-teste.sh $FOLDER $TESTE ollama"
  fi
else
  echo "(vazio — ver JSON abaixo)" | tee -a "$UNIFIED"
fi

section "RESPOSTA BRUTA JSON (se houver)"
if [[ -s "$RESP_JSON" ]]; then
  cat "$RESP_JSON" | tee -a "$UNIFIED"
fi

section "MEMÓRIA (free -h)"
free -h 2>&1 | tee -a "$UNIFIED"

kill "$LOG_PID" 2>/dev/null || true
wait "$LOG_PID" 2>/dev/null || true

ROCM_LATEST="$LOG_DIR/rocm-latest.log"
section "GPU (últimas 40 linhas de rocm-latest.log)"
if [[ -f "$ROCM_LATEST" ]]; then
  tail -n 40 "$ROCM_LATEST" | tee -a "$UNIFIED"
else
  log "Arquivo rocm não encontrado: $ROCM_LATEST"
fi

section "FIM"
log "Arquivos:"
log "  LOG UNIFICADO: $UNIFIED"
log "  RESPOSTA:      $RESP_TXT"
log "  JSON:          $RESP_JSON"

cp -f "$UNIFIED" "$UNIFIED_LATEST"
cp -f "$RESP_TXT" "$RESP_LATEST" 2>/dev/null || true

echo ""
echo "=============================================="
echo " RESPOSTA (copie para testes.md):"
echo "=============================================="
cat "$RESP_LATEST" 2>/dev/null || echo "(sem resposta)"
echo "=============================================="
echo " Log completo: $UNIFIED_LATEST"
echo "=============================================="
