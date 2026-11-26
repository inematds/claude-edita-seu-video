#!/usr/bin/env python3
"""Acha as instruções que você falou durante a gravação.

Enquanto grava, diga a palavra-chave, a instrução, e a palavra-chave de novo:
    "comando: corta essa última frase, ficou ruim, comando"
O Claude lê a transcrição; este script separa essas falas com o tempo, para a edição
obedecer (e para tirar a instrução do vídeo final).

Uso:
    python3 ferramentas/comandos.py transcricao.json
    python3 ferramentas/comandos.py legenda.srt --chave comando --json comandos.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from transcricao import Palavra, hms, ler, normal  # noqa: E402

CHAVES_PADRAO = ("comando", "command")


def achar(palavras: list[Palavra], chaves=CHAVES_PADRAO, max_palavras: int = 60) -> list[dict]:
    """Pares chave … chave viram instruções. Chave sem par fecha no fim da frase ou em max_palavras."""
    chaves = {normal(c) for c in chaves}
    achados, i, n = [], 0, len(palavras)
    while i < n:
        if normal(palavras[i].texto) not in chaves:
            i += 1
            continue
        j = i + 1
        while j < n and j - i <= max_palavras and normal(palavras[j].texto) not in chaves:
            j += 1
        fechado = j < n and normal(palavras[j].texto) in chaves
        fim_idx = j if fechado else min(j, n) - 1
        miolo = palavras[i + 1: j] if fechado else palavras[i + 1: fim_idx + 1]
        texto = " ".join(p.texto for p in miolo).strip(" ,.:;")
        if texto:
            achados.append({
                "ini": palavras[i].ini,
                "fim": palavras[fim_idx].fim,
                "instrucao": texto,
                "fechado": fechado,
                "cortar": [palavras[i].ini, palavras[fim_idx].fim],
            })
        i = (j + 1) if fechado else (fim_idx + 1)
    return achados


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("transcricao", help="JSON (Whisper) ou SRT/VTT")
    ap.add_argument("--chave", action="append", help="palavra-chave (padrão: comando e command)")
    ap.add_argument("--json", help="grava a lista em JSON")
    a = ap.parse_args(argv)
    achados = achar(ler(a.transcricao), tuple(a.chave) if a.chave else CHAVES_PADRAO)
    if not achados:
        print("nenhuma instrução falada encontrada")
    for c in achados:
        aviso = "" if c["fechado"] else "  (sem a 2ª palavra-chave: fechei no limite)"
        print(f"[{hms(c['ini'])}–{hms(c['fim'])}] {c['instrucao']}{aviso}")
    if a.json:
        Path(a.json).write_text(json.dumps(achados, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"gravado: {a.json} ({len(achados)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
