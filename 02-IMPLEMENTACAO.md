# 📑 Guia de Implementação e Benchmark: OpenClaw + Ollama + Agente de Notícias Autônomo (AMD ROCm)

Este repositório contém a documentação técnica, códigos e instruções de reprodução para a Tarefa 01: Infraestrutura Local-First de Agentes e Benchmark de Modelos (Foco em Hermes).

## 💻 1. Especificações do Ambiente de Testes (Hardware Atual)

- Os benchmarks e testes de estresse contidos neste repositório foram executados sob a seguinte especificação de hardware:
  → Processador (CPU): AMD Ryzen 7 5700G (8 Cores / 16 Threads)
  → Placa de Vídeo (GPU): AMD Radeon RX 7600 XT — 8GB GDDR6
  → Memória RAM: 48GB DDR4 3200MHz
  → Armazenamento: NVMe 2TB Pichau Rover
  → Sistema Operacional: 24.04 LTS
  → Aceleração de Hardware: AMD ROCm Compute Stack

## 🛠️ 2. Pré-requisitos e Preparação do Ambiente Local

### 2.1. Validar Aceleração por GPU (AMD ROCm)

Diferente do ambiente de referência que utiliza nvidia-smi, no meu ambiente (AMD), validei a comunicação de renderização e computação matemática com o comando:

```bash
  rocm-smi
```

Retorno esperado: Reconhecimento da arquitetura RDNA3 da RX 7600 XT e status dos drivers de computação ativos.

- Resultado do comando em minha máquina:

```bash
$~: rocm-smi

========================= ROCm System Management Interface =========================
=================================== Concise Info ===================================
GPU  Temp (DieEdge)  AvgPwr  SCLK    MCLK    Fan  Perf  PwrCap  VRAM%  GPU%
0    45.0c           5.0W    663Mhz  772Mhz  0%   auto  145.0W   16%   5%
====================================================================================
=============================== End of ROCm SMI Log ================================
```

### 2.2. Instalação e Inicialização do Ollama

- Instalei o Ollama:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

- Rodei o serviço

```bash
ollama serve
```

OBS: O Ollama por padrão já vem com um service que roda em background, com o comando `systemctl start ollama.service`, eu prefiro usar ele para evitar ficar com um terminal aberto só pra manter o serviço de pé.

Para testar que o Ollama está funcionando, usamos os comandos abaixo:

- `ollama -v` # Retorna a versão
- `curl http://localhost:11434/api/tags | jq .` # retorna a lista de modelos baixados

- Como fizemos uma instalação limpa, o retorna do endpoint `/api/tags` vai ser o seguinte:

```bash
$~: curl http://localhost:11434/api/tags | jq .
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100  6208    0  6208    0     0  2643k      0 --:--:-- --:--:-- --:--:-- 3031k
{
  "models": []
}
```

### 2.3. Iniciei o Download dos modelos base para investigação:

- Modelos básicos:

```bash
ollama pull qwen2.5-coder:7b
ollama pull mistral:7b
ollama pull llama3.1:8b
ollama pull deepseek-r1:8b
```

- Modelos agênticos:

```bash
# Modelo Principal (Estoura os meus 8GB de VRAM da Placa de vídeo)
ollama pull nous-hermes2:10.7b
# É um modelo alternativo (Leve e Otimizado para meus 8GB VRAM)
ollama pull hermes3:8b
# Segundo modelo alternativo (Leve e Baseado em Mistral)
ollama pull nous-hermes2-mistral:7b
```

## 🚀 3. Instalação e Configuração do OpenClaw Gateway

O OpenClaw atuará como o nosso gateway local unificado, interceptando chamadas e provendo capacidades avançadas de Tool Calling traduzidas nativamente para o Ollama.

### 3.1. Instalação do Node.js (Ambiente de Execução)

Certifique-se de estar utilizando a versão recomendada (Node 22.19+ ou Node 24):

```bash
node -v
npm -v
```

- node -v → v25.1.0
- npm -v → 11.6.4

### 3.2. Instalar o OpenClaw globalmente

Com o Node na versão certa, instalo o CLI do OpenClaw:

```bash
npm install -g openclaw@latest
```

Valido se o binário entrou no PATH:

```bash
openclaw --version
```

- `OpenClaw 2026.5.20 (e510042)`

### 3.3. Onboarding e daemon local (modo Ollama, local only)

Rodo o assistente de configuração e deixo o serviço no sistema:

```bash
openclaw onboard --install-daemon
```

Durante o onboarding escolho:

| Campo          | Valor                    |
| -------------- | ------------------------ |
| Provider       | Ollama                   |
| Base URL       | `http://127.0.0.1:11434` |
| Modo           | Local only               |
| Modelo inicial | `qwen2.5-coder:7b`       |

- PRINTS EM ANEXO

Confirmo que o Ollama continua respondendo antes de seguir:

```bash
curl -s http://127.0.0.1:11434/api/tags | jq '.models | length'
```

### 3.4. Conferir modelos locais e apontar o Hermes

Listo o que o OpenClaw enxerga no Ollama:

```bash
openclaw models list --local
```

Defino o Hermes como modelo principal (no meu caso o `nous-hermes2:10.7b` estoura 8GB de VRAM da minha placa, então uso o hermes3:8b):

```bash
# Principal (Se a VRAM aguentar):
openclaw models set ollama/nous-hermes2:10.7b

# O que uso na RX 7600 XT 8GB:
openclaw models set ollama/hermes3:8b
openclaw models set ollama/nous-hermes2-mistral:7b # Alternativa Mistral
```

Confiro o modelo ativo:

```bash
openclaw models status
```

```bash
OpenClaw 2026.5.20 (e510042) — Running on your hardware, reading your logs, judging nothing (mostly).

Config        : ~/.openclaw/openclaw.json
Agent dir     : ~/.openclaw/agents/main/agent
Default       : ollama/hermes3:8b
Fallbacks (0) : -
Image model   : -
Image fallbacks (0): -
Aliases (0)   : -
Configured models (2): ollama/nous-hermes2:10.7b, ollama/hermes3:8b

Auth overview
Auth store    : ~/.openclaw/agents/main/agent/auth-profiles.json
Shell env     : off
Providers w/ OAuth/tokens (1): qwen-portal (1)
- ollama effective=profiles:~/.openclaw/agents/main/agent/auth-profiles.json | profiles=1 (oauth=0, token=0, api_key=1) | ollama:default=marker(ollama-local) | models.json=OL...EY | source=models.json: ~/.openclaw/agents/main/agent/models.json
- qwen-portal effective=profiles:~/.openclaw/agents/main/agent/auth-profiles.json | profiles=1 (oauth=1, token=0, api_key=0) | qwen-portal:qwen-cli=OAuth

OAuth/token status
- qwen-portal
  - qwen-portal:qwen-cli expired expires in 0m
```

---

## 📊 4. Benchmark obrigatório (mesmos prompts para todos os modelos)

**Registro de métricas e respostas:** pasta [resultados/](./resultados/README.md) (um `.md` por modelo + [tabela consolidada](./resultados/00-TABELA-CONSOLIDADA.md) + [considerações finais](./resultados/CONSIDERACOES-FINAIS.md)).

Antes de cada rodada de testes, deixo um terminal monitorando GPU e outro a RAM (no meu ambiente AMD uso `rocm-smi`):

```bash
# Terminal 1 — GPU (AMD)
watch -n 1 rocm-smi

# Terminal 2 — RAM / CPU
htop
# em outro momento: free -h
```

Para cada modelo abaixo, troco no OpenClaw (ou no Ollama direto) e repito os **cinco** cenários. Anoto: pico de VRAM%, pico de RAM, temperatura, sensação de tokens/s, travamentos e swap.

| Modelo            | Comando `ollama` / set OpenClaw    | Resultados (preencher)                                      |
| ----------------- | ---------------------------------- | ----------------------------------------------------------- |
| Qwen Coder        | `qwen2.5-coder:7b`                 | [testes.md](./resultados/qwen2.5-coder-7b/testes.md)        |
| Mistral           | `mistral:7b`                       | [testes.md](./resultados/mistral-7b/testes.md)              |
| Llama             | `llama3.1:8b`                      | [testes.md](./resultados/llama3.1-8b/testes.md)             |
| DeepSeek R1       | `deepseek-r1:8b`                   | [testes.md](./resultados/deepseek-r1-8b/testes.md)          |
| Hermes 2 10.7B    | `nous-hermes2:10.7b` _(se couber)_ | [testes.md](./resultados/nous-hermes2-10.7b/testes.md)      |
| Hermes 3          | `hermes3:8b`                       | [testes.md](./resultados/hermes3-8b/testes.md)              |
| Hermes Mistral 7B | `nous-hermes2-mistral:7b`          | [testes.md](./resultados/nous-hermes2-mistral-7b/testes.md) |

### Teste 1 — Conversação básica

**Prompt:**

> Explique o que é um agente de IA em até 5 linhas.

**Avalio:** tempo, fluidez, coerência, alucinação, uso de VRAM.

→ Executar e preencher em [resultados/](./resultados/README.md) (`<modelo>/testes.md`) — seção **Teste 1**.

### Teste 2 — Coding

**Prompt:**

> Crie uma API REST em Node.js com rota /health usando Express.

**Avalio:** qualidade do código, organização, padrões, velocidade, tamanho da resposta.

→ **Teste 2** nos arquivos em [resultados/](./resultados/README.md).

### Teste 3 — Tool calling

**Prompt:**

> Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.

**Avalio:** uso de ferramentas, estabilidade, contexto, autonomia.

→ **Teste 3** em [resultados/](./resultados/README.md).

### Teste 4 — Workflow agentic

**Prompt:**

> Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.

**Avalio:** raciocínio, planejamento, memória contextual, organização.

→ **Teste 4** em [resultados/](./resultados/README.md).

### Teste 5 — Long context

Insiro um bloco grande de documentação no prompt e observo degradação, RAM, truncamento e velocidade.

→ **Teste 5** em [resultados/](./resultados/README.md).

### Tabela comparativa (preencher após todos os modelos)

Preencher em detalhe em [resultados/00-TABELA-CONSOLIDADA.md](./resultados/00-TABELA-CONSOLIDADA.md); resumo abaixo pode espelhar essa tabela.

| Modelo                                                                    | VRAM (pico) | Tempo (Σ5) | Coding | Tool Calling | Agentes | Qualidade geral | Observações |
| ------------------------------------------------------------------------- | ----------- | ---------- | ------ | ------------ | ------- | --------------- | ----------- |
| [qwen2.5-coder:7b](./resultados/qwen2.5-coder-7b/testes.md)               | 75%         | 75s        | muito bom | falhou (tool JSON) | muito bom | médio | Mais rápido; T3 OpenClaw inválido |
| [mistral:7b](./resultados/mistral-7b/testes.md)                           | 75%         | 176s       | muito bom | falhou (fora do escopo) | muito bom | médio | T1 lento (95s) |
| [llama3.1:8b](./resultados/llama3.1-8b/testes.md)                         | 80%         | 127s       | muito bom | parcial | muito bom | médio | Código JS no T2; swap em rodada |
| [deepseek-r1:8b](./resultados/deepseek-r1-8b/testes.md)                   | 82%         | 312s       | muito bom | falhou (vazio) | muito bom | médio | CoT longo; T3 sem saída |
| [nous-hermes2:10.7b](./resultados/nous-hermes2-10.7b/testes.md)           | 93%         | 140s       | muito bom | falhou (contexto) | muito bom | médio | VRAM no limite 8GB |
| [hermes3:8b](./resultados/hermes3-8b/testes.md)                           | 82%         | 89s        | muito bom | parcial | muito bom | médio | Melhor candidato agentic nesta rodada |
| [nous-hermes2-mistral:7b](./resultados/nous-hermes2-mistral-7b/testes.md) | 77%         | 10s        | falhou | falhou | falhou | fraco | Revalidar — respostas vazias |

**Hipótese que quero validar:** Hermes ganha em comportamento agentic, tool calling e workflows complexos em relação a Qwen, DeepSeek e Llama — sem perder demais em coding no hardware 8GB.

**Recomendação final (8GB VRAM):** ver tabela completa em [00-TABELA-CONSOLIDADA.md](./resultados/00-TABELA-CONSOLIDADA.md) — nesta rodada, **`hermes3:8b`** equilibra agentic e tempo; **`qwen2.5-coder:7b`** para coding rápido; evitar **`nous-hermes2:10.7b`** contínuo (VRAM ~93%). Detalhes narrativos: [CONSIDERACOES-FINAIS.md](./resultados/CONSIDERACOES-FINAIS.md).

---

## 📰 5. Etapa 2 — Agente de notícias de tecnologia (local-first)

Objetivo: agente que coleta feeds, classifica, resume, detecta hype e gera resumo semanal — sumarização e classificação via LLM local (Hermes como candidato principal após o benchmark).

### 5.1. Arquitetura que vou implementar

```text
RSS/API → Ingestão → Normalização → LLM local → Classificação → Hype → Resumo → Alertas
```

| Camada                        | Responsabilidade                  | Tecnologia sugerida                          |
| ----------------------------- | --------------------------------- | -------------------------------------------- |
| Ingestão                      | RSS, deduplicação, links          | Node + `rss-parser` (ou Python + feedparser) |
| Persistência opcional         | histórico, dedupe                 | SQLite                                       |
| Classificação / hype / resumo | prompts ao Ollama                 | modelo escolhido no benchmark                |
| Scheduler                     | coleta periódica + resumo semanal | cron ou `node-cron`                          |
| Saída (fase 1)                | logs, terminal, `.md`             | arquivos no repo                             |

Fontes sugeridas (exercício): Hacker News (API), TechCrunch, Ars Technica, The Verge, Wired (RSS), GitHub Trending, Reddit r/programming e r/artificial, Dev.to, Lobsters.

### 5.2. Passos que vou executar (código no repositório)

1. Criar pasta do agente (ex.: `agents/tech-news/` ou `src/tech-news-agent/`).
2. Implementar **Camada 1 — ingestão**: lista de feeds, parse RSS, normalizar título/link/data/fonte, evitar duplicata (hash de URL ou SQLite).
3. Implementar **Camada 2 — classificação** (prompt ao Ollama): relevância, categoria (IA, DevOps, Cloud, Segurança, Open Source, etc.), sinais de hype.
4. Implementar **hot news**: regras + LLM — ex.: mesma história em 5+ fontes, HN top, Reddit ativo, trending GitHub; pesos conforme o exercício.
5. Implementar **Camada 3 — sumarização**: bullets, tema central, consolidar fontes similares (não só copiar manchete).
6. **Resumo semanal** automático com seções: top notícias, trends, releases, IA, open source, cloud/DevOps, security.
7. **Alertas locais** (fase 1): imprimir no terminal e gravar `HOT_NEWS.md` / `weekly-summary.md`.

- _(anexar caminho do código quando existir)_
- _(anexar exemplo de `🚨 HOT NEWS DETECTADA` gerado)_
- _(anexar trecho do resumo semanal gerado)_

### 5.3. Benchmark do agente de notícias (modelos)

Mesmas dimensões, foco em notícias:

| Modelo             | Sumarização | Classificação | Tool calling | Velocidade | VRAM |
| ------------------ | ----------- | ------------- | ------------ | ---------- | ---- |
| Hermes (escolhido) |             |               |              |            |      |
| Qwen               |             |               |              |            |      |
| Llama              |             |               |              |            |      |
| DeepSeek           |             |               |              |            |      |

---

## 🔒 6. Segurança (etapa inicial)

- Só `localhost`; não exponho portas do gateway na internet.
- Sem credenciais reais nem integrações externas sensíveis nesta fase.
- Workspace de testes isolado do restante do disco.

---

## ✅ 7. Critérios de aceite (checklist)

- [ ] OpenClaw operacional localmente com Ollama
- [ ] Hermes integrado (modelo leve se 10.7b não couber na VRAM)
- [ ] Todos os modelos base testados nos 5 cenários
- [ ] GPU local utilizada (métricas com `rocm-smi` documentadas)
- [ ] Tabela comparativa preenchida + modelo recomendado para 8GB
- [ ] Agente de notícias: ingestão + classificação + hype + resumo semanal
- [ ] Evidências: logs, consumo GPU, resumo semanal e alertas gerados

---

## 📎 8. Evidências e anexos (vou completando)

| Evidência            | Arquivo / comando                                                                                                                   | Status                             |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| GPU idle/sob carga   | `rocm-smi`                                                                                                                          |                                    |
| Lista modelos Ollama | `curl .../api/tags`                                                                                                                 | feito na 2.2                       |
| OpenClaw onboarding  | log / print                                                                                                                         |                                    |
| Benchmark por modelo | [resultados/](./resultados/README.md) (`teste1..5/logs` + `respostas`)                                                              | rodar via `scripts/rodar-teste.sh` |
| Tabela + conclusão   | [00-TABELA-CONSOLIDADA.md](./resultados/00-TABELA-CONSOLIDADA.md) · [CONSIDERACOES-FINAIS.md](./resultados/CONSIDERACOES-FINAIS.md) |                                    |
| Resumo semanal       | `weekly-summary.md`                                                                                                                 |                                    |
| Hot news             | `HOT_NEWS.md` ou log                                                                                                                |                                    |
