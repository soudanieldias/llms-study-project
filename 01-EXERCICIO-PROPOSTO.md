# OpenClaw e Hermes — Exercício proposto

> **Tarefa 01** — Rodar OpenClaw localmente com LLMs locais + comparativo com Hermes

---

## Objetivo

Investigar, instalar, configurar e validar o funcionamento do **OpenClaw** rodando localmente, priorizando o uso de **CPU**, **memória RAM** e **GPU local**, sem depender de APIs externas pagas.

Além dos testes com modelos tradicionais locais, esta tarefa também deverá realizar um **comparativo técnico** utilizando modelos **Hermes**, avaliando especialmente:

- qualidade de **tool calling**;
- aderência a **workflows agentic**;
- **estabilidade**;
- **velocidade**;
- uso de **VRAM**;
- capacidade de seguir **instruções complexas**;
- desempenho em tarefas de **coding**;
- **compatibilidade com OpenClaw**.

O objetivo é validar qual modelo apresenta melhor **custo-benefício** para uso local em uma **RTX 4060 8GB** dentro de cenários de agentes autônomos.

---

## Ambiente de referência

### Hardware disponível

| Componente | Especificação                                   |
| ---------- | ----------------------------------------------- |
| **GPU**    | Gigabyte GeForce RTX 4060 Gaming OC — 8GB GDDR6 |
| **CPU**    | Intel Core i7-14700 — 20 cores / 28 threads     |
| **RAM**    | 32GB DDR5 5600MHz                               |
| **SO**     | Ubuntu 22.04 / 24.04 ou WSL2                    |
| **Driver** | NVIDIA Driver + CUDA funcionando                |

---

## Objetivos específicos da investigação

O desenvolvedor deverá validar:

### OpenClaw

- instalação;
- gateway local;
- execução de agentes;
- tool calling;
- integração com Ollama;
- estabilidade local.

### Modelos locais

Comparar:

- **Qwen**
- **Llama**
- **Mistral**
- **DeepSeek**
- **Hermes**

### Hermes (foco)

Investigar especificamente:

- qualidade em agentic workflows;
- resposta a instruções complexas;
- aderência a tool usage;
- uso de memória;
- velocidade em RTX 4060 8GB;
- compatibilidade com OpenClaw.

---

## Pré-requisitos

### Validar GPU

```bash
nvidia-smi
```

**Critério esperado:** RTX 4060 reconhecida e CUDA funcionando.

### Instalar Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Validar serviço:**

```bash
ollama serve
```

Em outro terminal:

```bash
curl http://localhost:11434/api/tags
```

---

## Modelos obrigatórios da investigação

### Modelos base

```bash
ollama pull qwen2.5-coder:7b
ollama pull mistral:7b
ollama pull llama3.1:8b
ollama pull deepseek-r1:8b
```

### Modelos Hermes (obrigatórios)

**Hermes principal:**

```bash
ollama pull nous-hermes2:10.7b
```

**Alternativa leve para RTX 4060** (caso VRAM seja insuficiente):

```bash
ollama pull hermes3:8b
# ou:
ollama pull nous-hermes2-mistral:7b
```

### Objetivo específico do Hermes

O Hermes deverá ser avaliado por ser amplamente utilizado em:

- agentes autônomos;
- roleplay agentic;
- tool calling;
- workflows multi-agent;
- coding assistants;
- reasoning conversational.

---

## Instalação do OpenClaw

### Instalar Node.js

**Versão recomendada:**

- Node **24**
- ou Node **22.19+**

### Instalar OpenClaw

```bash
npm install -g openclaw@latest
```

Depois:

```bash
openclaw onboard --install-daemon
```

### Durante o onboarding — selecionar

| Campo              | Valor                    |
| ------------------ | ------------------------ |
| **Provider**       | Ollama                   |
| **Base URL**       | `http://127.0.0.1:11434` |
| **Modo**           | Local only               |
| **Modelo inicial** | `qwen2.5-coder:7b`       |

### Configuração do Hermes no OpenClaw

Após validação do OpenClaw:

```bash
openclaw models list --local
```

**Definir Hermes:**

```bash
openclaw models set ollama/nous-hermes2:10.7b
# ou:
openclaw models set ollama/hermes3:8b
```

**Validar:**

```bash
openclaw models status
```

---

## Cenários obrigatórios de benchmark

Todos os modelos deverão executar os **mesmos testes**.

---

### Teste 1 — Conversação básica

**Prompt:**

```text
Explique o que é um agente de IA em até 5 linhas.
```

**Avaliar:**

- tempo;
- fluidez;
- coerência;
- hallucination;
- uso de VRAM.

---

### Teste 2 — Coding

**Prompt:**

```text
Crie uma API REST em Node.js com rota /health usando Express.
```

**Avaliar:**

- qualidade do código;
- organização;
- aderência a padrões;
- velocidade;
- tamanho da resposta.

---

### Teste 3 — Tool calling

**Prompt:**

```text
Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.
```

**Avaliar:**

- capacidade de usar ferramentas;
- estabilidade;
- entendimento contextual;
- autonomia.

---

### Teste 4 — Workflow agentic

**Prompt:**

```text
Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.
```

**Avaliar:**

- raciocínio;
- planejamento;
- memória contextual;
- organização da resposta.

---

### Teste 5 — Long context

**Prompt:** inserir grande quantidade de texto/documentação.

**Avaliar:**

- degradação;
- consumo RAM;
- truncamento;
- velocidade.

---

## Comparativo obrigatório

### Tabela final

| Modelo               | VRAM | RAM | Velocidade | Coding | Tool calling | Agentes | Qualidade geral | Observações |
| -------------------- | ---- | --- | ---------- | ------ | ------------ | ------- | --------------- | ----------- |
| `qwen2.5-coder:7b`   |      |     |            |        |              |         |                 |             |
| `mistral:7b`         |      |     |            |        |              |         |                 |             |
| `llama3.1:8b`        |      |     |            |        |              |         |                 |             |
| `deepseek-r1:8b`     |      |     |            |        |              |         |                 |             |
| `nous-hermes2:10.7b` |      |     |            |        |              |         |                 |             |
| `hermes3:8b`         |      |     |            |        |              |         |                 |             |

---

## Hipótese principal da investigação

Validar se os modelos **Hermes** possuem vantagens em:

- comportamento agentic;
- tool calling;
- workflows complexos;
- conversação natural;
- automação;
- coding assistido.

**Comparar diretamente com:** Qwen, DeepSeek, Llama.

---

## Métricas obrigatórias

Durante todos os testes:

```bash
nvidia-smi -l 1
```

Também:

```bash
htop
free -h
```

**Registrar:**

- pico de VRAM;
- pico de RAM;
- temperatura GPU;
- tokens/s;
- travamentos;
- swap usage.

---

## Segurança

Nesta etapa inicial:

- não expor portas externas;
- usar **localhost**;
- não conectar ferramentas externas;
- não usar credenciais reais;
- isolar workspace de testes.

---

## Critérios de aceite (Etapa 1)

A tarefa será considerada concluída quando:

- [ ] OpenClaw operacional localmente
- [ ] Ollama funcional
- [ ] Hermes integrado
- [ ] Todos os modelos testados
- [ ] GPU local utilizada
- [ ] Comparativo técnico entregue
- [ ] Melhor modelo recomendado para **RTX 4060 8GB**

---

## Resultado esperado (Etapa 1)

Ao final desta investigação, o time deverá possuir:

- stack funcional **local-first**;
- entendimento do comportamento do OpenClaw;
- benchmark entre modelos locais;
- validação real do Hermes para agentes;
- definição do melhor modelo local para workflows agentic;
- análise de viabilidade para evolução futura com:
  - multi-agent;
  - coding agents;
  - automação;
  - desktop agents;
  - browser agents;
  - pipelines autônomos.

---

# Etapa 2 — Agente de notícias de tecnologia

> **Tarefa 01 (continuação)** — OpenClaw + LLMs locais + Hermes + **Agente de Notícias Tech**

---

## Objetivo

Investigar, instalar, configurar e validar uma stack **local-first** de agentes de IA utilizando:

- **OpenClaw**
- **Ollama**
- LLMs locais
- **Hermes**
- workflows agentic
- automação de notícias de tecnologia

O objetivo principal é validar a capacidade da máquina em executar agentes localmente utilizando CPU, RAM e GPU própria, reduzindo ao máximo dependências externas.

Esta etapa também deverá incluir a criação de um **Agente especializado em notícias de tecnologia**, que deverá:

- ler notícias de tecnologia automaticamente;
- resumir notícias relevantes;
- gerar um **resumo semanal**;
- identificar notícias quentes (**hot news**);
- detectar assuntos altamente repercutidos;
- enviar alertas em tempo real/local;
- operar **local-first**;
- usar LLM local para sumarização e classificação.

---

## Ambiente de referência (Etapa 2)

| Componente | Especificação                     |
| ---------- | --------------------------------- |
| **GPU**    | Gigabyte RTX 4060 Gaming OC — 8GB |
| **CPU**    | Intel Core i7-14700               |
| **RAM**    | 32GB DDR5                         |
| **SO**     | Ubuntu 22/24 ou WSL2              |

---

## Objetivos específicos (Etapa 2)

### OpenClaw

- instalação;
- gateway;
- agentes;
- ferramentas;
- workflows;
- integração Ollama.

### LLMs locais

Comparativo entre: **Qwen**, **Llama**, **DeepSeek**, **Mistral**, **Hermes**.

### Agente de notícias

Construir um agente capaz de:

- consumir feeds de tecnologia;
- resumir notícias;
- classificar relevância;
- detectar tendências;
- identificar notícias virais;
- enviar alertas.

---

## Arquitetura esperada

### Stack principal

| Camada          | Tecnologia            |
| --------------- | --------------------- |
| Agentes         | OpenClaw              |
| LLM local       | Ollama                |
| Modelos         | Hermes / Qwen / Llama |
| Scheduler       | Cron / Node Scheduler |
| Coleta notícias | RSS / APIs / scraping |
| Banco opcional  | SQLite                |
| Interface       | OpenClaw Gateway      |
| Monitoramento   | logs locais           |

---

## Instalação base (Etapa 2)

### Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Modelos obrigatórios

```bash
ollama pull qwen2.5-coder:7b
ollama pull mistral:7b
ollama pull llama3.1:8b
ollama pull deepseek-r1:8b
ollama pull nous-hermes2:10.7b
```

**Alternativas leves:**

```bash
ollama pull hermes3:8b
ollama pull nous-hermes2-mistral:7b
```

### OpenClaw

```bash
npm install -g openclaw@latest
openclaw onboard --install-daemon
```

| Campo    | Valor                    |
| -------- | ------------------------ |
| Provider | Ollama                   |
| Base URL | `http://127.0.0.1:11434` |
| Modo     | Local only               |

---

## Agente de notícias de tecnologia

### Objetivo do agente

Criar um agente especializado em **monitoramento de notícias de tecnologia**.

### Funcionalidades obrigatórias

#### 1. Coletar notícias automaticamente

**Fontes sugeridas:**

| Fonte                | Tipo         |
| -------------------- | ------------ |
| Hacker News          | API          |
| TechCrunch           | RSS          |
| Ars Technica         | RSS          |
| The Verge            | RSS          |
| Wired                | RSS          |
| GitHub Trending      | scraping/API |
| Reddit r/programming | RSS/API      |
| Reddit r/artificial  | RSS/API      |
| Dev.to               | RSS          |
| Lobsters             | RSS          |

---

### Estratégia recomendada

#### Camada 1 — Ingestão

Responsável por:

- consumir RSS;
- coletar artigos;
- salvar links;
- evitar duplicidade.

**Tecnologias sugeridas:** Node.js, Python, feedparser, rss-parser.

#### Camada 2 — Classificação

O LLM deverá:

- classificar relevância;
- identificar categoria;
- detectar hype;
- detectar tendências.

**Categorias sugeridas:** IA, DevOps, Cloud, Segurança, Open Source, Startups, Big Tech, Programação, Infraestrutura, Hardware.

#### Camada 3 — Sumarização

O LLM local deverá:

- resumir notícias;
- consolidar múltiplas fontes;
- identificar tema central;
- gerar bullet points.

---

### Teste obrigatório — Resumo semanal

O sistema deverá gerar automaticamente: **Resumo semanal de tecnologia**.

**Formato esperado:**

- Top notícias da semana;
- Principais trends;
- Releases importantes;
- Novidades IA;
- Open source;
- Cloud/DevOps;
- Security.

**Critério obrigatório do resumo**

O resumo **não** deve ser apenas copiar manchetes. O agente deverá:

- correlacionar notícias;
- identificar impacto;
- detectar tendências repetidas;
- consolidar assuntos similares.

---

### Hot news detection

**Objetivo:** identificar notícias “quentes”.

**Exemplos:**

- OpenAI lançou novo modelo;
- vazamento grande;
- CVE crítica;
- nova IA viral;
- queda global cloud;
- anúncio NVIDIA;
- nova versão Kubernetes;
- movimentação grande mercado IA.

**Estratégia — monitorar frequência**

Detectar:

- mesma notícia em múltiplas fontes;
- crescimento rápido;
- repetição em comunidades.

**Indicadores de hype**

| Critério                | Peso  |
| ----------------------- | ----- |
| Apareceu em 5+ fontes   | alto  |
| Trending GitHub         | médio |
| Reddit alta atividade   | alto  |
| Hacker News top ranking | alto  |
| Envolve OpenAI/NVIDIA   | médio |
| Repercussão IA          | alto  |

**Resultado esperado**

```text
🚨 HOT NEWS DETECTADA
```

**Exemplo:**

> 🚨 OpenAI anuncia novo modelo multimodal com contexto de 10M tokens.
>
> **Impacto:**
>
> - potencial ruptura em agentes long-context;
> - aumento da competição com Anthropic;
> - possível impacto em RAG tradicional.

---

### Estratégia de notificação

**Primeira etapa** — implementar localmente:

- logs;
- terminal;
- dashboard;
- arquivo markdown.

**Segunda etapa (opcional)** — investigar integração com:

- Telegram;
- Discord;
- WhatsApp;
- Slack;
- e-mail.

---

### Arquitetura do agente de notícias

**Fluxo esperado:**

```text
RSS/API → Ingestão → Normalização → LLM local → Classificação
    → Detecção de hype → Resumo → Alertas
```

### Modelo recomendado para o agente

**Melhor candidato esperado:** testar **Hermes** como principal.

**Motivo:**

- boa conversação;
- bom tool calling;
- excelente sumarização;
- boa aderência agentic.

**Comparar contra:** Qwen, DeepSeek, Llama.

---

## Benchmark obrigatório (notícias)

| Modelo   | Sumarização | Classificação | Tool calling | Velocidade | VRAM |
| -------- | ----------- | ------------- | ------------ | ---------- | ---- |
| Hermes   |             |               |              |            |      |
| Qwen     |             |               |              |            |      |
| Llama    |             |               |              |            |      |
| DeepSeek |             |               |              |            |      |

---

## Métricas obrigatórias (Etapa 2)

```bash
nvidia-smi -l 1
htop
free -h
```

**Registrar:** uso GPU, uso RAM, temperatura, tokens/s, estabilidade, swap.

---

## Entregáveis obrigatórios

### Infraestrutura

- OpenClaw funcional;
- Ollama funcional;
- modelos locais instalados.

### Benchmark

- comparativo completo entre modelos.

### Agente de notícias

- código do agente;
- arquitetura;
- scheduler;
- pipeline de ingestão;
- pipeline de sumarização;
- sistema de hot news.

### Evidências

- screenshots;
- logs;
- consumo GPU;
- resumo semanal gerado;
- alertas gerados.

---

## Critérios de aceite (Etapa 2)

- [ ] OpenClaw rodando localmente
- [ ] Hermes integrado
- [ ] Agente de notícias funcionando
- [ ] Resumo semanal gerado automaticamente
- [ ] Hot news detectadas
- [ ] GPU local utilizada
- [ ] Comparativo técnico entregue
- [ ] Melhor modelo definido para agentes de notícias

---

## Resultado esperado (Etapa 2)

Ao final desta investigação, o time deverá possuir:

- stack **local-first** de IA;
- ambiente agentic funcional;
- sistema de monitoramento de notícias;
- benchmark de modelos locais;
- validação do Hermes;
- base para:
  - agentes autônomos;
  - automação corporativa;
  - copilots locais;
  - observabilidade IA;
  - multi-agent systems;
  - AI operations center.
