# Testes de benchmark — `qwen2.5-coder:7b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/qwen2.5-coder-7b/`                                                                                    |
| **Modelo Ollama** | `qwen2.5-coder:7b`                                                                                                |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh qwen2.5-coder-7b
```

Estrutura: `resultados/qwen2.5-coder-7b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh qwen2.5-coder-7b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh qwen2.5-coder-7b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                            |
| ------------- | ------------------------------------------------------------------ |
| Log unificado | `resultados/qwen2.5-coder-7b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/qwen2.5-coder-7b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/qwen2.5-coder-7b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T10:57:34-03:00 |
| Tempo total        | 8 s                       |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 53.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Um agente de inteligência artificial é um programa computacional projetado para realizar tarefas específicas com autonomia e eficiência, usando algoritmos de aprendizado automático e processamento de linguagem natural. Ele pode interagir com o ambiente, entender solicitações, tomar decisões e executar ações baseadas em padrões ou regras pré-definidos. Agentes de IA são fundamentais para uma variedade de aplicações, desde assistentes virtuais até sistemas de recomendação personalizados.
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
./scripts/rodar-teste.sh qwen2.5-coder-7b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh qwen2.5-coder-7b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                            |
| ------------- | ------------------------------------------------------------------ |
| Log unificado | `resultados/qwen2.5-coder-7b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/qwen2.5-coder-7b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/qwen2.5-coder-7b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T10:58:07-03:00 |
| Tempo total        | 9 s                       |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Para criar uma API REST em Node.js com uma rota `/health` usando o framework Express, siga as etapas abaixo:

1. **Instale os pacotes necessários**:
   Certifique-se de ter o Node.js e npm instalados no seu sistema. Em seguida, crie um novo diretório para o seu projeto e inicie um novo projeto Node.js.

   ```bash
   mkdir my-api
   cd my-api
   npm init -y
````

2. **Instale o Express**:
   Instale o pacote Express no seu projeto.

   ```bash
   npm install express
   ```

3. **Crie um arquivo de configuração para a API**:
   Crie um arquivo chamado `app.js` e adicione o seguinte código:

   ```javascript
   const express = require("express");
   const app = express();
   const port = 3000;

   // Rota /health
   app.get("/health", (req, res) => {
     res.status(200).json({ message: "API is healthy!" });
   });

   // Inicie o servidor
   app.listen(port, () => {
     console.log(`Server running at http://localhost:${port}`);
   });
   ```

4. **Execute a API**:
   Execute o arquivo `app.js` para iniciar o servidor.

   ```bash
   node app.js
   ```

5. **Teste a rota `/health`**:
   Abra um navegador ou use uma ferramenta como cURL ou Postman e navegue até `http://localhost:3000/health`. Você deve ver a seguinte resposta:

   ```json
   {
     "message": "API is healthy!"
   }
   ```

Seu servidor Node.js com a rota `/health` está agora configurado e rodando. Esta rota simplesmente retorna uma mensagem JSON indicando que a API está saudável, o que pode ser útil para monitoramento de saúde em ambientes de produção.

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
./scripts/rodar-teste.sh qwen2.5-coder-7b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh qwen2.5-coder-7b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                            |
| ------------- | ------------------------------------------------------------------ |
| Log unificado | `resultados/qwen2.5-coder-7b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/qwen2.5-coder-7b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/qwen2.5-coder-7b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T10:58:42-03:00 |
| Tempo total        | 12 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

````text
⚠️ Resposta foi tool-call JSON (repetir com `./scripts/rodar-teste.sh <modelo> N`).

```text
{
  "name": "read",
  "arguments": {
    "path": "/workspace"
  }
}
{
  "name": "read",
  "arguments": {
    "path": "/workspace"
  }
}
````

````

_(Arquivos brutos em `teste3/` — não versionados; ver `.gitignore`.)_

### Observações — Teste 3

_


### Observações — Teste 3

_

## Teste 4 — Workflow agentic

**Referência:** [Teste 4](../../02-IMPLEMENTACAO.md#teste-4--workflow-agentic)

**Prompt:**

```text
Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.
````

### Executar

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-teste.sh qwen2.5-coder-7b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh qwen2.5-coder-7b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                            |
| ------------- | ------------------------------------------------------------------ |
| Log unificado | `resultados/qwen2.5-coder-7b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/qwen2.5-coder-7b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/qwen2.5-coder-7b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T10:59:19-03:00 |
| Tempo total        | 16 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 57.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Plano de Arquitetura de Microsserviços para Sistema Financeiro Escalável

1. **Identificação de Serviços**: A primeira etapa no planejamento de uma arquitetura de microsserviços é identificar quais serviços são necessários para o sistema financeiro. Isso pode incluir os seguintes serviços: Conta Bancária, Transações Financeiras, Gerenciamento de Crédito, Seguros Financeiros, Relatórios Financeiros e etc.

2. **Microsserviços Autônomos**: Cada serviço deve ser um microserviço que seja independente em sua operação e escala. Isso significa que qualquer um desses serviços pode ser atualizado ou escalado sem afetar os outros. Por exemplo, se o serviço de Conta Bancária for altamente tráfego, ele pode ser escalado para lidar com a carga.

3. **API Gateway**: Um Gateway API deve ser usado como uma camada intermediária entre o cliente e os microsserviços. Ele é responsável por receber as solicitações do cliente, encaminhar essas solicitações aos microserviços corretos e retornar as respostas ao cliente.

4. **Databases Separados**: Cada microserviço deve ter seu próprio banco de dados. Isso ajuda a evitar problemas com a consistência dos dados e torna mais fácil escalar cada microserviço individualmente.

5. **Comunicação entre Serviços**: As comunicações entre os microsserviços devem ser baseadas em mensagens, por exemplo, usando serviços como RabbitMQ ou Kafka. Isso permite a operação assíncrona e distribuída dos sistemas.

6. **Configuração de Carga Dinâmica**: O sistema deve ter a capacidade de adicionar ou remover instâncias dos microserviços conforme a carga do tráfego muda, isso pode ser feito através da automação de escalamento baseada em métricas.

7. **Controle de Acesso e Segurança**: A segurança é crucial no sistema financeiro, então todas as comunicações entre os microsserviços devem estar protegidas com SSL/TLS. Além disso, deve haver controle rigoroso de acesso para garantir que apenas usuários autorizados possam acessar os dados.

8. **Monitoramento e Loggin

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
./scripts/rodar-teste.sh qwen2.5-coder-7b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh qwen2.5-coder-7b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                            |
| ------------- | ------------------------------------------------------------------ |
| Log unificado | `resultados/qwen2.5-coder-7b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/qwen2.5-coder-7b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/qwen2.5-coder-7b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:00:00-03:00 |
| Tempo total        | 30 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 75                        |
| RAM (used)         | 13Gi                      |
| Temperatura (pico) | 58.0 °C                   |
| Swap               | não                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
# Sumário e conclusões

Durante o período de experimentação com a plataforma OpenClaw e modelos de linguagem como Hermes, Qwen, Llama e DeepSeek, conseguimos obter várias observações valiosas sobre a eficácia e funcionalidades dos sistemas. Aqui está um resumo dos principais pontos:

## Infraestrutura

### Sucesso na instalação
- **OpenClaw**: Instalado com sucesso e configurado para funcionar localmente.
- **Ollama**: Inicializado com os modelos necessários, incluindo Hermes, Qwen, Llama e DeepSeek.

### Monitoramento
- **Uso de Recursos**:
  - **GPU (NVIDIA RTX 4060)**: Monitorado em tempo real usando `nvidia-smi`, indicando que a GPU está sendo utilizada eficientemente pelos sistemas.
  - **RAM**: Usado para manter os modelos carregados na memória e processar solicitações.
  - **CPU (Intel Core i7-14700)**: Monitorado com `htop` e `free -h`, mostrando que o sistema tem capacidade suficiente de processamento.

### Logs
- Atribuímos logs a cada operação, incluindo ingestão de notícias, classificação, sumarização e detecção de hype, para melhorar a observabilidade do sistema.

## Benchmark de Modelos Locais

### Sumarização
- **Hermes**: Demonstrou uma boa eficácia na sumarização de textos, gerando resumos precisos e concisos.
- **Qwen**: Também apresentou bons resultados, embora com um desempenho ligeiramente inferior a Hermes em algumas tarefas.

### Classificação
- **Hermes**: Teve excelentes habilidades em classificar notícias com base em categorias, identificando tendências e hype de forma eficaz.
- **Qwen**: Ofereceu resultados satisfatórios, embora não fosse tão precisa quanto Hermes na detecção de hype.

### Tool Calling
- **Hermes**: Demonstrou uma excelente capacidade de realizar chamadas de ferramentas complexas, como chamadas API e interações com outros sistemas.
- **Qwen**: Tinha boas habilidades em tool calling, mas não foi tão sofisticado quanto Hermes.

### Velocidade
- A velocidade dos modelos variou dependendo da complexidade das tarefas. Hermes te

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
| 1     | 100      | 75        | 53.0      | 8s    | ollama   |
| 2     | 100      | 75        | 56.0      | 9s    | ollama   |
| 3     | 100      | 75        | 56.0      | 12s   | openclaw |
| 4     | 100      | 75        | 57.0      | 16s   | ollama   |
| 5     | 100      | 75        | 58.0      | 30s   | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
