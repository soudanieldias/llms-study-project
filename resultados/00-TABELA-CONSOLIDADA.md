# Tabela de avaliação e benchmark (RX 7600 XT — 8GB)

Gerado por `scripts/atualizar-tabela-consolidada.py` a partir dos [testes.md](./README.md) (rodada 2026-05-25).

## Comparativo por modelo

| Modelo                    | testes.md                                        | VRAM máx. | Pico temp. | Tempo (Σ5) | Coding    | Tool calling            | Agentes   | Qualidade | Infra                                                                         |
| :------------------------ | :----------------------------------------------- | :-------- | :--------- | :--------- | :-------- | :---------------------- | :-------- | :-------- | :---------------------------------------------------------------------------- |
| `qwen2.5-coder:7b`        | [testes.md](./qwen2.5-coder-7b/testes.md)        | 75%       | 58°C       | 75s (Σ5)   | muito bom | falhou                  | muito bom | médio     | VRAM ~75%                                                                     |
| `mistral:7b`              | [testes.md](./mistral-7b/testes.md)              | 75%       | 58°C       | 176s (Σ5)  | muito bom | falhou (fora do escopo) | muito bom | médio     | VRAM ~75%                                                                     |
| `llama3.1:8b`             | [testes.md](./llama3.1-8b/testes.md)             | 80%       | 57°C       | 127s (Σ5)  | muito bom | parcial                 | muito bom | médio     | VRAM ~80%; swap em algum teste                                                |
| `deepseek-r1:8b`          | [testes.md](./deepseek-r1-8b/testes.md)          | 82%       | 63°C       | 312s (Σ5)  | muito bom | falhou                  | muito bom | médio     | VRAM ~82%; swap em algum teste                                                |
| `nous-hermes2:10.7b`      | [testes.md](./nous-hermes2-10.7b/testes.md)      | 93%       | 56°C       | 140s (Σ5)  | muito bom | falhou (contexto)       | muito bom | médio     | VRAM 93% (apertado 8GB); swap em algum teste                                  |
| `hermes3:8b`              | [testes.md](./hermes3-8b/testes.md)              | 82%       | 58°C       | 89s (Σ5)   | muito bom | parcial                 | muito bom | médio     | VRAM ~82%; swap em algum teste                                                |
| `nous-hermes2-mistral:7b` | [testes.md](./nous-hermes2-mistral-7b/testes.md) | 77%       | 51°C       | 10s (Σ5)   | falhou    | falhou                  | falhou    | fraco     | VRAM ~77%; swap em algum teste; GPU quase idle — conferir se o modelo inferiu |

**Legenda rápida:** _Coding_ = teste 2; _Tool calling_ = teste 3 (OpenClaw); _Agentes_ = teste 4; _Tempo_ = soma dos 5 testes (Ollama/OpenClaw conforme log).

## Detalhe por teste (métricas da rodada)

| Modelo                    | T1 conv. | T2 code | T3 tools | T4 agentic | T5 long | VRAM máx | Temp máx |
| :------------------------ | :------- | :------ | :------- | :--------- | :------ | :------- | :------- |
| `qwen2.5-coder:7b`        | 8s       | 9s      | 12s      | 16s        | 30s     | 75%      | 58°C     |
| `mistral:7b`              | 95s      | 10s     | 26s      | 19s        | 26s     | 75%      | 58°C     |
| `llama3.1:8b`             | 58s      | 7s      | 24s      | 20s        | 18s     | 80%      | 57°C     |
| `deepseek-r1:8b`          | 21s      | 23s     | 7s       | 117s       | 144s    | 82%      | 63°C     |
| `nous-hermes2:10.7b`      | 26s      | 22s     | 31s      | 33s        | 28s     | 93%      | 56°C     |
| `hermes3:8b`              | 8s       | 7s      | 43s      | 19s        | 12s     | 82%      | 58°C     |
| `nous-hermes2-mistral:7b` | 1s       | 0s      | 8s       | 1s         | 0s      | 77%      | 51°C     |

## Recomendação 8GB

**Uso geral (custo/benefício nesta rodada):** `qwen2.5-coder:7b` — melhor equilíbrio entre qualidade percebida, tempo total e pressão de VRAM.

| Perfil                          | Modelo sugerido           | Motivo                                                       |
| :------------------------------ | :------------------------ | :----------------------------------------------------------- |
| Coding / scripts rápidos        | `qwen2.5-coder:7b`        | Respostas objetivas, Σ5 ~75s, VRAM ~75%.                     |
| Agentic / tools (com ressalvas) | `hermes3:8b`              | Teste 4 forte; teste 3 parcial (path workspace).             |
| Evitar em 8GB contínuo          | `nous-hermes2:10.7b`      | VRAM ~93%; teste 3 estourou contexto no OpenClaw.            |
| Evitar até revalidar            | `nous-hermes2-mistral:7b` | Respostas vazias / GPU idle na rodada — repetir benchmark.   |
| Raciocínio longo (lento)        | `deepseek-r1:8b`          | Σ5 ~312s; teste 3 sem saída; útil se aceitar latência + CoT. |

Repetir teste 3 com workspace OpenClaw apontando para `projeto-llms` melhora a comparabilidade de _tool calling_.
