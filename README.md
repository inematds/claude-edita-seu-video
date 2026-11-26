# Claude edita seu vídeo

[![Claude edita seu vídeo](guia/assets/banner.jpg)](https://inematds.github.io/claude-edita-seu-video/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Você grava, e a edição come a sua semana. Com o Claude, você entrega o bruto e recebe o vídeo editado **no seu
estilo**: cortes, gráficos, imagens de apoio e som. Este kit é o caminho em 5 passos, com prompts prontos, uma página de revisão e duas
ferramentas pequenas, para isso virar sistema e não começar do zero a cada vídeo.

📖 Guia (landing + passo a passo): **https://inematds.github.io/claude-edita-seu-video/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=OoSlNZaieuE

## O que é

**Gravar é a parte fácil. O que come a semana é editar.** Este kit gratuito ensina o Claude Code (a IA da Anthropic
que trabalha dentro do seu computador) a editar os seus vídeos do seu jeito. Você mostra uns 5 vídeos cuja edição
admira, ele escreve o seu estilo em números, edita primeiro só 1 minuto para você aprovar, propõe as imagens de apoio,
aplica os seus comentários no segundo exato e transforma cada correção em regra. Serve para quem grava aula, para o
pequeno negócio que posta vídeo e para quem cria conteúdo. Precisa de um computador, da assinatura paga do Claude e de duas ferramentas gratuitas que o Claude instala com o seu sim.

## Comece colando isto no Claude Code (aberto na pasta do seu vídeo)

```text
Leia o repositório https://github.com/inematds/claude-edita-seu-video (README, CLAUDE.md, prompts/ e ferramentas/).
Copie para esta pasta o CLAUDE.md, a pasta regras/ e a pasta ferramentas/.
Depois me guie pelo passo 1 (prompts/01-estilo.md): me diga o que colocar na pasta inspiracao/
e não edite nada até eu mandar.
```

## Os 5 passos

| passo | o que você faz | o que o Claude faz | prompt |
|---|---|---|---|
| 1. Estilo | junta ~5 vídeos cuja edição você admira | escreve o seu estilo em números (`estilo/meu-estilo.md`) | `prompts/01-estilo.md` |
| 2. 60 segundos | grava (e fala "comando … comando" para dar ordens) | transcreve, corta, obedece as ordens e edita só 1 minuto; 2–3 rodadas | `prompts/02-primeiros-60s.md` |
| 3. B-roll | aprova a lista de imagens | propõe a imagem certa para cada trecho, gera com o gerador que você já usa e põe no tempo | `prompts/03-broll.md` |
| 4. Polir | comenta no tempo exato, assistindo em 2–3× | aplica cada comentário, põe os seus sons, acerta o volume | `prompts/04-polir.md` |
| 5. Sistema | — | transforma cada correção em regra (`regras/REGRAS.md`) | `prompts/05-sistema.md` |

Serve qualquer gerador de imagem ou vídeo; o kit não depende de nenhum.

## Prova

10 testes passando e o corte de pausas rodado num vídeo real de 3 minutos (180,9 s → 179,6 s, arquivo gerado pelo
ffmpeg). Detalhes em [`exemplos/prova-real.md`](exemplos/prova-real.md).

---

## Instalação técnica

**Pré-requisitos:** Claude Code (assinatura) · `ffmpeg` · Python 3.9+ (só biblioteca padrão) · para transcrever,
um Whisper local (ex.: `faster-whisper`) ou qualquer serviço que devolva SRT/VTT ou JSON com tempo por palavra.

```bash
git clone https://github.com/inematds/claude-edita-seu-video
cd claude-edita-seu-video
python3 -m unittest discover -s tests        # 10 testes
```

| arquivo | o que faz |
|---|---|
| `ferramentas/comandos.py` | acha as ordens faladas "comando … comando" (ou "command") na transcrição, com tempo; `--json` grava a lista |
| `ferramentas/cortes.py` | monta os trechos a manter (tira pausas > `--pausa`, `--remover ini-fim`, `--tirar-comandos`) e imprime o comando ffmpeg (`--video --saida`) |
| `ferramentas/transcricao.py` | lê JSON do Whisper (segments/words), lista de palavras, SRT ou VTT |
| `ferramentas/revisao.html` | página local: abre o vídeo, 1×/1,5×/2×/3×, tecla C comenta no tempo, exporta `.json` para o Claude |
| `prompts/01…05` | um prompt por passo |
| `regras/REGRAS.md` | regras de exemplo; crescem a cada vídeo |
| `regras/REGRAS-SHORTS.md` | regras de exemplo do vídeo vertical (Shorts/Reels) |
| `CLAUDE.md` | manda o Claude ler estilo e regras antes de editar |

Exemplos:

```bash
python3 ferramentas/comandos.py transcricao.json
python3 ferramentas/cortes.py transcricao.json --tirar-comandos --pausa 0.7 --video bruto.mp4 --saida cortado.mp4
xdg-open ferramentas/revisao.html   # ou abra o arquivo no navegador
```

## O processo, do início ao fim

| # | passo | comando | quem faz |
|---|---|---|---|
| 1 | estilo a partir de ~5 referências | `prompts/01-estilo.md` | 🧠 você + Claude |
| 2 | transcrever com tempo por palavra | Whisper local → `transcricao.json` | ⚙️ script |
| 3 | achar as ordens faladas | `python3 ferramentas/comandos.py transcricao.json` | ⚙️ script |
| 4 | cortar pausas e ordens | `python3 ferramentas/cortes.py … --tirar-comandos --video … --saida …` | ⚙️ script |
| 5 | editar os primeiros 60 s, 2–3 rodadas | `prompts/02-primeiros-60s.md` | 🧠 você + Claude |
| 6 | B-roll aprovado e posto no tempo | `prompts/03-broll.md` | 🧠 você + Claude |
| 7 | revisão com comentários no tempo | `ferramentas/revisao.html` → `.json` | 🧠 você |
| 8 | aplicar comentários + som | `prompts/04-polir.md` | 🧠 Claude |
| 9 | correções viram regras | `prompts/05-sistema.md` | 🧠 Claude |

## Licença

MIT. Projetos e cursos gratuitos: https://inema.club
