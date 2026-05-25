# Tabela de avaliação e benchmark (RX 7600 XT — 8GB)

Gerado por `scripts/atualizar-tabela-consolidada.py` a partir dos [testes.md](./README.md) (rodada 2026-05-25).

## Comparativo por modelo

| Modelo                    | testes.md                                        | VRAM máx. | Pico temp. | Tempo (Σ5) | Coding    | Tool calling            | Agentes   | Qualidade | Infra                                                                         |
| :------------------------ | :----------------------------------------------- | :-------- | :--------- | :--------- | :-------- | :---------------------- | :-------- | :-------- | :---------------------------------------------------------------------------- |
| `qwen2.5-coder:7b`        | [testes.md](./qwen2.5-coder-7b/testes.md)        | 81%       | 64°C       | 99s (Σ5)   | muito bom | falhou                  | muito bom | médio     | VRAM ~81%                                                                     |
| `mistral:7b`              | [testes.md](./mistral-7b/testes.md)              | 70%       | 63°C       | 85s (Σ5)   | muito bom | falhou (fora do escopo) | muito bom | médio     | VRAM ~70%                                                                     |
| `llama3.1:8b`             | [testes.md](./llama3.1-8b/testes.md)             | 79%       | 65°C       | 96s (Σ5)   | muito bom | parcial                 | muito bom | médio     | VRAM ~79%; swap em algum teste                                                |
| `deepseek-r1:8b`          | [testes.md](./deepseek-r1-8b/testes.md)          | 83%       | 67°C       | 285s (Σ5)  | muito bom | falhou                  | muito bom | médio     | VRAM ~83%; swap em algum teste                                                |
| `nous-hermes2:10.7b`      | [testes.md](./nous-hermes2-10.7b/testes.md)      | 95%       | 61°C       | 126s (Σ5)  | muito bom | falhou (contexto)       | muito bom | médio     | VRAM 95% (apertado 8GB); swap em algum teste                                  |
| `hermes3:8b`              | [testes.md](./hermes3-8b/testes.md)              | 78%       | 64°C       | 79s (Σ5)   | muito bom | parcial                 | muito bom | médio     | VRAM ~78%; swap em algum teste                                                |
| `nous-hermes2-mistral:7b` | [testes.md](./nous-hermes2-mistral-7b/testes.md) | 78%       | 54°C       | 11s (Σ5)   | falhou    | falhou                  | falhou    | fraco     | VRAM ~78%; swap em algum teste; GPU quase idle — conferir se o modelo inferiu |

**Legenda rápida:** _Coding_ = teste 2; _Tool calling_ = teste 3 (OpenClaw); _Agentes_ = teste 4; _Tempo_ = soma dos 5 testes (Ollama/OpenClaw conforme log).

## Detalhe por teste (métricas da rodada)

| Modelo                    | T1 conv. | T2 code | T3 tools | T4 agentic | T5 long | VRAM máx | Temp máx |
| :------------------------ | :------- | :------ | :------- | :--------- | :------ | :------- | :------- |
| `qwen2.5-coder:7b`        | 11s      | 8s      | 23s      | 19s        | 38s     | 81%      | 64°C     |
| `mistral:7b`              | 10s      | 11s     | 26s      | 23s        | 15s     | 70%      | 63°C     |
| `llama3.1:8b`             | 11s      | 10s     | 16s      | 32s        | 27s     | 79%      | 65°C     |
| `deepseek-r1:8b`          | 25s      | 19s     | 7s       | 94s        | 140s    | 83%      | 67°C     |
| `nous-hermes2:10.7b`      | 12s      | 12s     | 31s      | 35s        | 36s     | 95%      | 61°C     |
| `hermes3:8b`              | 11s      | 8s      | 22s      | 23s        | 15s     | 78%      | 64°C     |
| `nous-hermes2-mistral:7b` | 1s       | 1s      | 8s       | 0s         | 1s      | 78%      | 54°C     |

## Recomendação 8GB

**Uso geral (custo/benefício nesta rodada):** `hermes3:8b` — melhor equilíbrio entre qualidade percebida, tempo total e pressão de VRAM.

| Perfil                          | Modelo sugerido           | Motivo                                                       |
| :------------------------------ | :------------------------ | :----------------------------------------------------------- |
| Coding / scripts rápidos        | `qwen2.5-coder:7b`        | Respostas objetivas, Σ5 ~75s, VRAM ~75%.                     |
| Agentic / tools (com ressalvas) | `hermes3:8b`              | Teste 4 forte; teste 3 parcial (path workspace).             |
| Evitar em 8GB contínuo          | `nous-hermes2:10.7b`      | VRAM ~93%; teste 3 estourou contexto no OpenClaw.            |
| Evitar até revalidar            | `nous-hermes2-mistral:7b` | Respostas vazias / GPU idle na rodada — repetir benchmark.   |
| Raciocínio longo (lento)        | `deepseek-r1:8b`          | Σ5 ~312s; teste 3 sem saída; útil se aceitar latência + CoT. |

Repetir teste 3 com workspace OpenClaw apontando para `projeto-llms` melhora a comparabilidade de _tool calling_.
