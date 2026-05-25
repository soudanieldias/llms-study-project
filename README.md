# Projeto LLMs — OpenClaw + Ollama + benchmark local

## Documentação

- [01-EXERCICIO-PROPOSTO.md](./01-EXERCICIO-PROPOSTO.md) — enunciado
- [02-IMPLEMENTACAO.md](./02-IMPLEMENTACAO.md) — implementação e benchmark
- [resultados/](./resultados/README.md) — saídas por modelo e por teste

## Executar benchmark

```bash
cd ~/Desktop/projeto-llms
./sandbox/rodar-teste.sh hermes3-8b 1
./sandbox/rodar-modelo.sh hermes3-8b
```

Roteiro curto: [sandbox/script.txt](./sandbox/script.txt)

Scripts: `sandbox/rodar-teste.sh`, `sandbox/rodar-modelo.sh`, `resultados/scripts/log-rocm.sh`
