# Testes de benchmark — `nous-hermes2-mistral:7b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/nous-hermes2-mistral-7b/`                                                                             |
| **Modelo Ollama** | `nous-hermes2-mistral:7b`                                                                                         |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh nous-hermes2-mistral-7b
```

Estrutura: `resultados/nous-hermes2-mistral-7b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

**Data da rodada:** 2026-05-25 (importado por popular-testes-md.py)

---

## Teste 1 — Conversação básica

**Referência:** [Teste 1](../../02-IMPLEMENTACAO.md#teste-1--conversação-básica)

**Prompt:**

```text
Explique o que é um agente de IA em até 5 linhas.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh nous-hermes2-mistral-7b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-mistral-7b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-mistral-7b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-mistral-7b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:21:27-03:00 |
| Tempo total        | 1 s                       |
| GPU % (pico)       | 7                         |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 51.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text

```

_(Arquivos brutos em `teste1/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 1

\_

### Observações — Teste 1

\_

## Teste 2 — Coding

**Referência:** [Teste 2](../../02-IMPLEMENTACAO.md#teste-2--coding)

**Prompt:**

```text
Crie uma API REST em Node.js com rota /health usando Express.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh nous-hermes2-mistral-7b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-mistral-7b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-mistral-7b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-mistral-7b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:21:54-03:00 |
| Tempo total        | 0 s                       |
| GPU % (pico)       | 6                         |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 47.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

```text

```

_(Arquivos brutos em `teste2/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 2

\_

### Observações — Teste 2

\_

## Teste 3 — Tool calling

**Referência:** [Teste 3](../../02-IMPLEMENTACAO.md#teste-3--tool-calling)

**Prompt:**

```text
Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh nous-hermes2-mistral-7b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-mistral-7b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-mistral-7b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-mistral-7b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:22:20-03:00 |
| Tempo total        | 8 s                       |
| GPU % (pico)       | 8                         |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 46.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

```text

```

_(Arquivos brutos em `teste3/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 3

\_

### Observações — Teste 3

\_

## Teste 4 — Workflow agentic

**Referência:** [Teste 4](../../02-IMPLEMENTACAO.md#teste-4--workflow-agentic)

**Prompt:**

```text
Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh nous-hermes2-mistral-7b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-mistral-7b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-mistral-7b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-mistral-7b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:22:54-03:00 |
| Tempo total        | 1 s                       |
| GPU % (pico)       | 6                         |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 48.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text

```

_(Arquivos brutos em `teste4/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 4

\_

### Observações — Teste 4

\_

## Teste 5 — Long context

**Referência:** [Teste 5](../../02-IMPLEMENTACAO.md#teste-5--long-context)

**Prompt:**

```text
(long context — ver comando em scripts/rodar-teste.sh)
```

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh nous-hermes2-mistral-7b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-mistral-7b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                                   |
| ------------- | ------------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-mistral-7b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-mistral-7b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-mistral-7b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:23:20-03:00 |
| Tempo total        | 0 s                       |
| GPU % (pico)       | 14                        |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 49.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text

```

_(Arquivos brutos em `teste5/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 5

\_

### Observações — Teste 5

\_

---

## Resumo deste modelo

| Teste | GPU pico | VRAM pico | Temp pico | Tempo | Canal    |
| ----- | -------- | --------- | --------- | ----- | -------- |
| 1     | 7        | 77        | 51.0      | 1s    | ollama   |
| 2     | 6        | 77        | 47.0      | 0s    | ollama   |
| 3     | 8        | 77        | 46.0      | 8s    | openclaw |
| 4     | 6        | 77        | 48.0      | 1s    | ollama   |
| 5     | 14       | 77        | 49.0      | 0s    | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
