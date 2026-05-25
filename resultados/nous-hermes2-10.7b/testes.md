# Testes de benchmark — `nous-hermes2:10.7b`

|                   |                                                                                                                   |
| ----------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Pasta**         | `resultados/nous-hermes2-10.7b/`                                                                                  |
| **Modelo Ollama** | `nous-hermes2:10.7b`                                                                                              |
| **Guia**          | [02-IMPLEMENTACAO.md §4](../../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos) |

## Rodar todos os testes deste modelo

```bash
cd /home/user/Desktop/projeto-llms
./scripts/rodar-modelo.sh nous-hermes2-10.7b
```

Estrutura: `resultados/nous-hermes2-10.7b/teste1..5/{logs,respostas}/`. Ver [../\_ESTRUTURA-PASTAS.md](../_ESTRUTURA-PASTAS.md).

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
./scripts/rodar-teste.sh nous-hermes2-10.7b 1
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-10.7b 1 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                              |
| ------------- | -------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-10.7b/teste1/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-10.7b/teste1/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-10.7b/teste1/respostas/resposta-latest.txt` |

### Métricas — Teste 1

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:23:49-03:00 |
| Tempo total        | 26 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 93                        |
| RAM (used)         | 9,5Gi                     |
| Temperatura (pico) | 54.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 1

```text
Um agente de inteligência artificial (IA) é uma entidade digital com capacidades de processamento de informações, aprendizado e raciocínio semelhantes às humanas. Ele interage com o mundo externo para atingir objetivos pré-definidos e pode fazer análises e tomar decisões baseadas em dados coletados.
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
./scripts/rodar-teste.sh nous-hermes2-10.7b 2
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-10.7b 2 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                              |
| ------------- | -------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-10.7b/teste2/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-10.7b/teste2/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-10.7b/teste2/respostas/resposta-latest.txt` |

### Métricas — Teste 2

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:24:41-03:00 |
| Tempo total        | 22 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 93                        |
| RAM (used)         | 9,6Gi                     |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 2

````text
Para criar uma API REST em Node.js com a rota `/health` usando o framework Express, você precisará seguir os passos abaixo:

1. Instale as dependências necessárias (node, npm e express):
	* Verifique se o Node.js está instalado no seu sistema. Se não estiver, visite o site oficial do [Node.js](https://nodejs.org/) para fazer a instalação.
	* Abra um terminal ou prompt de comando e execute o seguinte comando:
```bash
npm install express
````

1. Crie um arquivo chamado `app.js`:

```javascript
const express = require("express");
const app = express();

// Rota para verificar a saúde da API
app.get("/health", (req, res) => {
  res.status(200).send({ message: "API está em operação" });
});

// Levanta o servidor na porta 3000
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Aplicativo rodando na porta ${PORT}`);
});
```

1. Salve o arquivo `app.js`.
2. Abra um terminal ou prompt de comando e navegue até a pasta onde está localizado o arquivo `app.js`.
3. Execute o seguinte comando para iniciar o servidor:

```bash
node app.js
```

1. A API REST em Node.js com a rota `/health` já está funcionando e pode ser verificada ao invés do endereço http://localhost:3000/health no navegador ou utilizando ferramentas como [Postman](https://www.postman.com/).
2. Se tudo estiver correto, você deve receber um retorno JSON com o seguinte conteúdo:

```json
{
  "message": "API está em operação"
}
```

Agora você tem uma API REST simples construída com Node.js e Express que possui a rota `/health`. Você pode expandir esta API para incluir mais rotas e funções para atender diferentes requisições.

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
./scripts/rodar-teste.sh nous-hermes2-10.7b 3
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-10.7b 3 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                              |
| ------------- | -------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-10.7b/teste3/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-10.7b/teste3/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-10.7b/teste3/respostas/resposta-latest.txt` |

### Métricas — Teste 3

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | openclaw                  |
| Início             | 2026-05-25T11:25:29-03:00 |
| Tempo total        | 31 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 93                        |
| RAM (used)         | 9,7Gi                     |
| Temperatura (pico) | 53.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 3

```text
Context overflow: prompt too large for the model. Try /reset (or /new) to start a fresh session, or use a larger-context model.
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
./scripts/rodar-teste.sh nous-hermes2-10.7b 4
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-10.7b 4 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                              |
| ------------- | -------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-10.7b/teste4/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-10.7b/teste4/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-10.7b/teste4/respostas/resposta-latest.txt` |

### Métricas — Teste 4

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:26:27-03:00 |
| Tempo total        | 33 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 93                        |
| RAM (used)         | 9,6Gi                     |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 4

```text
Para projetar uma arquitetura de microserviços escalonáveis para um sistema financeiro, é fundamental considerar as seguintes etapas:

1. Identificação dos domínios e serviços: Divida o sistema em seus principais domínios funcionais, como autenticação, autorização, controle de transações, cálculo de juros e gerenciamento de recursos. Cada domínio pode ser dividido em microserviços autônomos, responsáveis por uma única responsabilidade.
2. Definição das APIs: Para garantir a comunicação eficiente entre os serviços, é preciso definir as APIs (Application Programming Interfaces) que cada microserviço expôrà. Utilize um formato aberto, como JSON ou XML, para facilitar a integração com outros sistemas e garantir a portabilidade.
3. Seleção de tecnologias: Escolha as tecnologias mais adequadas para cada microserviço. Considere linguagens de programação, frameworks, bancos de dados e ferramentas de integração que sejam escalonáveis, resilientes e adaptáveis a futuras mudanças no sistema.
4. Infraestrutura: Projete uma infraestrutura capaz de suportar a alta disponibilidade e escalabilidade dos microserviços. Considere a utilização de tecnologias como containerização (Docker), orquestração (Kubernetes) e gerenciamento de recursos (Cloud Computing).
5. Testes e implementação: Desenvolva uma estratégia para testar os microserviços individualmente, em ambiente de desenvolvimento e integração contínua. Ao implantá-los no ambiente de produção, garanta a resiliência do sistema através de técnicas como failover, monitoring e gerenciamento de logs.
6. Segurança: Implemente práticas de segurança em todos os microserviços, incluindo autenticação, autorização, criptografia e proteção contra ataques cibernéticos. Ao selecionar ferramentas de segurança, certifique-se de que elas estejam compatíveis com a arquitetura de microserviços.
7. Governança: Estabeleça políticas e procedimentos para o desenvolvimento, implantação e manutenção dos microserviços. Garanta que todos os membros da equ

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
./scripts/rodar-teste.sh nous-hermes2-10.7b 5
```

Teste 3 usa OpenClaw (tools); demais usam Ollama direto. Forçar OpenClaw: `./scripts/rodar-teste.sh nous-hermes2-10.7b 5 openclaw`

### Arquivos gerados (nova estrutura)

| Tipo          | Caminho                                                              |
| ------------- | -------------------------------------------------------------------- |
| Log unificado | `resultados/nous-hermes2-10.7b/teste5/logs/unificado-latest.log`     |
| GPU           | `resultados/nous-hermes2-10.7b/teste5/logs/rocm-latest.log`          |
| Resposta      | `resultados/nous-hermes2-10.7b/teste5/respostas/resposta-latest.txt` |

### Métricas — Teste 5

| Campo              | Valor                     |
| ------------------ | ------------------------- |
| Canal              | ollama                    |
| Início             | 2026-05-25T11:27:25-03:00 |
| Tempo total        | 28 s                      |
| GPU % (pico)       | 100                       |
| VRAM % (pico)      | 93                        |
| RAM (used)         | 9,6Gi                     |
| Temperatura (pico) | 56.0 °C                   |
| Swap               | sim                       |
| Qualidade (1–5)    | _(preencher)_             |

### Resposta registrada — Teste 5

```text
### Conclusão

O objetivo dessa proposta foi apresentar uma abordagem para criar um ambiente de IA funcional em um computador local utilizando o OpenClaw como plataforma de execução, o Ollama como provedor de modelos locais e a criação de um agente especializado em monitoramento de notícias de tecnologia.

O benefício deste ambiente é que ele é autônomo e não depende de recursos externos para executar suas tarefas, o que pode ser uma alternativa interessante para aqueles que desejam explorar a IA sem ter que se preocupar com infraestrutura em nuvem.

Além disso, a criação do agente de notícias mostrou como é possível utilizar o poder da IA para processar grandes volumes de informações e extrair insights valiosos do conteúdo disponível na internet.

Por fim, é importante ressaltar que a utilização de modelos locais pode ser uma alternativa para lidar com preocupações de segurança e privacidade, pois os dados não são transmitidos para servidores externos.

Em geral, esta proposta mostra que é possível criar um ambiente funcional de IA em um computador local utilizando tecnologias abertas e modelos locais. Isso pode ser uma alternativa interessante para aqueles que desejam explorar a IA sem ter que se preocupar com infraestrutura em nuvem, segurança e privacidade.

### Considerações finais

Aproveitem o feedback do time da IEEE e se sintam livres para fazer as alterações necessárias. Recomendo também que você possa ter um teste adicional sobre a implementação de um agente de notícias utilizando o OpenClaw, Ollama e modelos locais como o T5 ou o GPT-2 para verificar se é possível realizar uma análise adequada das informações.

Espero ter ajudado!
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
| 1     | 100      | 93        | 54.0      | 26s   | ollama   |
| 2     | 100      | 93        | 56.0      | 22s   | ollama   |
| 3     | 100      | 93        | 53.0      | 31s   | openclaw |
| 4     | 100      | 93        | 56.0      | 33s   | ollama   |
| 5     | 100      | 93        | 56.0      | 28s   | ollama   |

**Veredito (RX 7600 XT 8GB):** \_
