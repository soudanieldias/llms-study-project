#!/usr/bin/env python3
"""Gera resultados/<pasta>/testes.md para cada modelo (estrutura testeN/logs + testeN/respostas)."""
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO / "resultados"
GUIA = "../02-IMPLEMENTACAO.md"
EXERCICIO = "../01-EXERCICIO-PROPOSTO.md"

MODELS = [
    ("qwen2.5-coder-7b", "qwen2.5-coder:7b"),
    ("mistral-7b", "mistral:7b"),
    ("llama3.1-8b", "llama3.1:8b"),
    ("deepseek-r1-8b", "deepseek-r1:8b"),
    ("nous-hermes2-10.7b", "nous-hermes2:10.7b"),
    ("hermes3-8b", "hermes3:8b"),
    ("nous-hermes2-mistral-7b", "nous-hermes2-mistral:7b"),
]

PROMPTS = {
    1: "Explique o que é um agente de IA em até 5 linhas.",
    2: "Crie uma API REST em Node.js com rota /health usando Express.",
    3: "Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.",
    4: "Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.",
    5: "(long context — ver comando em scripts/rodar-teste.sh)",
}


def bloco_teste(folder: str, otag: str, n: int, titulo: str, anchor: str, extra_metricas: str) -> str:
    return f"""
## Teste {n} — {titulo}

**Referência:** [Teste {n}]({GUIA}#{anchor})

**Prompt:**

```text
{PROMPTS[n]}
```

### Executar

```bash
cd {REPO.as_posix()}
./scripts/rodar-teste.sh {folder} {n}
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh {folder} {n} openclaw`

### Arquivos gerados (nova estrutura)

| Tipo | Caminho |
|------|---------|
| Log unificado | `resultados/{folder}/teste{n}/logs/unificado-latest.log` |
| GPU | `resultados/{folder}/teste{n}/logs/rocm-latest.log` |
| Resposta | `resultados/{folder}/teste{n}/respostas/resposta-latest.txt` |

### Métricas — Teste {n}

| Campo | Valor |
|-------|--------|
{extra_metricas}

### Observações — Teste {n}

_
"""


def body(folder: str, otag: str) -> str:
    m1 = """| Início (hora) | |
| Fim (hora) | |
| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| RAM sistema (pico) | |
| Temperatura (pico) | |
| Swap usado? | sim / não |
| iGPU / fallback | |
| Qualidade (1–5) | |"""
    m2 = """| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| Temperatura (pico) | |
| Código executável sem edição? | sim / parcial / não |
| Qualidade (1–5) | |"""
    m3 = """| Tempo total | |
| GPU % (pico) | |
| Ferramentas invocadas | |
| Concluiu sem travar? | sim / não |
| Qualidade (1–5) | |"""
    m4 = """| Tempo total | |
| GPU % (pico) | |
| VRAM (pico) | |
| Organização (1–5) | |
| Qualidade (1–5) | |"""
    m5 = """| Tamanho contexto (~KB) | |
| Truncamento? | sim / não |
| Tempo total | |
| GPU / RAM (pico) | |
| Qualidade (1–5) | |"""

    tests = [
        (1, "Conversação básica", "teste-1--conversação-básica", m1),
        (2, "Coding", "teste-2--coding", m2),
        (3, "Tool calling", "teste-3--tool-calling", m3),
        (4, "Workflow agentic", "teste-4--workflow-agentic", m4),
        (5, "Long context", "teste-5--long-context", m5),
    ]
    blocos = "".join(bloco_teste(folder, otag, n, t, a, m) for n, t, a, m in tests)

    return f"""# Testes de benchmark — `{otag}`

| | |
|---|---|
| **Pasta** | `resultados/{folder}/` |
| **Modelo Ollama** | `{otag}` |
| **Guia** | [02-IMPLEMENTACAO.md §4]({GUIA}#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd {REPO.as_posix()}
./scripts/rodar-modelo.sh {folder}
```

Estrutura: `resultados/{folder}/teste1..5/{{logs,respostas}}/`. Ver [../_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

**Data da rodada:** _preencher_

---
{blocos}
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
"""


def main():
    for folder, otag in MODELS:
        d = ROOT / folder
        d.mkdir(parents=True, exist_ok=True)
        (d / "testes.md").write_text(body(folder, otag), encoding="utf-8")
        print("ok", folder)
    print("done")


if __name__ == "__main__":
    main()
