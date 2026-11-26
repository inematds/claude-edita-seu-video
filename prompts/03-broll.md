# Passo 3 — B-roll: a imagem que você não filmou

B-roll é a imagem de apoio que aparece enquanto você fala (a mão no café, a estrada, o cartão na mesa).
Em vez de caçar banco de imagens, o Claude propõe a imagem certa para cada trecho e você aprova **antes** de gerar.

Serve **qualquer gerador de imagem ou vídeo que você já usa** (conectado ao Claude como conector/MCP, ou pelo
site do gerador, baixando o arquivo). O kit não depende de nenhum.

Cole no Claude Code:

```text
Leia transcricao.json e estilo/meu-estilo.md.
1. Liste os trechos onde uma imagem de apoio ajudaria a entender (no máximo 1 a cada 15 s).
   Para cada um: tempo, o que estou dizendo, a imagem que você sugere e por quê.
2. Escreva o pedido de cada imagem no MEU estilo visual (ex.: papel claro, bordas escuras,
   bordas desfocadas, luz neutra). Mesmo estilo em todas, para parecer uma série.
3. ESPERE eu aprovar a lista. Só gere o que eu aprovar.
4. Depois de gerar (ou de eu colocar os arquivos em broll/), ponha cada um no tempo certo,
   com duração de 2 a 4 s, e grave broll/lista.json (tempo, arquivo, pedido usado).
```

**Estilo assinatura:** uma imagem comum fica "de cinema" com 3 camadas: textura de papel claro, bordas escuras e
bordas desfocadas. Defina isso uma vez em `estilo/meu-estilo.md` e todo B-roll sai igual.

**Trocar o fundo** (ele recorta você e põe outro cenário, sem tela verde): funciona em trechos curtos, de
segundos — não num vídeo de 50 minutos. Use no começo, onde segurar a atenção mais importa.
