# Claude edita tu video

[![Claude edita tu video](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-edita-seu-video/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Tú grabas y la edición se lleva toda tu semana. Con Claude, entregas el material bruto y recibes el video editado **con tu
estilo**: cortes, gráficos, imágenes de apoyo y sonido. Este kit te guía en 5 pasos, con prompts listos, una página de revisión y dos
herramientas pequeñas, para convertirlo en un sistema y no empezar de cero con cada video.

📖 Guía (landing + paso a paso): **https://inematds.github.io/claude-edita-seu-video/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=OoSlNZaieuE

## Qué es

**Grabar es la parte fácil. Lo que se lleva toda la semana es editar.** Este kit gratuito enseña a Claude Code (la IA de Anthropic
que trabaja dentro de tu computadora) a editar tus videos a tu manera. Le muestras unos 5 videos cuya edición
admiras; escribe tu estilo en números, edita primero solo 1 minuto para que lo apruebes, propone las imágenes de apoyo,
aplica tus comentarios en el segundo exacto y convierte cada corrección en una regla. Sirve para quienes graban clases, para el
pequeño negocio que publica videos y para quienes crean contenido. Necesitas una computadora, una suscripción paga de Claude y dos herramientas gratuitas que Claude instala con tu permiso.

## Empieza pegando esto en Claude Code (abierto en la carpeta de tu video)

```text
Lee el repositorio https://github.com/inematds/claude-edita-seu-video (README, CLAUDE.md, prompts/ y ferramentas/).
Copia a esta carpeta el CLAUDE.md, la carpeta regras/ y la carpeta ferramentas/.
Después guíame por el paso 1 (prompts/01-estilo.md): dime qué poner en la carpeta inspiracao/
y no edites nada hasta que te lo indique.
Respóndeme en español.
```

## Los 5 pasos

| paso | lo que haces | lo que hace Claude | prompt |
|---|---|---|---|
| 1. Estilo | reúne ~5 videos cuya edición admiras | escribe tu estilo en números (`estilo/meu-estilo.md`) | `prompts/01-estilo.md` |
| 2. 60 segundos | grabas (y dices "comando … comando" para dar órdenes) | transcribe, corta, sigue las órdenes y edita solo 1 minuto; 2–3 rondas | `prompts/02-primeiros-60s.md` |
| 3. B-roll | apruebas la lista de imágenes | propone la imagen adecuada para cada fragmento, la genera con el generador que ya usas y la coloca en el momento indicado | `prompts/03-broll.md` |
| 4. Pulir | haces comentarios en el momento exacto mientras ves el video a 2–3× | aplica cada comentario, añade tus sonidos y ajusta el volumen | `prompts/04-polir.md` |
| 5. Sistema | — | convierte cada corrección en una regla (`regras/REGRAS.md`) | `prompts/05-sistema.md` |

Sirve cualquier generador de imágenes o video; el kit no depende de ninguno.

## Prueba

10 pruebas aprobadas y el corte de pausas ejecutado en un video real de 3 minutos (180,9 s → 179,6 s, archivo generado por
ffmpeg). Detalles en [`exemplos/prova-real.md`](exemplos/prova-real.md) (en portugués).

---

## Instalación técnica

**Requisitos previos:** Claude Code (suscripción) · `ffmpeg` · Python 3.9+ (solo biblioteca estándar) · para transcribir,
un Whisper local (p. ej., `faster-whisper`) o cualquier servicio que devuelva SRT/VTT o JSON con tiempo por palabra.

```bash
git clone https://github.com/inematds/claude-edita-seu-video
cd claude-edita-seu-video
python3 -m unittest discover -s tests        # 10 pruebas
```

| archivo | qué hace |
|---|---|
| `ferramentas/comandos.py` | encuentra las órdenes habladas "comando … comando" (o "command") en la transcripción, con tiempo; `--json` guarda la lista |
| `ferramentas/cortes.py` | arma los fragmentos que se conservan (elimina pausas > `--pausa`, `--remover ini-fim`, `--tirar-comandos`) e imprime el comando de ffmpeg (`--video --saida`) |
| `ferramentas/transcricao.py` | lee JSON de Whisper (segments/words), lista de palabras, SRT o VTT |
| `ferramentas/revisao.html` | página local: abre el video, 1×/1,5×/2×/3×, la tecla C permite comentar en el momento; exporta `.json` para Claude |
| `prompts/01…05` | un prompt por paso (en portugués) |
| `regras/REGRAS.md` | reglas de ejemplo; crecen con cada video |
| `regras/REGRAS-SHORTS.md` | reglas de ejemplo para video vertical (Shorts/Reels) |
| `CLAUDE.md` | indica a Claude que lea el estilo y las reglas antes de editar |

Ejemplos:

```bash
python3 ferramentas/comandos.py transcricao.json
python3 ferramentas/cortes.py transcricao.json --tirar-comandos --pausa 0.7 --video bruto.mp4 --saida cortado.mp4
xdg-open ferramentas/revisao.html   # o abre el archivo en el navegador
```

## El proceso, de principio a fin

| # | paso | comando | quién lo hace |
|---|---|---|---|
| 1 | estilo a partir de ~5 referencias | `prompts/01-estilo.md` | 🧠 tú + Claude |
| 2 | transcribir con tiempo por palabra | Whisper local → `transcricao.json` | ⚙️ script |
| 3 | encontrar las órdenes habladas | `python3 ferramentas/comandos.py transcricao.json` | ⚙️ script |
| 4 | cortar pausas y órdenes | `python3 ferramentas/cortes.py … --tirar-comandos --video … --saida …` | ⚙️ script |
| 5 | editar los primeros 60 s, 2–3 rondas | `prompts/02-primeiros-60s.md` | 🧠 tú + Claude |
| 6 | B-roll aprobado y colocado en el momento indicado | `prompts/03-broll.md` | 🧠 tú + Claude |
| 7 | revisión con comentarios en el momento indicado | `ferramentas/revisao.html` → `.json` | 🧠 tú |
| 8 | aplicar comentarios + sonido | `prompts/04-polir.md` | 🧠 Claude |
| 9 | las correcciones se convierten en reglas | `prompts/05-sistema.md` | 🧠 Claude |

## Licencia

MIT. Proyectos y cursos gratuitos: https://inema.club