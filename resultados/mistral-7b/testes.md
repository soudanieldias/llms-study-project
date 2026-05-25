# Testes de benchmark — `mistral:7b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/mistral-7b/`                                                                                          |
| **Modelo Ollama** | `mistral:7b`                                                                                                      |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh mistral-7b
```

Estrutura: `resultados/mistral-7b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh mistral-7b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh mistral-7b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/mistral-7b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/mistral-7b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/mistral-7b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:00:58-03:00 |
| Tempo total        | 95 s                      |
| GPU % (pico)       | 98                        |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 53.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Um agente de inteligência artificial (IA) é uma unidade autónoma capaz de tomar decisões e ações no mundo real, com base na informação disponível e a sua programação, para atingir determinados objetivos.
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
./scripts/rodar-teste.sh mistral-7b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh mistral-7b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/mistral-7b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/mistral-7b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/mistral-7b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:02:58-03:00 |
| Tempo total        | 10 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 74                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Para criar uma API REST em Node.js com a rota `/health` usando o framework Express, siga os passos abaixo:

1. Primeiro, certifique-se de ter o Node.js e o NPM instalados no seu sistema. Você pode baixar o Node.js do site oficial (https://nodejs.org/) e o NPM vem junto com a instalação do Node.js.

2. Crie um novo diretório para o projeto:

```bash
mkdir health-api && cd health-api
````

3. Inicie um novo projeto do Express usando o comando `npm init` e siga as instruções na tela.

4. Instale a biblioteca express utilizando o comando:

```bash
npm install express
```

5. Agora, crie um arquivo chamado `app.js` e adicione o seguinte código para importar e iniciar o Express:

```javascript
const express = require("express");
const app = express();

// Utilizando a rota /health
app.get("/health", (req, res) => {
  res.status(200).send({ message: "OK" });
});

// Iniciar o servidor
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
```

6. Agora, para testar a sua API REST, execute o seguinte comando no terminal:

```bash
node app.js
```

7. Você pode agora acessar a rota `/health` em um navegador ou utilizando uma ferramenta como `curl`. Utilize este link para acessar a rota no seu navegador: `http://localhost:3000/health`. Você deverá ver a resposta:

```json
{
  "message": "OK"
}
```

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
./scripts/rodar-teste.sh mistral-7b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh mistral-7b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/mistral-7b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/mistral-7b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/mistral-7b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:03:34-03:00 |
| Tempo total        | 26 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 74                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

```text
This is a guide for an assistant named Leia, which was designed to help its user. The guide covers various aspects of how the assistant should interact with its user and the environment it operates in. Here's a summary:
1. **Interaction Guidelines**: Provides rules for friendly and helpful communication with the user, such as using appropriate language, not repeating information unnecessarily, and showing empathy when necessary.
2. **Handling User Requests**: Outlines how to handle different types of requests, like answering questions, providing explanations, making suggestions, and performing actions. It also explains how to ask for clarification when needed.
3. **Personalization**: Encourages the assistant to personalize its responses by using the user's name, remembering previous conversations, and adapting its responses based on the user's preferences and context.
4. **Error Handling**: Explains how to handle errors gracefully, provide explanations for mistakes, and offer solutions when possible. It also suggests being proactive in detecting and correcting potential issues before they affect the user.
5. **Feedback Mechanism**: Emphasizes the importance of gathering feedback from the user to continuously improve its performance and meet their needs more effectively.
6. **Continuous Learning**: Encourages the assistant to learn from every interaction with the user, whether successful or not, in order to improve over time and become more helpful.
7. **Privacy and Security**: Highlights the importance of respecting the user's privacy by protecting their personal information, following best practices for data security, and being transparent about how their data is used and stored.
8. **Proactive Assistance**: Encourages the assistant to anticipate the user's needs and offer proactive suggestions or solutions without being asked explicitly, making the user's experience more seamless and efficient.
9. **Collaboration with Other Systems**: Outlines how the assistant sh

… _(truncado)_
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
./scripts/rodar-teste.sh mistral-7b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh mistral-7b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/mistral-7b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/mistral-7b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/mistral-7b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:04:26-03:00 |
| Tempo total        | 19 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 74                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Para desenvolver uma arquitetura de microsserviços escalável para um sistema financeiro, considere as seguintes etapas:

1. Identificar os serviços básicos que são necessários para o seu sistema financeiro:
   - Conta Bancária
   - Transferência de dinheiro
   - Cheque
   - Cartão de crédito
   - Investimentos
   - Seguros
   - Empréstimos
   - etc.

2. Divida cada serviço em múltiplas APIs REST ou gRPC, dependendo das suas necessidades e preferências. Cada API deve ser responsável por uma funcionalidade específica e deve ter um contrato de API bem definido para garantir a interoperabilidade entre os serviços.

3. Utilize tecnologias adequadas para o desenvolvimento de cada serviço:
   - Java, Kotlin ou Go para o back-end
   - React, Angular ou Vue.js para o front-end
   - PostgreSQL, MongoDB ou outra solução de banco de dados como Cassandra para armazenamento de dados
   - Kubernetes e Docker para implantação e orquestração de containerização
   - Apache Kafka para mensageria assíncrona entre os serviços

4. Crie um serviço API Gateway centralizado que atua como entrada única para todo o sistema, redirecionando as solicitações adequadas a cada serviço específico em tempo real. O API Gateway também pode ser responsável por implementar políticas de segurança e autenticação de usuário ao longo do processo de solicitação, bem como agregação de dados provenientes dos vários serviços para fornecer uma experiência mais unificada para o usuário final.

5. Para garantir a escalabilidade e a alta disponibilidade, utilize técnicas como load balancing, auto-escaling e failover, além de monitorar os serviços constantemente para detecção precoce de problemas potenciais.

6. Implemente testes unitários, funcionais e de integração nos diferentes serviços, além de realizar regularmente testes em ambiente de produção para garantir a estabilidade do sistema.

7. Use uma abordagem de DevOps para implementar o desenvolvimento contínuo e implantação contínua, automatizando todos os proc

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
./scripts/rodar-teste.sh mistral-7b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh mistral-7b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                      |
| ------------- | ------------------------------------------------------------ |
| Log unificado | `resultados/mistral-7b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/mistral-7b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/mistral-7b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:05:10-03:00 |
| Tempo total        | 26 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 74                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 58.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
Para a realização deste projeto, você precisará seguir os passos abaixo para instalação e configuração de cada componente:

1. **Instalação do Ollama**: Primeiro, você precisa instalar o Ollama na sua máquina local. Você pode fazer isso através do comando `npm install -g ollama`. Depois disso, inicie a execução do Ollama utilizando `ollama onboard --install-daemon`.
2. **Configuração do OpenClaw**: Em seguida, você precisa configurar o OpenClaw para trabalhar com o Ollama. Para isso, execute `npm install -g openclaw@latest` e depois `openclaw onboard --install-daemon`. Neste momento, configure as opções a seguir:
   - Provider: Ollama
   - Base URL: `http://127.0.0.1:11434`
   - Modo: Local only

3. **Criação do agente de notícias**: Para criar o agente, você precisa seguir a estratégia sugerida acima:
   - Camada 1 — Ingestão: Consumindo RSS ou APIs, coletando artigos e salvar links. Utilize Node.js, Python, feedparser, rss-parser ou outras bibliotecas de sua preferência.
   - Camada 2 — Classificação: Use um modelo linguístico para classificar a relevância dos artigos, identificar categorias e detectar tendências. Utilize o melhor candidato definido no arquivo (esperado ser o Hermes).
   - Camada 3 — Sumarização: Utilize um modelo linguístico para resumir as notícias. Para isso, utilize novamente o melhor candidato definido anteriormente (esperado ser o Hermes).
   - Estratégia de Hot News Detection: Implemente uma estratégia para identificar notícias "quentes" utilizando a frequência das mesmas em várias fontes.
   - Estratégia de Notificação: Inicie com logs, terminal e dashboard locais e, opcionalmente, explore integrações com Telegram, Discord, WhatsApp, Slack e e-mail.

4. **Benchmark**: Realize um benchmark entre os modelos linguísticos para avaliar sua performance nos tópicos de sumarização, classificação e tool calling.
5. **Entregáveis obrigatórios**: Após o processo de desenvolvimento, você precisa entregar as seguintes partes:
   - Infraestrutura: O Ope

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
| 1     | 98       | 75        | 53.0      | 95s   | ollama   |
| 2     | 100      | 74        | 56.0      | 10s   | ollama   |
| 3     | 100      | 74        | 56.0      | 26s   | openclaw |
| 4     | 100      | 74        | 57.0      | 19s   | ollama   |
| 5     | 100      | 74        | 58.0      | 26s   | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
