# Testes de benchmark — `hermes3:8b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/hermes3-8b/`                                                                                          |
| **Modelo Ollama** | `hermes3:8b`                                                                                                      |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh hermes3-8b
```

Estrutura: `resultados/hermes3-8b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh hermes3-8b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh hermes3-8b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/hermes3-8b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/hermes3-8b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/hermes3-8b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:17:47-03:00 |
| Tempo total        | 8 s                       |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 82                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Um agente de IA (Inteligência Artificial) é um sistema ou programa que pode aprender e tomar decisões autônomas baseadas em dados e algoritmos. Ele é treinado para resolver problemas específicos, como reconhecimento facial, análise de sentimentos ou jogar games. Os agentes de IA podem se adaptar e melhorar suas habilidades com o tempo através do aprendizado de máquina, permitindo que eles se tornem cada vez mais eficientes em tarefas autônomas.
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
./scripts/rodar-teste.sh hermes3-8b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh hermes3-8b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/hermes3-8b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/hermes3-8b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/hermes3-8b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:18:21-03:00 |
| Tempo total        | 7 s                       |
| GPU % (pico)       | 98                        |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Para criar uma API REST em Node.js com a rota `/health` usando o Express, você pode seguir os passos abaixo:

1. Instale as dependências necessárias:
```bash
npm init -y
npm install express
````

2. Crie um arquivo chamado `app.js` e adicione o código a seguir:

```javascript
const express = require("express");
const app = express();

// Rota /health
app.get("/health", (req, res) => {
  res.json({ status: "UP" });
});

// Inicialize o servidor na porta 3000
app.listen(3000, () => {
  console.log("API rodando na porta 3000");
});
```

3. Execute o seu aplicativo:

```bash
node app.js
```

Agora você tem uma API REST simples com a rota `/health` que retorna um JSON com o status 'UP' quando acessado.

Você pode testar essa API usando qualquer ferramenta de teste de APIs como Postman ou curl. Acessando `http://localhost:3000/health`, você receberá:

```json
{
  "status": "UP"
}
```

Este exemplo demonstra uma maneira básica de criar um endpoint de saude em sua API REST usando Node.js e Express. Este é apenas o início, e você pode expandir isso para incluir mais funcionalidades ou ajustes conforme necessário.

````

_(Arquivos brutos em `teste2/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 2

_


### Observações — Teste 2

_

## Teste 3 — Tool calling

**Referência:** [Teste 3](../../02-IMPLEMENTACAO.md#teste-3--tool-calling)

**Prompt:**

```text
Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.
````

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh hermes3-8b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh hermes3-8b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/hermes3-8b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/hermes3-8b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/hermes3-8b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:18:54-03:00 |
| Tempo total        | 43 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 58.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

```text
It seems there was an error when trying to read the file. The error message indicates that the specified file does not exist or cannot be accessed.
To resolve this issue, please double-check the file path you provided and make sure it is correct. If the file has been moved or deleted, you will need to update the file path in your code accordingly.
If you are still having trouble locating the correct file, consider checking if there are any permissions issues preventing access to the file. Ensure that your application has the necessary read permissions for the specified file.
Once you have verified and corrected the file path, re-running your code should resolve this error. If the issue persists, please provide more details about your setup, including how you are running the code and the relevant surrounding context if there is any additional logic involved.
It seems there was an error when trying to read the file. The error message indicates that the specified file does not exist or cannot be accessed.
To resolve this issue, please double-check the file path you provided and make sure it is correct. If the file has been moved or deleted, you will need to update the file path in your code accordingly.
If you are still having trouble locating the correct file, consider checking if there are any permissions issues preventing access to the file. Ensure that your application has the necessary read permissions for the specified file.
Once you have verified and corrected the file path, re-running your code should resolve this error. If the issue persists, please provide more details about your setup, including how you are running the code and the relevant surrounding context if there is any additional logic involved.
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
./scripts/rodar-teste.sh hermes3-8b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh hermes3-8b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/hermes3-8b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/hermes3-8b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/hermes3-8b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:20:02-03:00 |
| Tempo total        | 19 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Planejando uma arquitetura de microsserviços para um sistema financeiro requer atenção aos detalhes, com foco na escala, segurança e performance. Vamos considerar os principais componentes do sistema e como eles podem ser desmembrados em microsserviços.

### 1. Autenticação e Autorização (Authentication and Authorization)

- **Serviço de Autenticação**: Gerenciamento de sessões, tokens, e validação de credenciais.
- **Serviço de Autorização**: Definição de permissões baseadas em roles e verificações de acesso.

### 2. Transações Financeiras

- **Serviço de Contas Correntes**: Manipulação de saldos, transações e extratos.
- **Serviço de Transferências**: Processamento de transferências entre contas.
- **Serviço de Cartões de Crédito**: Verificação de saldo, limpeze e cargos.

### 3. Investimentos e Financiamentos

- **Serviço de Negociação**: Compra e venda de ativos financeiros.
- **Serviço de Empréstimos**: Avaliação de crédito e concessão de empréstimos.
- **Serviço de Credenciamento**: Relações comerciais com terceiros.

### 4. Relatórios e Análise

- **Serviço de Análises Financeiras**: Gerenciamento de análises, benchmarking e previsões.
- **Serviço de Relatórios**: Geração de relatórios personalizados e padrão.

### 5. Integração com Terceiros

- **APIs de Pagamentos**: Integrado com serviços de pagamentos externos (ex: PayPal, Stripe).
- **APIs de Dados Abertos**: Acesso a dados públicos para análise (ex: preços de ações).

### Considerações Gerais:

- **Arquitetura de Dados**: Utilize um modelo de base transacional e analítica separada. Considere bancos de dados NoSQL para os processos de análise.
- **Governo de Configuração**: Use centralização ou partições, mas mantenha a capacidade de atualização global dos recursos compartilhados.
- **Segurança**: Implemente medidas de segurança robustas em todos os serviços, incluindo criptografia de dados em repouso e em trânsito, autenticação multifator e monitoramento de intrusões.
- **Observabilidade**: Certifique-s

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
./scripts/rodar-teste.sh hermes3-8b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh hermes3-8b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/hermes3-8b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/hermes3-8b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/hermes3-8b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:20:47-03:00 |
| Tempo total        | 12 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 77                        |
| RAM (used)         | 12Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
This appears to be a comprehensive guide for building an AI-powered news monitoring and summarization system using open-source tools like OpenClaw, Ollama, and various machine learning models. The guide covers:

1. Setting up the environment with specific hardware specifications.
2. Installing and configuring necessary software components such as Ollama, OpenClaw, etc.
3. Comparing different ML models for tasks like summarization, classification, etc.
4. Designing an AI agent that collects news from various sources, classifies them, detects "hot" news, and generates weekly summaries.
5. Integrating the AI agent with local notification systems (logs, terminal, markdown files).
6. Discussing benchmarks and metrics to measure the system's performance.

The goal seems to be creating a localized AI infrastructure for monitoring tech news, which could potentially evolve into a corporate AI operations center or other similar applications. The expected outcome is having a functional local AI stack, a working news monitoring agent, and solid groundwork for various AI applications in different domains.

However, the guide doesn't delve into potential privacy and legal issues that might arise from scraping and analyzing news articles and social media posts. It also lacks details on how to address information overload during the summarization process or how to handle misinformation or biased content in the news sources. Additionally, there's no discussion about scaling this local setup for enterprise use or exploring partnerships with existing tech news aggregators.

In summary, while the guide provides a solid foundation and is quite detailed within its scope, it seems to be missing some broader considerations that would be necessary for real-world application and adoption of such an AI system.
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
| 1     | 100      | 78        | 60.0      | 11s   | ollama   |
| 2     | 100      | 72        | 60.0      | 8s    | ollama   |
| 3     | 100      | 72        | 63.0      | 22s   | openclaw |
| 4     | 100      | 76        | 64.0      | 23s   | ollama   |
| 5     | 100      | 77        | 63.0      | 15s   | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
