# CLAUDE.md — claude-edita-seu-video

Kit para o Claude editar vídeo no estilo do dono, em 5 passos (`prompts/01` a `05`).

Antes de editar QUALQUER vídeo nesta pasta:
1. Leia `estilo/meu-estilo.md` (se ainda não existe, comece pelo `prompts/01-estilo.md`) e `regras/REGRAS.md`.
2. Vídeo novo: comece pelos primeiros 60 segundos (`prompts/02-primeiros-60s.md`) e espere o OK.
3. B-roll: proponha a lista e espere a aprovação antes de gerar qualquer imagem/vídeo (custa crédito).
4. Ferramentas: `ferramentas/comandos.py` (ordens faladas), `ferramentas/cortes.py` (pausas e trechos),
   `ferramentas/revisao.html` (comentários com tempo). Testes: `python3 -m unittest discover -s tests`.
5. Commits neste repo: autor `inematds <inematds@gmail.com>`. Nunca commitar vídeo bruto.

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons
