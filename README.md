# Projeto LLMs — OpenClaw + Ollama + benchmark local

## Documentação

- [01-EXERCICIO-PROPOSTO.md](./01-EXERCICIO-PROPOSTO.md) — enunciado
- [02-IMPLEMENTACAO.md](./02-IMPLEMENTACAO.md) — implementação e benchmark
- [resultados/](./resultados/README.md) — saídas por modelo e por teste

## Executar benchmark

```bash
cd ~/Desktop/projeto-llms
./scripts/rodar-teste.sh hermes3-8b 1
./scripts/rodar-modelo.sh hermes3-8b
```

Roteiro curto: [scripts/script.txt](./scripts/script.txt)

Scripts: `scripts/rodar-teste.sh`, `scripts/rodar-modelo.sh`, `scripts/log-rocm.sh`, `scripts/rodar-todos.sh`
