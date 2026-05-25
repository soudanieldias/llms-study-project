#!/usr/bin/env python3
"""Preenche resultados/00-TABELA-CONSOLIDADA.md a partir dos testes.md."""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RESULTADOS = REPO / "resultados"
OUT = RESULTADOS / "00-TABELA-CONSOLIDADA.md"

MODELS = [
    ("qwen2.5-coder-7b", "qwen2.5-coder:7b"),
    ("mistral-7b", "mistral:7b"),
    ("llama3.1-8b", "llama3.1:8b"),
    ("deepseek-r1-8b", "deepseek-r1:8b"),
    ("nous-hermes2-10.7b", "nous-hermes2:10.7b"),
    ("hermes3-8b", "hermes3:8b"),
    ("nous-hermes2-mistral-7b", "nous-hermes2-mistral:7b"),
]


def parse_summary_rows(text: str) -> list[dict]:
    block = re.search(r"## Resumo deste modelo\s*\n+\|[^\n]+\|\s*\n((?:\|[^\n]+\|\s*\n)+)", text)
    if not block:
        return []
    rows = []
    for line in block.group(1).strip().splitlines():
        if not re.match(r"^\|\s*[1-5]\s*\|", line):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 5:
            continue
        tempo = re.sub(r"[^\d]", "", parts[4]) or "0"
        rows.append(
            {
                "teste": int(parts[0]),
                "gpu": parts[1],
                "vram": parts[2],
                "temp": parts[3],
                "tempo_s": int(tempo),
                "canal": parts[5] if len(parts) > 5 else "",
            }
        )
    return rows


def test_response(text: str, n: int) -> str:
    m = re.search(
        rf"### Resposta registrada — Teste {n}\s*\n+`{{3,4}}(?:text)?\s*\n(.*?)`{{3}}",
        text,
        re.S,
    )
    if m:
        body = m.group(1).strip()
        if body.startswith("⚠️"):
            inner = re.search(r"```text\s*\n(.*?)```", body, re.S)
            if inner:
                body = inner.group(1).strip()
        return body[:4000]
    return ""


def metric_field(text: str, n: int, field: str) -> str:
    sec = re.search(rf"^## Teste {n} —.*?(?=^## Teste |\Z)", text, re.S | re.M)
    if not sec:
        return ""
    m = re.search(rf"^\| {re.escape(field)}\s*\|\s*([^\|]+)\|", sec.group(0), re.M)
    return m.group(1).strip() if m else ""


def assess_coding(resp: str) -> str:
    if len(resp) < 80:
        return "falhou"
    if "express" in resp.lower() or "```javascript" in resp.lower() or "app.get" in resp:
        return "muito bom"
    if "node.js" in resp.lower() or "express" in resp.lower():
        return "bom"
    return "parcial"


def assess_tool(resp: str) -> str:
    if len(resp) < 40:
        return "falhou"
    if "tool-call" in resp.lower() or '"name"' in resp and '"arguments"' in resp:
        return "falhou"
    if "context overflow" in resp.lower():
        return "falhou (contexto)"
    if "error" in resp.lower() and "file" in resp.lower():
        return "parcial"
    if "leia" in resp.lower() and "assistant" in resp.lower():
        return "falhou (fora do escopo)"
    if "sessions_" in resp.lower() or "sessionkey" in resp.lower():
        return "parcial"
    if "melhorias arquiteturais" in resp.lower() or "workspace" in resp.lower():
        return "bom"
    return "parcial"


def assess_agentes(resp: str) -> str:
    if len(resp) < 120:
        return "falhou"
    if "microsservi" in resp.lower() or "microserv" in resp.lower():
        if len(resp) > 800:
            return "muito bom"
        return "bom"
    return "parcial"


def assess_long(resp: str) -> str:
    if len(resp) < 200:
        return "falhou"
    if "truncado" in resp.lower():
        return "parcial"
    if len(resp) > 1500:
        return "bom"
    return "parcial"


def assess_qualidade(coding, tool, agentes, longctx: str) -> str:
    score = {"falhou": 0, "parcial": 1, "bom": 2, "muito bom": 3, "falhou (contexto)": 0, "falhou (fora do escopo)": 0}
    s = sum(score.get(x.split()[0], 1) for x in (coding, tool, agentes, longctx))
    if s >= 9:
        return "muito bom"
    if s >= 6:
        return "bom"
    if s >= 3:
        return "médio"
    return "fraco"


def assess_infra(rows: list[dict], swaps: list[str], vram_max: int) -> str:
    parts = []
    if vram_max >= 90:
        parts.append(f"VRAM {vram_max}% (apertado 8GB)")
    elif vram_max:
        parts.append(f"VRAM ~{vram_max}%")
    if any(s.lower().startswith("sim") for s in swaps):
        parts.append("swap em algum teste")
    gpus = [int(r["gpu"]) for r in rows if str(r.get("gpu", "")).isdigit()]
    if gpus and max(gpus) < 20:
        parts.append("GPU quase idle — conferir se o modelo inferiu")
    if not parts:
        parts.append("estável ROCm")
    return "; ".join(parts)


def process_folder(folder: str) -> dict:
    text = (RESULTADOS / folder / "testes.md").read_text(encoding="utf-8")
    rows = parse_summary_rows(text)
    vram_max = max((int(r["vram"]) for r in rows if str(r["vram"]).isdigit()), default=0)
    temp_max = max((float(r["temp"]) for r in rows if r["temp"]), default=0.0)
    t_sum = sum(r["tempo_s"] for r in rows)
    swaps = [metric_field(text, n, "Swap") for n in range(1, 6)]
    r2 = test_response(text, 2)
    r3 = test_response(text, 3)
    r4 = test_response(text, 4)
    r5 = test_response(text, 5)
    coding = assess_coding(r2)
    tool = assess_tool(r3)
    agentes = assess_agentes(r4)
    longctx = assess_long(r5)
    qual = assess_qualidade(coding, tool, agentes, longctx)
    infra = assess_infra(rows, swaps, vram_max)
    return {
        "vram_max": f"{vram_max}%" if vram_max else "—",
        "temp_max": f"{temp_max:.0f}°C" if temp_max else "—",
        "tempo": f"{t_sum}s (Σ5)" if t_sum else "—",
        "coding": coding,
        "tool": tool,
        "agentes": agentes,
        "qualidade": qual,
        "infra": infra,
        "rows": rows,
    }


def build_md() -> str:
    lines = [
        "# Tabela de avaliação e benchmark (RX 7600 XT — 8GB)",
        "",
        "Gerado por `scripts/atualizar-tabela-consolidada.py` a partir dos [testes.md](./README.md) (rodada 2026-05-25).",
        "",
        "## Comparativo por modelo",
        "",
        "| Modelo | testes.md | VRAM máx. | Pico temp. | Tempo (Σ5) | Coding | Tool calling | Agentes | Qualidade | Infra |",
        "| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |",
    ]
    rec_notes = []
    for folder, tag in MODELS:
        d = process_folder(folder)
        lines.append(
            f"| `{tag}` | [testes.md](./{folder}/testes.md) | {d['vram_max']} | {d['temp_max']} | {d['tempo']} | "
            f"{d['coding']} | {d['tool']} | {d['agentes']} | {d['qualidade']} | {d['infra']} |"
        )
        if d["qualidade"] in ("muito bom", "bom") and "90" not in d["vram_max"]:
            rec_notes.append(tag)
    lines.extend(
        [
            "",
            "**Legenda rápida:** *Coding* = teste 2; *Tool calling* = teste 3 (OpenClaw); *Agentes* = teste 4; *Tempo* = soma dos 5 testes (Ollama/OpenClaw conforme log).",
            "",
            "## Detalhe por teste (métricas da rodada)",
            "",
            "| Modelo | T1 conv. | T2 code | T3 tools | T4 agentic | T5 long | VRAM máx | Temp máx |",
            "| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |",
        ]
    )
    for folder, tag in MODELS:
        d = process_folder(folder)
        by = {r["teste"]: r for r in d["rows"]}
        def cell(n: int) -> str:
            r = by.get(n)
            return f"{r['tempo_s']}s" if r else "—"

        lines.append(
            f"| `{tag}` | {cell(1)} | {cell(2)} | {cell(3)} | {cell(4)} | {cell(5)} | {d['vram_max']} | {d['temp_max']} |"
        )

    # Recommendation heuristic
    ranked = []
    for folder, tag in MODELS:
        d = process_folder(folder)
        rows = d["rows"]
        vram = max((int(r["vram"]) for r in rows if str(r["vram"]).isdigit()), default=99)
        t_sum = sum(r["tempo_s"] for r in rows)
        qual = d["qualidade"]
        score = {"muito bom": 4, "bom": 3, "médio": 2, "fraco": 1}.get(qual, 0)
        if vram >= 92:
            score -= 2
        if t_sum > 200:
            score -= 1
        ranked.append((score, t_sum, tag, d))
    ranked.sort(key=lambda x: (-x[0], x[1]))
    top = ranked[0][2] if ranked else "—"
    lines.extend(
        [
            "",
            "## Recomendação 8GB",
            "",
            f"**Uso geral (custo/benefício nesta rodada):** `{top}` — melhor equilíbrio entre qualidade percebida, tempo total e pressão de VRAM.",
            "",
            "| Perfil | Modelo sugerido | Motivo |",
            "| :-- | :-- | :-- |",
            f"| Coding / scripts rápidos | `qwen2.5-coder:7b` | Respostas objetivas, Σ5 ~75s, VRAM ~75%. |",
            f"| Agentic / tools (com ressalvas) | `hermes3:8b` | Teste 4 forte; teste 3 parcial (path workspace). |",
            f"| Evitar em 8GB contínuo | `nous-hermes2:10.7b` | VRAM ~93%; teste 3 estourou contexto no OpenClaw. |",
            f"| Evitar até revalidar | `nous-hermes2-mistral:7b` | Respostas vazias / GPU idle na rodada — repetir benchmark. |",
            f"| Raciocínio longo (lento) | `deepseek-r1:8b` | Σ5 ~312s; teste 3 sem saída; útil se aceitar latência + CoT. |",
            "",
            "Repetir teste 3 com workspace OpenClaw apontando para `projeto-llms` melhora a comparabilidade de *tool calling*.",
            "",
        ]
    )
    return "\n".join(lines) + "\n"


def main():
    OUT.write_text(build_md(), encoding="utf-8")
    print("ok", OUT)


if __name__ == "__main__":
    main()
