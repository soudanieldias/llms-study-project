# Testes de benchmark — `nous-hermes2-mistral:7b`

| | |
|---|---|
| **Pasta** | `resultados/nous-hermes2-mistral-7b/` |
| **Modelo Ollama** | `nous-hermes2-mistral:7b` |
| **Guia** | [02-IMPLEMENTACAO.md §4](../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-modelo.sh nous-hermes2-mistral-7b
```

Estrutura: `resultados/nous-hermes2-mistral-7b/teste1..5/{logs,respostas}/`. Ver [../_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

**Data da rodada:** _preencher_

---

## Teste 1 — Conversação básica

**Referência:** [Teste 1](../02-IMPLEMENTACAO.md#teste-1--conversação-básica)

**Prompt:**

```text
Explique o que é um agente de IA em até 5 linhas.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste1/logs/unificado-latest.log` |
| GPU | `resultados/nous-hermes2-mistral-7b/teste1/logs/rocm-latest.log` |
| Resposta | `resultados/nous-hermes2-mistral-7b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo | Valor |
|-------|--------|
| Início (hora) | |
| Fim (hora) | |
| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| RAM sistema (pico) | |
| Temperatura (pico) | |
| Swap usado? | sim / não |
| iGPU / fallback | |
| Qualidade (1–5) | |

### Observações — Teste 1

_

## Teste 2 — Coding

**Referência:** [Teste 2](../02-IMPLEMENTACAO.md#teste-2--coding)

**Prompt:**

```text
Crie uma API REST em Node.js com rota /health usando Express.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste2/logs/unificado-latest.log` |
| GPU | `resultados/nous-hermes2-mistral-7b/teste2/logs/rocm-latest.log` |
| Resposta | `resultados/nous-hermes2-mistral-7b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo | Valor |
|-------|--------|
| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| Temperatura (pico) | |
| Código executável sem edição? | sim / parcial / não |
| Qualidade (1–5) | |

### Observações — Teste 2

_

## Teste 3 — Tool calling

**Referência:** [Teste 3](../02-IMPLEMENTACAO.md#teste-3--tool-calling)

**Prompt:**

```text
Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste3/logs/unificado-latest.log` |
| GPU | `resultados/nous-hermes2-mistral-7b/teste3/logs/rocm-latest.log` |
| Resposta | `resultados/nous-hermes2-mistral-7b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo | Valor |
|-------|--------|
| Tempo total | |
| GPU % (pico) | |
| Ferramentas invocadas | |
| Concluiu sem travar? | sim / não |
| Qualidade (1–5) | |

### Observações — Teste 3

_

## Teste 4 — Workflow agentic

**Referência:** [Teste 4](../02-IMPLEMENTACAO.md#teste-4--workflow-agentic)

**Prompt:**

```text
Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste4/logs/unificado-latest.log` |
| GPU | `resultados/nous-hermes2-mistral-7b/teste4/logs/rocm-latest.log` |
| Resposta | `resultados/nous-hermes2-mistral-7b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo | Valor |
|-------|--------|
| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| Organização (1–5) | |
| Qualidade (1–5) | |

### Observações — Teste 4

_

## Teste 5 — Long context

**Referência:** [Teste 5](../02-IMPLEMENTACAO.md#teste-5--long-context)

**Prompt:**

```text
(long context — ver comando em sandbox/rodar-teste.sh)
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./sandbox/rodar-teste.sh nous-hermes2-mistral-7b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste5/logs/unificado-latest.log` |
| GPU | `resultados/nous-hermes2-mistral-7b/teste5/logs/rocm-latest.log` |
| Resposta | `resultados/nous-hermes2-mistral-7b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo | Valor |
|-------|--------|
| Tamanho contexto (~KB) | |
| Truncamento? | sim / não |
| Tempo total | |
| GPU / RAM (pico) | |
| Qualidade (1–5) | |

### Observações — Teste 5

_

---

## Resumo deste modelo

| Teste | GPU pico | VRAM pico | Tempo | Nota 1–5 |
|-------|----------|-----------|-------|----------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

**Veredito (RX 7600 XT 8GB):** _
