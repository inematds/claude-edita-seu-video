import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))

from comandos import achar  # noqa: E402
from cortes import ffmpeg, trechos  # noqa: E402
from transcricao import Palavra, ler  # noqa: E402
import acabamento  # noqa: E402
import shutil  # noqa: E402


def frase(texto, ini=0.0, passo=0.4):
    return [Palavra(t, round(ini + i * passo, 2), round(ini + i * passo + 0.3, 2)) for i, t in enumerate(texto.split())]


class Comandos(unittest.TestCase):
    def test_par_de_chaves(self):
        p = frase("oi pessoal Comando, corta essa frase, comando. seguindo")
        c = achar(p)
        self.assertEqual(len(c), 1)
        self.assertEqual(c[0]["instrucao"], "corta essa frase")
        self.assertTrue(c[0]["fechado"])

    def test_ingles_e_dois_comandos(self):
        p = frase("a command add graphic command b comando slower here comando c")
        self.assertEqual([x["instrucao"] for x in achar(p)], ["add graphic", "slower here"])

    def test_chave_sem_par_fecha_no_limite(self):
        p = frase("comando tira isso " + " ".join(["x"] * 80))
        c = achar(p, max_palavras=5)
        self.assertFalse(c[0]["fechado"])
        self.assertEqual(c[0]["instrucao"], "tira isso x x x")

    def test_sem_comando(self):
        self.assertEqual(achar(frase("nada para fazer aqui")), [])


class Cortes(unittest.TestCase):
    def test_pausa_vira_corte(self):
        p = frase("um dois tres") + frase("quatro cinco", ini=5.0)
        ts = trechos(p, pausa=0.7, folga=0)
        self.assertEqual(len(ts), 2)
        self.assertEqual(ts[1][0], 5.0)

    def test_remover_trecho(self):
        p = frase("um dois tres quatro cinco seis")  # 0.0 .. 2.3
        ts = trechos(p, pausa=5, folga=0, remover=[(0.75, 1.55)])
        self.assertEqual(len(ts), 2)
        falas = sum(b - a for a, b in ts)
        self.assertLess(falas, 2.3)

    def test_ffmpeg_concat(self):
        cmd = ffmpeg("bruto.mp4", "out.mp4", [(0, 1), (2, 3)])
        self.assertIn("concat=n=2", cmd)


class Leitura(unittest.TestCase):
    def test_srt_e_json(self):
        with tempfile.TemporaryDirectory() as d:
            srt = Path(d, "a.srt")
            srt.write_text("1\n00:00:01,000 --> 00:00:03,000\nola mundo bom dia\n\n2\n00:00:04,000 --> 00:00:05,000\n<i>fim</i>\n", encoding="utf-8")
            p = ler(srt)
            self.assertEqual([x.texto for x in p], ["ola", "mundo", "bom", "dia", "fim"])
            self.assertAlmostEqual(p[1].ini, 1.5)
            js = Path(d, "b.json")
            js.write_text(json.dumps({"segments": [{"start": 0, "end": 1, "text": "x", "words": [
                {"word": " comando", "start": 0, "end": .2}, {"word": " corta", "start": .3, "end": .5},
                {"word": " comando", "start": .6, "end": .8}]}]}), encoding="utf-8")
            self.assertEqual(achar(ler(js))[0]["instrucao"], "corta")

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            srt = Path(d, "a.srt")
            srt.write_text("1\n00:00:00,000 --> 00:00:04,000\nisso comando corta comando aquilo\n", encoding="utf-8")
            r = subprocess.run([sys.executable, str(RAIZ / "ferramentas/cortes.py"), str(srt), "--tirar-comandos",
                                "--video", "v.mp4"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("ffmpeg", r.stdout)
            self.assertIn("2 trechos", r.stdout)


class Pagina(unittest.TestCase):
    def test_revisao_autocontida(self):
        h = (RAIZ / "ferramentas/revisao.html").read_text(encoding="utf-8")
        self.assertNotIn("http://", h)
        self.assertNotIn("<script src", h)
        for x in ("playbackRate", "comentarios", "localStorage"):
            self.assertIn(x, h)


class Acabamento(unittest.TestCase):
    def test_filtro_tem_as_cinco_camadas(self):
        f = acabamento.filtro(textura=True)
        for parte in ("saturation=", "colorbalance", "blend=all_mode=softlight", "boxblur", "vignette", "noise"):
            self.assertIn(parte, f)
        self.assertNotIn("softlight", acabamento.filtro(textura=False))

    def test_video_mantem_audio_e_imagem_um_quadro(self):
        v = acabamento.comando("a.mp4", "b.mp4", "papel.jpg")
        self.assertIn("0:a?", v)
        self.assertIn("-loop", v)
        i = acabamento.comando("a.jpg", "b.jpg")
        self.assertIn("-frames:v", i)

    @unittest.skipUnless(shutil.which("ffmpeg"), "sem ffmpeg")
    def test_gera_imagem_de_verdade(self):
        with tempfile.TemporaryDirectory() as d:
            ent, sai = f"{d}/in.jpg", f"{d}/out.jpg"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=320x180",
                            "-frames:v", "1", ent], check=True)
            self.assertEqual(acabamento.main([ent, sai]), 0)
            self.assertGreater(Path(sai).stat().st_size, 1000)


if __name__ == "__main__":
    unittest.main()
