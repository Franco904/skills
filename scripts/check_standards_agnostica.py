#!/usr/bin/env python3
"""Reprova, na base compartilhada `plugins/fst/skills/standards/*.md` (menos SKILL.md),
bloco de código e termo de Kotlin/Android.

O check cobre só os termos de Kotlin: a validade da base para Dart depende de revisão.

Uso: python3 scripts/check_standards_agnostica.py [pasta]
"""
import re
import sys
from pathlib import Path

PASTA_PADRAO = Path(__file__).resolve().parent.parent / "plugins/fst/skills/standards"

# Palavra inteira: não casa com parte de identificador (`objectify`, `FooImpl`) nem
# com palavra composta por hífen/underscore.
TERMOS = ["object", "companion", "suspend", "sealed", "@Dao", "!!", "runCatching", "Impl"]


def _regex(termo):
    return re.compile(r"(?<![\w@!-])" + re.escape(termo) + r"(?![\w-])")


REGEX_TERMOS = [(t, _regex(t)) for t in TERMOS]
CERCA = re.compile(r"^\s*(```|~~~)")


def arquivos_da_base(pasta):
    return sorted(p for p in Path(pasta).glob("*.md") if p.name != "SKILL.md")


def verificar_texto(texto, nome):
    """Devolve lista de mensagens de violação para o texto."""
    violacoes = []
    for n, linha in enumerate(texto.splitlines(), start=1):
        if CERCA.match(linha):
            violacoes.append(
                f"{nome}:{n}: bloco de código (cerca). A base deve ser agnóstica de linguagem: "
                "descreva em prosa; o exemplo vai no projeto consumidor."
            )
        for termo, rx in REGEX_TERMOS:
            if rx.search(linha):
                violacoes.append(
                    f"{nome}:{n}: termo `{termo}` específico de Kotlin/Android. "
                    "Troque por termo agnóstico; o termo específico vai no projeto consumidor."
                )
    return violacoes


def verificar_pasta(pasta):
    violacoes = []
    for arq in arquivos_da_base(pasta):
        violacoes += verificar_texto(arq.read_text(encoding="utf-8"), str(arq))
    return violacoes


def main(argv):
    pasta = Path(argv[1]) if len(argv) > 1 else PASTA_PADRAO
    if not arquivos_da_base(pasta):
        print(f"Nenhum .md encontrado em {pasta}.", file=sys.stderr)
        return 2
    violacoes = verificar_pasta(pasta)
    for v in violacoes:
        print(v)
    if violacoes:
        print(f"\n{len(violacoes)} violação(ões) na base de diretrizes.")
        return 1
    print("Base de diretrizes agnóstica: 0 violações.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
