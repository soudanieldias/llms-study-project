# Resultados do benchmark

## Estrutura (única)

```text
resultados/<modelo>/
├── testes.md
├── teste1/
│   ├── logs/       unificado-*.log, rocm-*.log, *-latest.log
│   └── respostas/  resposta-*.txt, resposta-*.json, resposta-latest.txt
├── teste2/ … teste5/
```

Detalhes: [\_ESTRUTURA-PASTAS.md](./_ESTRUTURA-PASTAS.md)

## Executar

```bash
cd ~/Desktop/projeto-llms
./scripts/rodar-teste.sh hermes3-8b 1      # um teste
./scripts/rodar-modelo.sh qwen2.5-coder-7b # cinco testes
```

Atalho: [../scripts/script.txt](../scripts/script.txt)

## Modelos

| Modelo                    | Pasta                                                  | testes.md                                        |
| ------------------------- | ------------------------------------------------------ | ------------------------------------------------ |
| `qwen2.5-coder:7b`        | [qwen2.5-coder-7b/](./qwen2.5-coder-7b/)               | [testes.md](./qwen2.5-coder-7b/testes.md)        |
| `mistral:7b`              | [mistral-7b/](./mistral-7b/)                           | [testes.md](./mistral-7b/testes.md)              |
| `llama3.1:8b`             | [llama3.1-8b/](./llama3.1-8b/)                         | [testes.md](./llama3.1-8b/testes.md)             |
| `deepseek-r1:8b`          | [deepseek-r1-8b/](./deepseek-r1-8b/)                   | [testes.md](./deepseek-r1-8b/testes.md)          |
| `hermes3:8b`              | [hermes3-8b/](./hermes3-8b/)                           | [testes.md](./hermes3-8b/testes.md)              |
| `nous-hermes2-mistral:7b` | [nous-hermes2-mistral-7b/](./nous-hermes2-mistral-7b/) | [testes.md](./nous-hermes2-mistral-7b/testes.md) |
| `nous-hermes2:10.7b`      | [nous-hermes2-10.7b/](./nous-hermes2-10.7b/)           | [testes.md](./nous-hermes2-10.7b/testes.md)      |

## Consolidar

- [00-TABELA-CONSOLIDADA.md](./00-TABELA-CONSOLIDADA.md) — atualizar com `python3 scripts/atualizar-tabela-consolidada.py`
- [CONSIDERACOES-FINAIS.md](./CONSIDERACOES-FINAIS.md)

Guia: [02-IMPLEMENTACAO.md](../../02-IMPLEMENTACAO.md) §4

Regenerar `testes.md`: `python3 scripts/_gerar-testes.py`
