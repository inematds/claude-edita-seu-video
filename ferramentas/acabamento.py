#!/usr/bin/env python3
"""Acabamento "papel" para imagem ou vídeo de apoio (B-roll), em código, sem gastar crédito.

O gerador faz uma imagem simples e real; este script dá o mesmo visual a todas:
  1. menos cor, tom quente, pretos levantados;
  2. textura de papel por cima (opcional, --textura com uma foto/scan de papel);
  3. bordas desfocadas;
  4. bordas escurecidas;
  5. um pouco de grão.

Uso:
  python3 ferramentas/acabamento.py entrada.jpg saida.jpg
  python3 ferramentas/acabamento.py clipe.mp4 clipe-papel.mp4 --textura papel.jpg
  python3 ferramentas/acabamento.py entrada.jpg saida.jpg --so-comando   # só imprime o ffmpeg
"""
from __future__ import annotations

import argparse
import shlex
import subprocess
import sys
from pathlib import Path

VIDEO = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}


def filtro(cor: float = 0.72, quente: float = 0.06, desfoque: int = 18,
           vinheta: float = 0.5, grao: int = 7, textura: bool = False, video: bool = False) -> str:
    """Monta o filter_complex. Entrada [0:v] (e [1:v] = textura, se houver). Saída [out]."""
    partes = [
        # 1. menos cor, tom quente, pretos levantados
        f"[0:v]format=rgb24,eq=saturation={cor:.2f},"
        f"colorbalance=rs={quente:.2f}:gs={quente/3:.3f}:bs={-quente:.2f}:rm={quente/2:.3f}:bm={-quente/2:.3f},"
        "curves=all='0/0.06 0.5/0.52 1/0.97'[base]",
    ]
    ult = "base"
    if textura:
        # 2. textura de papel em modo luz suave, do tamanho da imagem
        partes.append(f"[1:v]format=rgb24[tx0];[tx0][{ult}]scale2ref[tx][b2]")
        partes.append("[b2][tx]blend=all_mode=softlight:all_opacity=0.55[comtx]")
        ult = "comtx"
    # 3. bordas desfocadas: cópia desfocada por cima, com máscara que cresce para as bordas
    partes.append(f"[{ult}]split[nit][paraborrar]")
    partes.append(
        f"[paraborrar]boxblur={desfoque}:2,format=rgba,"
        "geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
        "a='255*min(1,pow(hypot((X-W/2)/(W/2),(Y-H/2)/(H/2)),3))'[borrada]"
    )
    partes.append("[nit][borrada]overlay=format=auto[semborda]")
    # 4. bordas escuras + 5. grão
    flag = "t+u" if video else "u"
    partes.append(f"[semborda]vignette=angle={vinheta:.2f},noise=alls={grao}:allf={flag},format=yuv420p[out]")
    return ";".join(partes)


def comando(entrada: str, saida: str, textura: str | None = None, **kw) -> list[str]:
    video = Path(entrada).suffix.lower() in VIDEO
    cmd = ["ffmpeg", "-y", "-i", entrada]
    if textura:
        cmd += ["-loop", "1", "-i", textura] if video else ["-i", textura]
    cmd += ["-filter_complex", filtro(textura=bool(textura), video=video, **kw), "-map", "[out]"]
    if video:
        cmd += ["-map", "0:a?", "-c:a", "copy", "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium"]
    else:
        cmd += ["-frames:v", "1", "-q:v", "2"]
    cmd.append(saida)
    return cmd


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("--textura", help="foto ou scan de papel (opcional)")
    ap.add_argument("--cor", type=float, default=0.72, help="saturação, 1 = original (padrão 0.72)")
    ap.add_argument("--quente", type=float, default=0.06, help="quanto puxa para o quente (padrão 0.06)")
    ap.add_argument("--desfoque", type=int, default=18, help="força do desfoque das bordas (padrão 18)")
    ap.add_argument("--vinheta", type=float, default=0.5, help="escurecimento das bordas (padrão 0.5)")
    ap.add_argument("--grao", type=int, default=7, help="grão, 0 = sem (padrão 7)")
    ap.add_argument("--so-comando", action="store_true", help="só imprime o comando ffmpeg")
    a = ap.parse_args(argv)
    cmd = comando(a.entrada, a.saida, a.textura, cor=a.cor, quente=a.quente,
                  desfoque=a.desfoque, vinheta=a.vinheta, grao=a.grao)
    if a.so_comando:
        print(shlex.join(cmd))
        return 0
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-1500:])
        return r.returncode
    print(f"pronto: {a.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
