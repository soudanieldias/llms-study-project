#!/usr/bin/env python3
"""Preenche tabelas em resultados/<modelo>/testes.md a partir de testeN/logs e respostas."""
import re
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RESULTADOS = REPO / "resultados"

MODELS = [
    "qwen2.5-coder-7b",
    "mistral-7b",
    "llama3.1-8b",
    "deepseek-r1-8b",
    "hermes3-8b",
    "nous-hermes2-mistral-7b",
    "nous-hermes2-10.7b",
]


def parse_rocm(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    gpu_p, vram_p, temp_p = 0, 0, 0.0
    for line in text.splitlines():
        if re.match(r"^\d+\s+", line.strip()) and "GPU" not in line:
            parts = line.split()
            if len(parts) >= 10 and parts[0].isdigit():
                try:
                    temp_p = max(temp_p, float(parts[1].replace("c", "")))
                    vram_p = max(vram_p, int(parts[8].replace("%", "")))
                    gpu_p = max(gpu_p, int(parts[9].replace("%", "")))
                except ValueError:
                    pass
    return {"gpu_pct": gpu_p or "", "vram_pct": vram_p or "", "temp_c": temp_p or ""}


def parse_unificado(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    dur = re.search(r"Duração:\s*(\d+)\s*segundos", text)
    ini = re.search(r"^\[([^\]]+)\]\s*INÍCIO benchmark", text, re.M)
    canal = re.search(r"canal=(\w+)", text)
    ram = ""
    m = re.search(r"Mem:\s+\S+\s+(\S+)\s+", text)
    if m:
        ram = m.group(1)
    swap = "não"
    sm = re.search(r"Swap:\s+\S+\s+(\S+)", text)
    if sm and sm.group(1) not in ("0Gi", "0B", "0", "876Ki", "0Ki"):
        swap = "sim"
    return {
        "tempo_s": dur.group(1) if dur else "",
        "inicio": ini.group(1) if ini else "",
        "canal": canal.group(1) if canal else "",
        "ram_used": ram,
        "swap": swap,
    }


def read_resposta(path: Path, max_len: int = 2000) -> str:
    if not path.is_file():
        return "_(sem arquivo resposta-latest.txt)_"
    t = path.read_text(encoding="utf-8", errors="replace").strip()
    if re.search(r'"name"\s*:\s*"(read|write|web_search|sessions_send)"', t):
        return "⚠️ Resposta foi tool-call JSON (repetir com `./scripts/rodar-teste.sh <modelo> N`).\n\n```text\n" + t[:800] + "\n```"
    if len(t) > max_len:
        return t[:max_len] + "\n\n… _(truncado)_"
    return t


def metrics_block(test_num: int, data: dict, resp: str) -> str:
    header = f"### Métricas — Teste {test_num}"
    return f"""{header}

| Campo | Valor |
|-------|--------|
| Canal | {data.get('canal', '')} |
| Início | {data.get('inicio', '')} |
| Tempo total | {data.get('tempo_s', '')} s |
| GPU % (pico) | {data.get('gpu_pct', '')} |
| VRAM % (pico) | {data.get('vram_pct', '')} |
| RAM (used) | {data.get('ram_used', '')} |
| Temperatura (pico) | {data.get('temp_c', '')} °C |
| Swap | {data.get('swap', '')} |
| Qualidade (1–5) | _(preencher)_ |

### Resposta registrada — Teste {test_num}

```text
{resp}
```

_(Arquivos brutos em `teste{test_num}/` — não versionados; ver `.gitignore`.)_

### Observações — Teste {test_num}

_
"""


def fill_test_section(content: str, test_num: int, data: dict, resp: str) -> str:
    """Substitui métricas apenas dentro da seção `## Teste N`."""
    nxt = test_num + 1
    if nxt <= 5:
        section_re = rf"^## Teste {test_num} —.*?(?=^## Teste {nxt} —)"
    else:
        section_re = rf"^## Teste {test_num} —.*?(?=^---\s*$|\Z)"
    block = metrics_block(test_num, data, resp).rstrip() + "\n\n"
    inner_pat = (
        rf"### Métricas — Teste {test_num}\n\n"
        rf"\| Campo\s*\| Valor\s*\|.*?"
        rf"(?=\n### Observações — Teste {test_num})"
    )

    def patch_section(m: re.Match) -> str:
        sec = m.group(0)
        new_sec, c = re.subn(inner_pat, block, sec, count=1, flags=re.S)
        return new_sec if c else sec

    return re.sub(section_re, patch_section, content, count=1, flags=re.S | re.M)


def fill_summary_table(content: str, rows: list[tuple]) -> str:
    lines = [
        "| Teste | GPU pico | VRAM pico | Temp pico | Tempo | Canal |",
        "|-------|----------|-----------|-----------|-------|-------|",
    ]
    for t, g, v, temp, time, canal in rows:
        lines.append(f"| {t} | {g} | {v} | {temp} | {time}s | {canal} |")
    block = "\n".join(lines) + "\n"
    pattern = r"(## Resumo deste modelo\n\n)\| Teste \| GPU pico \|.*?(?=\n\*\*Veredito)"
    return re.sub(pattern, r"\1" + block + "\n", content, count=1, flags=re.S)


def process_model(folder: str) -> None:
    base = RESULTADOS / folder
    md = base / "testes.md"
    if not md.is_file():
        print("skip", folder, "sem testes.md")
        return
    content = md.read_text(encoding="utf-8")
    content = re.sub(
        r"\*\*Data da rodada:\*\*.*",
        f"**Data da rodada:** {date.today().isoformat()} (importado por popular-testes-md.py)",
        content,
        count=1,
    )
    summary_rows = []
    for n in range(1, 6):
        tdir = base / f"teste{n}"
        uni = tdir / "logs" / "unificado-latest.log"
        rocm = tdir / "logs" / "rocm-latest.log"
        resp_p = tdir / "respostas" / "resposta-latest.txt"
        u = parse_unificado(uni)
        r = parse_rocm(rocm)
        data = {**u, **r}
        resp = read_resposta(resp_p)
        content = fill_test_section(content, n, data, resp)
        summary_rows.append(
            (n, data.get("gpu_pct", ""), data.get("vram_pct", ""), data.get("temp_c", ""), data.get("tempo_s", ""), data.get("canal", ""))
        )
    content = fill_summary_table(content, summary_rows)
    md.write_text(content, encoding="utf-8")
    print("ok", folder)


def main():
    for folder in MODELS:
        process_model(folder)
    print("done")


if __name__ == "__main__":
    main()
