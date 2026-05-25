# Estrutura de pastas por modelo

```text
resultados/<modelo>/
├── testes.md
├── teste1/
│   ├── logs/
│   │   ├── rocm-YYYYMMDD-HHMMSS.log
│   │   ├── rocm-latest.log
│   │   ├── unificado-YYYYMMDD-HHMMSS.log
│   │   └── unificado-latest.log
│   └── respostas/
│       ├── resposta-YYYYMMDD-HHMMSS.txt
│       ├── resposta-YYYYMMDD-HHMMSS.json
│       └── resposta-latest.txt
├── teste2/
│   ├── logs/
│   └── respostas/
├── teste3/
├── teste4/
└── teste5/
```

Gerado por: `./scripts/rodar-teste.sh <modelo> <1-5>`
