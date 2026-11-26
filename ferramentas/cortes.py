#!/usr/bin/env python3
"""Corte pela transcrição: tira pausas longas e trechos marcados, mantém o resto.

O Claude sabe onde cada palavra começa e termina; uma pausa é o vão entre duas palavras.
Este script monta a lista de trechos a MANTER e o comando ffmpeg que junta tudo.

Uso:
    python3 ferramentas/cortes.py transcricao.json --pausa 0.7
    python3 ferramentas/cortes.py transcricao.json --tirar-comandos --video bruto.mp4 --saida cortado.mp4
    python3 ferramentas/cortes.py transcricao.json --remover 12.5-18.0 --json trechos.json
"""
from __future__ import annotations

import argparse
import json
import shlex
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comandos import achar  # noqa: E402
from transcricao import Palavra, hms, ler  # noqa: E402


def trechos(palavras: list[Palavra], pausa: float = 0.7, folga: float = 0.12,
            remover: list[tuple[float, float]] | None = None) -> list[tuple[float, float]]:
    """Trechos [ini, fim] a manter. Palavra dentro de um intervalo de `remover` sai."""
    remover = remover or []
    vivas = [p for p in palavras
             if not any(a <= (p.ini + p.fim) / 2 <= b for a, b in remover)]
    if not vivas:
        return []
    out = []
    ini, fim = vivas[0].ini, vivas[0].fim
    for p in vivas[1:]:
        cortado_no_meio = any(fim <= a < p.ini or fim < b <= p.ini for a, b in remover)
        if p.ini - fim > pausa or cortado_no_meio:
            out.append((ini, fim))
            ini = p.ini
        fim = p.fim
    out.append((ini, fim))
    return [(round(max(0.0, a - folga), 3), round(b + folga, 3)) for a, b in out]


def ffmpeg(video: str, saida: str, ts: list[tuple[float, float]]) -> str:
    partes, rot = [], []
    for i, (a, b) in enumerate(ts):
        partes.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
        rot.append(f"[v{i}][a{i}]")
    filtro = ";".join(partes) + ";" + "".join(rot) + f"concat=n={len(ts)}:v=1:a=1[v][a]"
    return (f"ffmpeg -y -i {shlex.quote(video)} -filter_complex {shlex.quote(filtro)} "
            f"-map '[v]' -map '[a]' {shlex.quote(saida)}")


def _intervalo(s: str) -> tuple[float, float]:
    a, b = s.split("-")
    return float(a), float(b)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("transcricao")
    ap.add_argument("--pausa", type=float, default=0.7, help="vão em segundos que vira corte (padrão 0.7)")
    ap.add_argument("--folga", type=float, default=0.12, help="respiro antes/depois de cada trecho")
    ap.add_argument("--remover", action="append", type=_intervalo, default=[], help="ini-fim em segundos")
    ap.add_argument("--tirar-comandos", action="store_true", help="remove as falas 'comando … comando'")
    ap.add_argument("--video", help="vídeo bruto (imprime o comando ffmpeg)")
    ap.add_argument("--saida", default="cortado.mp4")
    ap.add_argument("--json", help="grava os trechos em JSON")
    a = ap.parse_args(argv)

    palavras = ler(a.transcricao)
    remover = list(a.remover)
    if a.tirar_comandos:
        remover += [tuple(c["cortar"]) for c in achar(palavras)]
    ts = trechos(palavras, a.pausa, a.folga, remover)
    total = palavras[-1].fim - palavras[0].ini if palavras else 0
    fica = sum(b - a_ for a_, b in ts)
    print(f"{len(ts)} trechos · antes {hms(total)} · depois {hms(fica)} · cortou {hms(total - fica)}")
    for x, y in ts:
        print(f"  manter {hms(x)} → {hms(y)}")
    if a.json:
        Path(a.json).write_text(json.dumps(ts), encoding="utf-8")
    if a.video and ts:
        print("\n" + ffmpeg(a.video, a.saida, ts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
