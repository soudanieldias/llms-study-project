# Testes de benchmark — `llama3.1:8b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/llama3.1-8b/`                                                                                         |
| **Modelo Ollama** | `llama3.1:8b`                                                                                                     |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh llama3.1-8b
```

Estrutura: `resultados/llama3.1-8b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh llama3.1-8b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh llama3.1-8b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                       |
| ------------- | ------------------------------------------------------------- |
| Log unificado | `resultados/llama3.1-8b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/llama3.1-8b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/llama3.1-8b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:06:04-03:00 |
| Tempo total        | 58 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 80                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 54.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Um agente de Inteligência Artificial (IA) é uma entidade programada para executar tarefas específicas, interagir com seu ambiente e adaptar-se a novas informações ou situações. Isso inclui tomar decisões baseadas em algoritmos e aprendizado de máquina. Aguardamos por feedbacks!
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
./scripts/rodar-teste.sh llama3.1-8b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh llama3.1-8b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                       |
| ------------- | ------------------------------------------------------------- |
| Log unificado | `resultados/llama3.1-8b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/llama3.1-8b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/llama3.1-8b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:07:29-03:00 |
| Tempo total        | 7 s                       |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 80                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 54.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Aqui está um exemplo de como criar uma API REST em Node.js utilizando Express e a rota `/health` para verificar o estado da aplicação.

```javascript
const express = require('express');
const app = express();
const port = 3000;

app.use(express.json()); // Utilizar corpo da requisição json

// Rota de verificação do status da aplicação
app.get('/health', (req, res) => {
    res.status(200).json({
        status: 'online',
        message: 'A aplicação está funcionando'
    });
});

app.listen(port, () => {
    console.log(`API escutando na porta ${port}`);
});
````

Neste exemplo, o arquivo `server.js` cria um novo servidor com Express no endereço `localhost:3000`. A rota `/health` é utilizada para enviar uma requisição GET e verificar se a aplicação está funcionando.

Para testar essa API, você pode utilizar ferramentas como Postman ou cURL. Por exemplo:

```bash
# Utilizando o comando cURL
curl -X GET http://localhost:3000/health

# Utilizando Postman
GET http://localhost:3000/health
```

A resposta esperada é um JSON com status 200 e mensagem de que a aplicação está funcionando.

Você pode adicionar mais rotas e recursos conforme necessário para sua API.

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
./scripts/rodar-teste.sh llama3.1-8b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh llama3.1-8b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                       |
| ------------- | ------------------------------------------------------------- |
| Log unificado | `resultados/llama3.1-8b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/llama3.1-8b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/llama3.1-8b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:08:01-03:00 |
| Tempo total        | 24 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 80                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

```text
It seems like the code you provided is a snippet of a larger project, possibly related to natural language processing or AI assistants. The error message suggests that there's an issue with the `sessions_history` function call.
To troubleshoot this issue, I would recommend checking the following:
1. Ensure that the `sessionKey` argument has all required properties.
2. Verify that the `includeTools` and `limit` arguments are correct.
3. Check if the `sessions_history` function is correctly implemented and registered in the project.
4. Look for any relevant documentation or code comments to understand how this function is supposed to work.
If none of these steps help, please provide more context about the project and the specific issue you're facing, and I'll do my best to assist you further.
It seems like the code you provided is a snippet of a larger project, possibly related to natural language processing or AI assistants. The error message suggests that there's an issue with the `sessions_history` function call.
To troubleshoot this issue, I would recommend checking the following:
1. Ensure that the `sessionKey` argument has all required properties.
2. Verify that the `includeTools` and `limit` arguments are correct.
3. Check if the `sessions_history` function is correctly implemented and registered in the project.
4. Look for any relevant documentation or code comments to understand how this function is supposed to work.
If none of these steps help, please provide more context about the project and the specific issue you're facing, and I'll do my best to assist you further.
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
./scripts/rodar-teste.sh llama3.1-8b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh llama3.1-8b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                       |
| ------------- | ------------------------------------------------------------- |
| Log unificado | `resultados/llama3.1-8b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/llama3.1-8b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/llama3.1-8b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:08:51-03:00 |
| Tempo total        | 20 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 80                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Uma arquitetura de microsserviços para um sistema financeiro escalável deve ser projetada para lidar com as necessidades complexas e regulamentares desse tipo de sistema, priorizando a segurança, estabilidade e escalabilidade. Aqui está uma visão geral do que poderia ser planejado:

### 1. Identificação dos Microsserviços

Um sistema financeiro pode ser dividido em várias funcionalidades que podem ser tratadas como microsserviços independentes para fins de desenvolvimento, implantação e manutenção. Alguns exemplos incluem:
- **Microsserviço de Autenticação**: Responsável pela gestão de usuários e autenticação.
- **Microsserviço de Contas Correntes**: Gerencia contas bancárias, operações bancárias básicas (saque, depósito).
- **Microsserviço de Pagamentos**: Facilita transferências entre contas correntes.
- **Microsserviço de Cartões**: Geração e gerenciamento de cartões de crédito/débito.
- **Microsserviço de Relatórios Financeiros**: Produz relatórios sobre movimentações financeiras.
- **Microsserviço de Segurança Transacional**: Monitora e protege contra tentativas de fraude ou violação.

### 2. Escolha da Arquitetura

- **Mensagem Baseada em Eventos (Event Sourcing)**: Permitir que os microsserviços sejam notificados sobre eventos significativos no sistema, facilitando a integração e o tratamento de transações.

- **Distributed Transactions**: Utilizar mecanismos de gerenciamento de transação distribuída para garantir que operações complexas (por exemplo, transferências entre contas) sejam completadas ou revertidas em caso de falha.

### 3. Serviços de Comunicação

- **API Gateway**: Um ponto de entrada centralizado para lidar com requisições de clientes, desacoplar os microsserviços e implementar autenticação.

- **Serviço de Notificação (Event Bus)**: Fornecer uma camada de comunicação entre os microsserviços.

### 4. Armazenamento

- **Banco de Dados Relacional**: Para armazenar dados estruturados como contas, transações e históricos financeiros.

- **Ar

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
./scripts/rodar-teste.sh llama3.1-8b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh llama3.1-8b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                       |
| ------------- | ------------------------------------------------------------- |
| Log unificado | `resultados/llama3.1-8b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/llama3.1-8b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/llama3.1-8b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:09:36-03:00 |
| Tempo total        | 18 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 80                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
A partir da descrição detalhada das etapas e objetivos, podemos compilar os seguintes passos para implementar um sistema de agente de notícias de tecnologia usando LLMs locais:

1. **Etapas:**

   - Etapa 1: Instalar OpenClaw e Ollama, comparar modelos (Qwen, Llama, DeepSeek, Mistral) e determinar o melhor candidato para agente de notícias.

   - Etapa 2: Implementar um agente que colete notícias automaticamente, classifique relevância, identifique hype, gera resumo semanal e alertas.

2. **Arquitetura:**

   - Camada 1: Ingestão de notícias (RSS/API, scraping);
   - Camada 2: Classificação e identificação de hype;
   - Camada 3: Sumarização e geração de resumo semanal.

   - O LLM local será responsável por realizar essas tarefas.

3. **Tecnologias:**

   - Node.js para ingestão e processamento de notícias;
   - Python para auxiliar na classificação e sumarização (opcional);
   - Feedparser ou rss-parser para consumo de RSS;
   - LLM local escolhido (Qwen, Llama, DeepSeek, Hermes) para realizar tarefas agentic.

4. **Estratégias:**

   - Monitoramento de frequência das notícias;
   - Detecção de hype através de critérios como número de fontes e tendências em GitHub.

5. **Entregáveis:**

   - Infraestrutura funcional para OpenClaw, Ollama e modelos locais;
   - Benchmark completo dos modelos comparecidos;
   - Código do agente de notícias;
   - Arquitetura e pipeline da aplicação;
   - Evidências de consumo GPU, logs e resumos gerados.

6. **Critérios de Aceite:**

   - OpenClaw instalado localmente;
   - Agente de notícias funcionando;
   - Resumo semanal gerado automaticamente;
   - Hot news detectadas;
   - Consumo do GPU local;

Espera-se que o resultado final esteja pronto para implementar sistemas de agente autônomo, automação corporativa e observabilidade em centros de operações de IA.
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
| 1     | 100      | 80        | 54.0      | 58s   | ollama   |
| 2     | 100      | 80        | 54.0      | 7s    | ollama   |
| 3     | 100      | 80        | 56.0      | 24s   | openclaw |
| 4     | 100      | 80        | 57.0      | 20s   | ollama   |
| 5     | 100      | 80        | 57.0      | 18s   | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
