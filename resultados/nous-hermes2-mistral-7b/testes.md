# Testes de benchmark — `nous-hermes2-mistral:7b`

|                    |                                                                                                                               |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| **Pasta**          | `resultados/nous-hermes2-mistral-7b/`                                                                                         |
| **Modelo Ollama**  | `nous-hermes2-mistral:7b`                                                                                                     |
| **Guia geral**     | [02-IMPLEMENTACAO.md — §4 Benchmark](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |
| **Hardware**       | [§1 Ambiente](../../02-IMPLEMENTACAO.md#-1-especificações-do-ambiente-de-testes-hardware-atual)                               |
| **Data da rodada** | _preencher_                                                                                                                   |

Use este arquivo para **executar** os cinco testes neste modelo e **colar** métricas, logs e respostas. Depois copie os picos para [00-TABELA-CONSOLIDADA.md](../00-TABELA-CONSOLIDADA.md).

---

## Antes de começar (uma vez por modelo)

1. Confirmar Ollama ativo: `curl -s http://127.0.0.1:11434/api/tags | jq -r '.models[].name' | grep -F 'nous-hermes2-mistral:7b'` (ou listar tudo).
2. **Terminal A — GPU:** `watch -n 1 rocm-smi` (ou log automático: `resultados/scripts/log-rocm.sh nous-hermes2-mistral-7b <1-5>` → salva em `resultados/nous-hermes2-mistral-7b/logs/`).
3. **Terminal B — RAM:** `htop` e, no pico, `free -h`.
4. Escolher **como** vai rodar o prompt (marque o que usou):
   - [ ] OpenClaw (chat/agente com este modelo selecionado)
   - [ ] CLI: `ollama run nous-hermes2-mistral:7b`
5. Anotar hora de início/fim de cada teste (para tempo de geração).

### Ativar este modelo no OpenClaw (se usar gateway)

```bash
openclaw models set ollama/nous-hermes2-mistral:7b
openclaw models status
```

### Smoke test rápido (opcional)

```bash
ollama run nous-hermes2-mistral:7b "Responda apenas: OK"
```

---

## Teste 1 — Conversação básica

**Referência no guia:** [Teste 1](../../02-IMPLEMENTACAO.md#teste-1--conversação-básica)

### O que este teste mede

Tempo de resposta, fluidez, coerência, alucinações leves e carga de GPU/VRAM em prompt curto.

### Passo a passo de execução

1. Garantir que **só** este modelo está carregado (se necessário: `ollama stop <outro>` ou reiniciar serviço após trocar modelo).
2. Iniciar monitoramento (`rocm-smi` / log) **antes** de enviar o prompt.
3. Copiar o prompt abaixo **sem alterar** (mesmo texto para todos os modelos).
4. Enviar no OpenClaw ou no `ollama run`.
5. Cronometrar do Enter até o fim da geração.
6. Anotar pico de **GPU%**, **VRAM%** (ou GB estimado), **temperatura**, **RAM** e se houve uso de **iGPU**.
7. Colar log bruto e resposta completa nas seções abaixo.

### Prompt (copiar e colar)

```text
Explique o que é um agente de IA em até 5 linhas.
```

### Métricas — Teste 1 (preencher)

| Campo              | Valor     |
| ------------------ | --------- |
| Início (hora)      |           |
| Fim (hora)         |           |
| Tempo total        |           |
| GPU % (pico)       |           |
| VRAM (pico)        |           |
| RAM sistema (pico) |           |
| Temperatura (pico) |           |
| Swap usado?        | sim / não |
| iGPU / fallback    |           |
| Qualidade (1–5)    |           |

### Log bruto — Teste 1

```text
(colar rocm-smi / free -h)
```

### Resposta do modelo — Teste 1

```text

```

### Observações — Teste 1

\_

---

## Teste 2 — Coding

**Referência:** [Teste 2](../../02-IMPLEMENTACAO.md#teste-2--coding)

### O que este teste mede

Qualidade do código Express, organização, aderência ao pedido, velocidade e tamanho da saída.

### Passo a passo de execução

1. **Novo chat/sessão** (recomendado) ou `/clear` no `ollama run` para não misturar com o Teste 1.
2. Monitoramento GPU/RAM ligado de novo.
3. Enviar o prompt abaixo.
4. Verificar se o código inclui: `express`, rota `GET /health`, resposta JSON ou texto claro.
5. Registrar métricas e colar código gerado.

### Prompt

```text
Crie uma API REST em Node.js com rota /health usando Express.
```

### Métricas — Teste 2

| Campo                         | Valor               |
| ----------------------------- | ------------------- |
| Tempo total                   |                     |
| GPU % (pico)                  |                     |
| VRAM (pico)                   |                     |
| Temperatura (pico)            |                     |
| Código executável sem edição? | sim / parcial / não |
| Qualidade (1–5)               |                     |

### Log bruto — Teste 2

```text

```

### Resposta / código — Teste 2

```text

```

### Observações — Teste 2

\_

---

## Teste 3 — Tool calling

**Referência:** [Teste 3](../../02-IMPLEMENTACAO.md#teste-3--tool-calling)

### O que este teste mede

Capacidade de invocar ferramentas (ler arquivos), estabilidade, contexto do workspace e autonomia.

### Passo a passo de execução

1. Executar preferencialmente via **OpenClaw** (tool calling é o foco do gateway).
2. Abrir o agente no **mesmo workspace** deste repositório (`projeto-llms`).
3. Confirmar modelo: `ollama/nous-hermes2-mistral:7b` em `openclaw models status`.
4. Ligar monitoramento de recursos.
5. Enviar o prompt abaixo e **não** interromper até terminar ou falhar.
6. Anotar: quantas ferramentas foram chamadas, quais nomes, erros, loops.
7. Salvar trecho do log do OpenClaw (terminal ou arquivo de log do daemon).

### Prompt

```text
Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.
```

### Métricas — Teste 3

| Campo                         | Valor     |
| ----------------------------- | --------- |
| Tempo total                   |           |
| GPU % (pico)                  |           |
| VRAM (pico)                   |           |
| Ferramentas invocadas (lista) |           |
| Concluiu sem travar?          | sim / não |
| Qualidade (1–5)               |           |

### Log OpenClaw / ferramentas — Teste 3

```text

```

### Log bruto GPU — Teste 3

```text

```

### Resposta final — Teste 3

```text

```

### Observações — Teste 3

\_

---

## Teste 4 — Workflow agentic

**Referência:** [Teste 4](../../02-IMPLEMENTACAO.md#teste-4--workflow-agentic)

### O que este teste mede

Raciocínio, planejamento, estrutura da resposta e comportamento “agente” em tarefa aberta.

### Passo a passo de execução

1. Nova sessão recomendada.
2. Monitoramento ligado.
3. Enviar prompt (pode ser longa a geração).
4. Avaliar se a resposta tem: fases, serviços nomeados, escalabilidade, segurança/compliance (financeiro).
5. Preencher métricas e colar resumo ou resposta completa.

### Prompt

```text
Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.
```

### Métricas — Teste 4

| Campo                         | Valor |
| ----------------------------- | ----- |
| Tempo total                   |       |
| GPU % (pico)                  |       |
| VRAM (pico)                   |       |
| Organização da resposta (1–5) |       |
| Qualidade geral (1–5)         |       |

### Log bruto — Teste 4

```text

```

### Resposta — Teste 4

```text

```

### Observações — Teste 4

\_

---

## Teste 5 — Long context

**Referência:** [Teste 5](../../02-IMPLEMENTACAO.md#teste-5--long-context)

### O que este teste mede

Degradação com muito texto, RAM, truncamento e velocidade.

### Passo a passo de execução

1. Preparar um bloco grande de texto (ex.: colar [01-EXERCICIO-PROPOSTO.md](../01-EXERCICIO-PROPOSTO.md) ou trecho ≥ 8–15k tokens se possível).
2. Anotar **tamanho aproximado** (linhas / KB / palavras).
3. Montar prompt no formato:

```text
Com base APENAS no documento abaixo, liste em 10 bullet points os temas principais e cite um risco de segurança mencionado ou inferido.

--- DOCUMENTO ---
<colar texto aqui>
--- FIM ---
```

4. Monitorar RAM com atenção (`free -h` durante e após).
5. Verificar se o modelo “esqueceu” o início (truncamento) ou inventou fatos.

### Contexto enviado — Teste 5

| Campo                  | Valor |
| ---------------------- | ----- |
| Fonte do texto         |       |
| Tamanho (~KB / linhas) |       |

### Métricas — Teste 5

| Campo                  | Valor     |
| ---------------------- | --------- |
| Tempo total            |           |
| GPU % (pico)           |           |
| VRAM / RAM (pico)      |           |
| Truncamento percebido? | sim / não |
| Qualidade (1–5)        |           |

### Log bruto — Teste 5

```text

```

### Resposta — Teste 5

```text

```

### Observações — Teste 5

\_

---

## Resumo deste modelo (preencher após os 5 testes)

| Teste | GPU pico | VRAM pico | Temp pico | Tempo | Nota 1–5 |
| ----- | -------- | --------- | --------- | ----- | -------- |
| 1     |          |           |           |       |          |
| 2     |          |           |           |       |          |
| 3     |          |           |           |       |          |
| 4     |          |           |           |       |          |
| 5     |          |           |           |       |          |

**Veredito rápido para RX 7600 XT 8GB:** \_

**Recomendaria para agentes / coding / notícias?** \_
