#!/usr/bin/env python3
"""Resume o log de uma ou mais sessões do Claude Code para a retro.

Uso: python3 -I summarize.py [id-ou-caminho ...]
Sem argumento, resume a sessão anterior à atual do projeto do diretório corrente.
"""
import collections
import json
import os
import re
import sys
from pathlib import Path

MAX_MESSAGES = 40
MAX_ERRORS = 25
MAX_BIGGEST = 8
MAX_REREAD = 10


def project_dir() -> Path:
    slug = re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())
    return Path.home() / ".claude" / "projects" / slug


def resolve(args: list[str]) -> list[Path]:
    logs = sorted(project_dir().glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not args:
        return logs[1:2]
    paths = []
    for arg in args:
        path = Path(arg)
        paths.append(path if path.is_file() else project_dir() / f"{arg}.jsonl")
    return paths


def clip(text: str, size: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= size else text[:size] + "…"


def text_of(content) -> str:
    if isinstance(content, str):
        return content
    return " ".join(b.get("text", "") for b in content if isinstance(b, dict))


def describe(tool_use: dict) -> str:
    args = tool_use.get("input", {})
    target = args.get("command") or args.get("file_path") or args.get("pattern") or ""
    return clip(f'{tool_use.get("name", "?")} {target}', 120)


def summarize(path: Path) -> str:
    uses: dict[str, dict] = {}
    messages, errors, outputs = [], [], []
    reads = collections.Counter()
    lines = 0
    for raw in path.open(encoding="utf-8"):
        lines += 1
        try:
            entry = json.loads(raw)
        except json.JSONDecodeError:
            continue
        content = entry.get("message", {}).get("content", [])
        if entry.get("type") == "assistant":
            for block in content if isinstance(content, list) else []:
                if block.get("type") == "tool_use":
                    uses[block["id"]] = block
                    if block["name"] == "Read":
                        reads[block["input"].get("file_path", "?")] += 1
        elif entry.get("type") == "user" and not entry.get("isMeta"):
            if isinstance(content, str):
                if not content.lstrip().startswith("<"):
                    messages.append(clip(content, 300))
                continue
            for block in content:
                if block.get("type") != "tool_result":
                    continue
                body = text_of(block.get("content", ""))
                label = describe(uses.get(block.get("tool_use_id"), {}))
                outputs.append((len(body), label))
                if block.get("is_error"):
                    kind = "BLOQUEIO" if "hook error" in body else "ERRO"
                    errors.append(f"[{kind}] {label} => {clip(body, 160)}")
    out = [f"## Sessão {path.stem} ({lines} linhas)"]
    out.append(f"### Mensagens do dev ({len(messages)})")
    out += [f"- {m}" for m in messages[:MAX_MESSAGES]]
    out.append(f"### Erros e bloqueios de tool ({len(errors)})")
    out += [f"- {e}" for e in errors[:MAX_ERRORS]]
    out.append("### Maiores saídas de tool (caracteres)")
    out += [f"- {size}: {label}" for size, label in sorted(outputs, reverse=True)[:MAX_BIGGEST]]
    out.append("### Arquivos relidos")
    reread = [(n, f) for f, n in reads.items() if n > 1]
    out += [f"- {n}x {f}" for n, f in sorted(reread, reverse=True)[:MAX_REREAD]]
    if not messages and not errors and not outputs:
        out.append("AVISO: nada extraído; o formato do log pode ter mudado.")
    return "\n".join(out)


def main() -> int:
    paths = resolve(sys.argv[1:])
    if not paths:
        print("Nenhuma sessão anterior encontrada em", project_dir())
        return 1
    for path in paths:
        if not path.is_file():
            print("Log não encontrado:", path)
            return 1
        print(summarize(path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
