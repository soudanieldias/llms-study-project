# Resultados do benchmark

**Checklist no terminal:** [testes.txt](./testes.txt) — passo a passo do que rodar e quais dados coletar (use junto com cada `testes.md`).

Estrutura: **uma pasta por modelo**, com um único arquivo de execução e preenchimento:

```text
resultados/
├── deepseek-r1-8b/
│   └── testes.md
├── qwen2.5-coder-7b/
│   └── testes.md
├── …
├── 00-TABELA-CONSOLIDADA.md
└── CONSIDERACOES-FINAIS.md
```

Guia de prompts e critérios: [02-IMPLEMENTACAO.md — §4](../02-IMPLEMENTACAO.md#-4-benchmark-obrigatório-mesmos-prompts-para-todos-os-modelos)  
(Arquivos `01-EXERCICIO-PROPOSTO.md` e `02-IMPLEMENTACAO.md` nesta pasta são atalhos para a raiz do repo — links `../` nos `testes.md` dos modelos apontam para eles.)

## Modelos

| Modelo Ollama             | Pasta                                                  | Arquivo de testes                                |
| ------------------------- | ------------------------------------------------------ | ------------------------------------------------ |
| `qwen2.5-coder:7b`        | [qwen2.5-coder-7b/](./qwen2.5-coder-7b/)               | [testes.md](./qwen2.5-coder-7b/testes.md)        |
| `mistral:7b`              | [mistral-7b/](./mistral-7b/)                           | [testes.md](./mistral-7b/testes.md)              |
| `llama3.1:8b`             | [llama3.1-8b/](./llama3.1-8b/)                         | [testes.md](./llama3.1-8b/testes.md)             |
| `deepseek-r1-8b`          | [deepseek-r1-8b/](./deepseek-r1-8b/)                   | [testes.md](./deepseek-r1-8b/testes.md)          |
| `nous-hermes2:10.7b`      | [nous-hermes2-10.7b/](./nous-hermes2-10.7b/)           | [testes.md](./nous-hermes2-10.7b/testes.md)      |
| `hermes3:8b`              | [hermes3-8b/](./hermes3-8b/)                           | [testes.md](./hermes3-8b/testes.md)              |
| `nous-hermes2-mistral:7b` | [nous-hermes2-mistral-7b/](./nous-hermes2-mistral-7b/) | [testes.md](./nous-hermes2-mistral-7b/testes.md) |

## Fluxo

1. Abrir `resultados/<modelo>/testes.md`.
2. Seguir o passo a passo de cada teste (1 a 5); colar logs e respostas no próprio arquivo.
3. Copiar picos para [00-TABELA-CONSOLIDADA.md](./00-TABELA-CONSOLIDADA.md).
4. Escrever conclusão em [CONSIDERACOES-FINAIS.md](./CONSIDERACOES-FINAIS.md).

Log GPU por teste (pasta `logs/` de cada modelo):

```bash
./resultados/scripts/log-rocm.sh list              # modelos e aliases
./resultados/scripts/log-rocm.sh deepseek-r1-8b 3  # teste 3 → logs/rocm-teste3-*.log
```

Regenerar todos os `testes.md` (se o roteiro mudar): `python3 resultados/_gerar-testes.py`
