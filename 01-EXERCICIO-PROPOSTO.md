1 - OpenClaw e Hermes

→ Tarefa 01 — Rodar OpenClaw localmente com LLMs locais + Comparativo com Hermes

Objetivo

Investigar, instalar, configurar e validar o funcionamento do OpenClaw rodando localmente, priorizando o uso de CPU, memória RAM e GPU local, sem depender de APIs externas pagas.
Além dos testes com modelos tradicionais locais, esta tarefa também deverá realizar um comparativo técnico utilizando modelos Hermes, avaliando especialmente:

- qualidade de tool calling;
- aderência a workflows agentic;
- estabilidade;
- velocidade;
- uso de VRAM;
- capacidade de seguir instruções complexas;
- desempenho em tarefas de coding;
- compatibilidade com OpenClaw.

O objetivo é validar qual modelo apresenta melhor custo-benefício para uso local em uma RTX 4060 8GB dentro de cenários de agentes autônomos.

Ambiente de referência

Hardware disponível

- GPU: Gigabyte GeForce RTX 4060 Gaming OC — 8GB GDDR6
- CPU: Intel Core i7-14700 — 20 cores / 28 threads
- RAM: 32GB DDR5 5600MHz
- Sistema operacional preferencial:
  - Ubuntu 22.04 / 24.04
  - ou WSL2
- NVIDIA Driver + CUDA funcionando

Objetivos específicos da investigação

O desenvolvedor deverá validar:

OpenClaw

- instalação;
- gateway local;
- execução de agentes;
- tool calling;
- integração com Ollama;
- estabilidade local.

Modelos locais

Comparar:

- Qwen
- Llama
- Mistral
- DeepSeek
- Hermes

Hermes

Investigar especificamente:

- qualidade em agentic workflows;
- resposta a instruções complexas;
- aderência a tool usage;
- uso de memória;
- velocidade em RTX 4060 8GB;
- compatibilidade com OpenClaw.

Pré-requisitos

Validar GPU

nvidia-smi

Critério esperado:

RTX 4060
CUDA funcionando

Instalar Ollama

curl -fsSL https://ollama.com/install.sh | sh

Validar:

ollama serve

Em outro terminal:

curl http://localhost:11434/api/tags

Modelos obrigatórios da investigação

Modelos base

ollama pull qwen2.5-coder:7b
ollama pull mistral:7b
ollama pull llama3.1:8b
ollama pull deepseek-r1:8b

Modelos Hermes (obrigatórios)

Hermes principal

ollama pull nous-hermes2:10.7b

Alternativa leve para RTX 4060

Caso VRAM seja insuficiente:

ollama pull hermes3:8b

ou:

ollama pull nous-hermes2-mistral:7b

Objetivo específico do Hermes

O Hermes deverá ser avaliado por ser amplamente utilizado em:

- agentes autônomos;
- roleplay agentic;
- tool calling;
- workflows multi-agent;
- coding assistants;
- reasoning conversational.

Instalação do OpenClaw

Instalar Node.js

Versão recomendada:

- Node 24
- ou Node 22.19+

Instalar OpenClaw

npm install -g openclaw@latest

Depois:

openclaw onboard --install-daemon

Durante o onboarding:
Selecionar:

Provider: Ollama

Base URL:

http://127.0.0.1:11434

Modo:

Local only

Modelo inicial:

qwen2.5-coder:7b

Configuração do Hermes no OpenClaw

Após validação do OpenClaw:

openclaw models list --local

Definir Hermes:

openclaw models set ollama/nous-hermes2:10.7b

ou:

openclaw models set ollama/hermes3:8b

Validar:

openclaw models status

Cenários obrigatórios de benchmark

Todos os modelos deverão executar os mesmos testes.

Teste 1 — Conversação básica

Prompt:

Explique o que é um agente de IA em até 5 linhas.

Avaliar:

- tempo;
- fluidez;
- coerência;
- hallucination;
- uso de VRAM.

Teste 2 — Coding

Prompt:

Crie uma API REST em Node.js com rota /health usando Express.

Avaliar:

- qualidade do código;
- organização;
- aderência a padrões;
- velocidade;
- tamanho da resposta.

Teste 3 — Tool Calling

Prompt:

Leia os arquivos do workspace e identifique possíveis melhorias arquiteturais.

Avaliar:

- capacidade de usar ferramentas;
- estabilidade;
- entendimento contextual;
- autonomia.

Teste 4 — Workflow agentic

Prompt:

Planeje uma arquitetura de microsserviços para um sistema financeiro escalável.

Avaliar:

- raciocínio;
- planejamento;
- memória contextual;
- organização da resposta.

Teste 5 — Long Context

Prompt:
Inserir grande quantidade de texto/documentação.
Avaliar:

- degradação;
- consumo RAM;
- truncamento;
- velocidade.

Comparativo obrigatório

Tabela final:

Modelo
VRAM
RAM
Velocidade
Coding
Tool Calling
Agentes
Qualidade Geral
Observações

qwen2.5-coder:7b

mistral:7b

llama3.1:8b

deepseek-r1:8b

nous-hermes2:10.7b

hermes3:8b

Hipótese principal da investigação

Validar se os modelos Hermes possuem vantagens em:

- comportamento agentic;
- tool calling;
- workflows complexos;
- conversação natural;
- automação;
- coding assistido.

Comparar diretamente com:

- Qwen;
- DeepSeek;
- Llama.

Métricas obrigatórias

Durante todos os testes:

nvidia-smi -l 1

Também:

htop
free -h

Registrar:

- pico de VRAM;
- pico de RAM;
- temperatura GPU;
- tokens/s;
- travamentos;
- swap usage.

Segurança

Nesta etapa inicial:

- não expor portas externas;
- usar localhost;
- não conectar ferramentas externas;
- não usar credenciais reais;
- isolar workspace de testes.

Critérios de aceite

A tarefa será considerada concluída quando:

- OpenClaw estiver operacional localmente;
- Ollama funcional;
- Hermes integrado;
- todos os modelos testados;
- GPU local utilizada;
- comparativo técnico entregue;
- melhor modelo recomendado para RTX 4060 8GB.

Resultado esperado

Ao final desta investigação, o time deverá possuir:

- stack funcional local-first;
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

----------- Etapa 2 dessa tarefa -------

Tarefa 01 — Rodar OpenClaw localmente com LLMs locais + Hermes + Agente de Notícias Tech

Objetivo

Investigar, instalar, configurar e validar uma stack local-first de agentes de IA utilizando:

- OpenClaw;
- Ollama;
- LLMs locais;
- Hermes;
- workflows agentic;
- automação de notícias de tecnologia.

O objetivo principal é validar a capacidade da máquina em executar agentes localmente utilizando CPU, RAM e GPU própria, reduzindo ao máximo dependências externas.
Além dos testes de agentes locais, esta etapa também deverá incluir a criação de um:

Agente Especializado em Notícias de Tecnologia

Esse agente deverá:

- ler notícias de tecnologia automaticamente;
- resumir notícias relevantes;
- gerar um resumo semanal;
- identificar notícias quentes (“hot news”);
- detectar assuntos altamente repercutidos;
- enviar alertas em tempo real/local;
- operar local-first;
- usar LLM local para sumarização e classificação.

Ambiente de referência

Hardware

- GPU: Gigabyte RTX 4060 Gaming OC — 8GB
- CPU: Intel Core i7-14700
- RAM: 32GB DDR5
- Sistema:
  - Ubuntu 22/24
  - ou WSL2

Objetivos específicos da investigação

O desenvolvedor deverá validar:

OpenClaw

- instalação;
- gateway;
- agentes;
- ferramentas;
- workflows;
- integração Ollama.

LLMs locais

Comparativo entre:

- Qwen;
- Llama;
- DeepSeek;
- Mistral;
- Hermes.

Agente de Notícias

Construir um agente capaz de:

- consumir feeds de tecnologia;
- resumir notícias;
- classificar relevância;
- detectar tendências;
- identificar notícias virais;
- enviar alertas.

Arquitetura esperada

Stack principal

Camada
Tecnologia

Agentes
OpenClaw

LLM local
Ollama

Modelos
Hermes / Qwen / Llama

Scheduler
Cron / Node Scheduler

Coleta notícias
RSS / APIs / scraping

Banco opcional
SQLite

Interface
OpenClaw Gateway

Monitoramento
logs locais

Instalação base

Instalar Ollama

curl -fsSL https://ollama.com/install.sh | sh

Modelos obrigatórios

ollama pull qwen2.5-coder:7b
ollama pull mistral:7b
ollama pull llama3.1:8b
ollama pull deepseek-r1:8b
ollama pull nous-hermes2:10.7b

Alternativas leves:

ollama pull hermes3:8b
ollama pull nous-hermes2-mistral:7b

Instalar OpenClaw

npm install -g openclaw@latest

Depois:

openclaw onboard --install-daemon

Provider:

Ollama

Base URL:

http://127.0.0.1:11434

Modo:

Local only

Parte nova — Agente de Notícias de Tecnologia

Objetivo do agente

Criar um agente especializado em monitoramento de notícias de tecnologia.

Funcionalidades obrigatórias

1. Coletar notícias automaticamente

Fontes sugeridas:

Fonte
Tipo

Hacker News
API

TechCrunch
RSS

Ars Technica
RSS

The Verge
RSS

Wired
RSS

GitHub Trending
scraping/API

Reddit r/programming
RSS/API

Reddit r/artificial
RSS/API

Dev.to
RSS

Lobsters
RSS

Estratégia recomendada

Camada 1 — Ingestão

Responsável por:

- consumir RSS;
- coletar artigos;
- salvar links;
- evitar duplicidade.

Tecnologias sugeridas:

- Node.js;
- Python;
- feedparser;
- rss-parser.

Camada 2 — Classificação

O LLM deverá:

- classificar relevância;
- identificar categoria;
- detectar hype;
- detectar tendências.

Categorias sugeridas:

- IA;
- DevOps;
- Cloud;
- Segurança;
- Open Source;
- Startups;
- Big Tech;
- Programação;
- Infraestrutura;
- Hardware.

Camada 3 — Sumarização

O LLM local deverá:

- resumir notícias;
- consolidar múltiplas fontes;
- identificar tema central;
- gerar bullet points.

Teste obrigatório — Resumo semanal

O sistema deverá gerar automaticamente:

Resumo Semanal de Tecnologia

Formato esperado:

- Top notícias da semana;
- Principais trends;
- Releases importantes;
- Novidades IA;
- Open source;
- Cloud/DevOps;
- Security.

Critério obrigatório do resumo

O resumo NÃO deve ser apenas:

- copiar manchetes.

O agente deverá:

- correlacionar notícias;
- identificar impacto;
- detectar tendências repetidas;
- consolidar assuntos similares.

Parte crítica — Hot News Detection

Objetivo

O agente deverá identificar notícias “quentes”.
Exemplos:

- OpenAI lançou novo modelo;
- vazamento grande;
- CVE crítica;
- nova IA viral;
- queda global cloud;
- anúncio NVIDIA;
- nova versão Kubernetes;
- movimentação grande mercado IA.

Estratégia sugerida

O agente deverá:

Monitorar frequência

Detectar:

- mesma notícia em múltiplas fontes;
- crescimento rápido;
- repetição em comunidades.

Indicadores de hype

Exemplos:

Critério
Peso

apareceu em 5+ fontes
alto

trending GitHub
médio

Reddit alta atividade
alto

HackerNews top ranking
alto

envolve OpenAI/NVIDIA
médio

repercussão IA
alto

Resultado esperado

O agente deverá gerar:

🚨 HOT NEWS DETECTADA

Exemplo:

🚨 OpenAI anuncia novo modelo multimodal com contexto de 10M tokens.

Impacto:

- potencial ruptura em agentes long-context;
- aumento da competição com Anthropic;
- possível impacto em RAG tradicional.

Estratégia de notificação

Primeira etapa

Implementar localmente:

- logs;
- terminal;
- dashboard;
- arquivo markdown.

Segunda etapa (opcional)

Investigar integração com:

- Telegram;
- Discord;
- WhatsApp;
- Slack;
- e-mail.

Arquitetura do Agente de Notícias

Fluxo esperado

RSS/API
↓
Ingestão
↓
Normalização
↓
LLM Local
↓
Classificação
↓
Detecção de hype
↓
Resumo
↓
Alertas

Modelo recomendado para o Agente

Melhor candidato esperado

Testar Hermes como principal.
Motivo:

- boa conversação;
- bom tool calling;
- excelente sumarização;
- boa aderência agentic.

Comparar contra:

- Qwen;
- DeepSeek;
- Llama.

Benchmark obrigatório

Comparar modelos para:

Modelo
Sumarização
Classificação
Tool Calling
Velocidade
VRAM

Hermes

Qwen

Llama

DeepSeek

Métricas obrigatórias

Monitorar:

nvidia-smi -l 1

Também:

htop
free -h

Registrar:

- uso GPU;
- uso RAM;
- temperatura;
- tokens/s;
- estabilidade;
- swap.

Entregáveis obrigatórios

O desenvolvedor deverá entregar:

Infraestrutura

- OpenClaw funcional;
- Ollama funcional;
- modelos locais instalados.

Benchmark

- comparativo completo entre modelos.

Agente de notícias

- código do agente;
- arquitetura;
- scheduler;
- pipeline de ingestão;
- pipeline de sumarização;
- sistema de hot news.

Evidências

- screenshots;
- logs;
- consumo GPU;
- resumo semanal gerado;
- alertas gerados.

Critérios de aceite

A tarefa será considerada concluída quando:

- OpenClaw estiver rodando localmente;
- Hermes integrado;
- agente de notícias funcionando;
- resumo semanal gerado automaticamente;
- hot news detectadas;
- GPU local utilizada;
- comparativo técnico entregue;
- melhor modelo definido para agentes de notícias.

Resultado esperado

Ao final desta investigação, o time deverá possuir:

- stack local-first de IA;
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
