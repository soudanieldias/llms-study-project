# Testes de benchmark — `deepseek-r1:8b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/deepseek-r1-8b/`                                                                                      |
| **Modelo Ollama** | `deepseek-r1:8b`                                                                                                  |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh deepseek-r1-8b
```

Estrutura: `resultados/deepseek-r1-8b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh deepseek-r1-8b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh deepseek-r1-8b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                          |
| ------------- | ---------------------------------------------------------------- |
| Log unificado | `resultados/deepseek-r1-8b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/deepseek-r1-8b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/deepseek-r1-8b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:10:22-03:00 |
| Tempo total        | 21 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 55.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Thinking...
Hmm, o usuário está pedindo uma explicação bem concisa sobre o conceito de agente de IA, limitando a resposta a no máximo 5 linhas.

Parece que ele quer uma definição rápida e objetiva, talvez para ter uma noção básica ou para contextualizar algum projeto. A pergunta é direta, então provavelmente ele já tem um conhecimento intermediário de IA mas precisa de um resumo conciso.

Vou focar em explicar o essencial: que é um programa autônomo, que percebe o ambiente, tem objetivos e age para alcançá-los. É importante mencionar exemplos concretos como sistemas de reservas e carros autônomos para ilustrar, mas sem exagerar na explicação porque o usuário pediu brevidade.

Ah, e preciso lembrar de incluir a parte sobre raciocínio e tomada de decisão, porque é uma característica fundamental dos agentes de IA. Mas manter o tom simples e evitar jargões técnicos excessivos, já que é uma explicação introdutória.
...done thinking.

Um agente de IA é um programa autônomo que percebe seu ambiente por meio de sensores, tem objetivos e age sobre o ambiente por meio de atuadores para alcançá-los. Ele utiliza raciocínio e tomada de decisão para agir de forma inteligente, como um sistema de reservas de hotel ou um carro autônomo.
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
./scripts/rodar-teste.sh deepseek-r1-8b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh deepseek-r1-8b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                          |
| ------------- | ---------------------------------------------------------------- |
| Log unificado | `resultados/deepseek-r1-8b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/deepseek-r1-8b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/deepseek-r1-8b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:11:09-03:00 |
| Tempo total        | 23 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Thinking...
Vamos criar uma API REST simples em Node.js usando Express. A rota será /health e deve responder com um status 200 OK e um JSON indicando que o serviço está saudável.

Passos:
1. Importar o Express.
2. Criar um aplicativo Express.
3. Definir uma rota GET para /health.
4. No handler da rota, enviar uma resposta JSON com status 200.
5. Opcional: Iniciar o servidor em uma porta.

Vamos também considerar o uso de um gerenciador de pacotes para inicializar o projeto e instalar o Express.

Primeiro, certifique-se de ter o Node.js instalado.

Crie uma pasta para o projeto e abra o terminal naquela pasta.

Inicialize um projeto Node.js:

```bash
npm init -y
````

Instale o Express:

```bash
npm install express
```

Agora, crie um arquivo `index.js` e adicione o código:

```javascript
const express = require("express");
const app = express();
const PORT = process.env.PORT || 3000;

// Rota para /health
app.get("/health", (req, res) => {
  res.status(200).json({ status: "ok" });
});

// Iniciar o servidor
app.listen(PORT, () => {
  console.log(`Servidor rodando na porta ${PORT}`);
});
```

Este código define um endpoint GET em /health que retorna um JSON { "status": "ok" } com status 200.

Para testar, pode-se usar um cliente HTTP, como curl:

```bash
curl http://localhost:3000/health
```

A resposta deve ser:

```json
{ "status": "ok" }
```

E o status HTTP 200.

Isso é um ponto de partida básico. Em um ambiente de produção, você pode querer adicionar mais funcionalidades, como tratamento de erros, logs, etc.
...done thinking.

Vamos criar uma API REST simples em Node.js usando Express com uma rota `/health` para verificar o status do servidor.

### Passo a passo:

1. **Inicializar o projeto e instalar o Express:**

   ```bash
   npm init -y
   npm install express
   ```

2. **Criar o arquivo `index.js`:**

```javascript
const express = require('express');
const app = express();
const PORT = process.env.PORT || 3000;

// Rota GET /health
app.get('/health', (req, re

… _(truncado)_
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
./scripts/rodar-teste.sh deepseek-r1-8b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh deepseek-r1-8b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                          |
| ------------- | ---------------------------------------------------------------- |
| Log unificado | `resultados/deepseek-r1-8b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/deepseek-r1-8b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/deepseek-r1-8b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:11:58-03:00 |
| Tempo total        | 7 s                       |
| GPU % (pico)       | 7                         |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 53.0 °C                   |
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
./scripts/rodar-teste.sh deepseek-r1-8b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh deepseek-r1-8b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                          |
| ------------- | ---------------------------------------------------------------- |
| Log unificado | `resultados/deepseek-r1-8b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/deepseek-r1-8b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/deepseek-r1-8b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:12:31-03:00 |
| Tempo total        | 117 s                     |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 62.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Thinking...
Vamos planejar uma arquitetura de microsserviços para um sistema financeiro escalável. O sistema deve ser capaz de lidar com transações, contas, usuários, relatórios, etc. Vamos considerar que a aplicação será desenvolvida em Java e usará tecnologias como Spring Boot, Spring Cloud, Docker e Kubernetes para escalabilidade.

Principais requisitos:
1. Escalabilidade horizontal: capacidade de adicionar instâncias de servidor para lidar com mais carga.
2. Alta disponibilidade: os serviços devem ser tolerantes a falhas.
3. Confiabilidade: transações financeiras precisam ser processadas de forma confiável.
4. Segurança: proteção contra ataques e garantia de integridade dos dados.
5. Monitoramento: fácil de monitorar e depurar.

Componentes principais:

1. **Registário de Serviços (Service Registry)**: Usaremos o Netflix Eureka para descoberta de serviços.
2. **Gerenciador de Configuração Distribuído**: Spring Cloud Config para manter as configurações centralizadas.
3. **Contêiner de Eventos (Event Container)**: Para lidar com eventos de forma confiável, podemos usar o Spring Cloud Stream com Kafka ou RabbitMQ.
4. **Armazenamento de Dados**: Cada microsserviço terá seu próprio banco de dados (esquema de banco de dados separado) para garantir independência.
5. **API Gateway**: Gerenciará as requisições dos clientes, roteando-as para os microsserviços apropriados e fornecendo uma camada de abstração.
6. **Service Mesh**: Para comunicação segura e confiável entre serviços, podemos usar o Istio ou Linkerd.

Microsserviços:

1. **auth-service**: Autenticação e autorização de usuários.
2. **account-service**: Gerenciamento de contas (saldo, histórico, etc.).
3. **transaction-service**: Processamento de transações (transferências, débitos, créditos).
4. **user-service**: Gerenciamento de informações dos usuários (pode ser mais focado em dados do usuário).
5. **report-service**: Geração de relatórios (extratos, listas, etc.).
6. **notification-service**: Envio de notifi

… _(truncado)_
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
./scripts/rodar-teste.sh deepseek-r1-8b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh deepseek-r1-8b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                          |
| ------------- | ---------------------------------------------------------------- |
| Log unificado | `resultados/deepseek-r1-8b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/deepseek-r1-8b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/deepseek-r1-8b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:14:54-03:00 |
| Tempo total        | 144 s                     |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 63.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
Thinking...
We are going to build an agent that monitors technology news and provides a weekly summary and hot news alerts.
 We'll use OpenClaw for the LLM and Ollama for local model execution.

 Steps:
 1. Set up the environment (Ollama, OpenClaw, and necessary models).
 2. Define the news sources and ingestion strategy.
 3. Design the agent's workflow (ingest, classify, summarize, detect hot news, alert).
 4. Implement the agent using Node.js (or Python) and OpenClaw for the LLM.
 5. Schedule the agent to run periodically (e.g., daily) to generate the weekly summary and check for hot news.

 We'll focus on the Node.js implementation using OpenClaw's API.

 Let's break down the tasks:

 Task 1: Environment Setup

   - Install Ollama and pull the desired model (Hermes or others).
   - Install OpenClaw and configure it to use Ollama.

 Task 2: News Ingestion

   - We'll use RSS feeds and APIs for news sources.
   - We'll use a library like `rss-parser` for RSS and `node-fetch` for HTTP requests.

 Task 3: Agent Workflow

   - The agent will:
        a. Fetch news from multiple sources.
        b. Normalize the data (title, link, content, source, date).
        c. Use the LLM to classify the news (relevance, category, hype level) and summarize.
        d. Check for hot news (using frequency and impact criteria) and generate alerts.
        e. Generate a weekly summary (if it's the end of the week).

   - We'll use OpenClaw's API to call the LLM.

 Task 4: Implementation

   - We'll create a Node.js script that runs the agent.

 Task 5: Scheduling

   - We can use `node-cron` to schedule the agent.

 Let's write the code step by step.

 Note: We'll use the `openai` package to interact with OpenClaw, but note that OpenClaw uses its own API which is similar to OpenAI's API.

 First, we need to set up OpenClaw and Ollama.

   - Ollama: `curl -fsSL https://ollama.com/install.sh | sh`
   - Then pull the model: `ollama pull nous-hermes2:107b` (or a smaller model if needed)



… _(truncado)_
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
| 1     | 100      | 82        | 55.0      | 21s   | ollama   |
| 2     | 100      | 82        | 57.0      | 23s   | ollama   |
| 3     | 7        | 82        | 53.0      | 7s    | openclaw |
| 4     | 100      | 82        | 62.0      | 117s  | ollama   |
| 5     | 100      | 82        | 63.0      | 144s  | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
