# Passo 0 — Preparar (antes do passo 1)

## O que você precisa

| o quê | para quê |
|---|---|
| Assinatura paga do Claude + Claude Code | é o editor: lê os arquivos, escreve o código que corta e desenha |
| Um limpador de voz | tira ruído e deixa a voz por igual; com voz limpa a transcrição acerta e o corte cai no lugar certo |
| Um gerador de imagem ou vídeo (o que você já usa) | B-roll, recorte e troca de fundo (passos 3 e 4); conectado ao Claude ou pelo site dele |
| Uma pasta de efeitos sonoros | sons curtos (whoosh suave, toque de papel, caneta), guardados no seu computador |
| Sua gravação | o arquivo da câmera e, se tiver, a gravação de tela |

## Monte a pasta do vídeo

```
meu-video/
  bruto/        ← câmera e tela
  inspiracao/   ← ~5 vídeos cuja edição você admira
  sons/         ← seus efeitos sonoros
```

Abra essa pasta no Claude Code e cole:

```text
Confira a minha preparação. Não gaste nenhum crédito.
1. Liste os arquivos de bruto/, inspiracao/ e sons/.
2. Diga a duração e o tamanho de cada vídeo.
3. Diga se você consegue usar o meu gerador de imagem/vídeo e quanto saldo eu tenho, se ele mostrar.
4. Diga o que falta antes de começar a editar.
```

**O que dá errado:** pular o limpador de voz. O Claude ouve pior as palavras e o corte cai fora do lugar.

Quer tudo num prompt só? Veja `prompts/00-mestre.md`. Quer ir passo a passo? Siga para `prompts/01-estilo.md`.
