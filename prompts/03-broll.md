# Passo 3 — B-roll: a imagem que você não filmou

B-roll é a imagem de apoio que aparece enquanto você fala (a mão no café, a estrada, o cartão na mesa).
O Claude lê cada frase, propõe a imagem certa e só gera o que você aprovar.

Serve **qualquer gerador de imagem ou vídeo que você já usa** (conectado ao Claude ou pelo site dele, baixando o
arquivo para `broll/`). O kit não depende de nenhum.

## Como funciona

1. O Claude lê cada frase da edição.
2. Propõe as ideias primeiro, como cartões: a frase, a imagem, o custo. Nada é gerado ainda.
3. Você escolhe **um visual só** para o vídeo inteiro.
4. Para cada ideia aprovada, ele faz **uma imagem parada**.
5. Você escolhe as vencedoras. **Só elas ganham movimento.**
6. Cada imagem entra nas palavras exatas que ela explica.

## Ideias primeiro, sem gastar

```text
Leia cada frase da minha edição (transcricao.json) e estilo/meu-estilo.md.
Ache as frases em que uma imagem explica melhor do que o meu rosto.
Para cada uma me dê: a frase, a imagem em uma linha (o que se vê, a câmera, a luz), o tempo em que ela entra
(3 a 5 s) e o custo como imagem parada e como clipe, no meu gerador.
Não gere nada. Espere.
Quando eu disser sim a uma ideia: faça UMA imagem parada.
Quando eu escolher uma vencedora: dê movimento a ela, 5 segundos, câmera lenta.
Diga o saldo antes e depois de cada etapa.
Grave broll/lista.json (tempo, arquivo, pedido usado).
```

**Por que imagem parada primeiro:** um clipe de vídeo custa muitas vezes mais que uma imagem, e a maioria das
ideias não fica no corte final. Peça a imagem em palavras simples, como "um cartão desliza pela mesa até o
notebook". A imagem pode ter você.

## Um visual só: o acabamento "papel"

Um visual igual em todas as imagens faz o vídeo parecer uma peça só. O acabamento vale só para o B-roll; você
continua como é.

**1. Peça ao gerador uma imagem simples e real** (não peça papel nem moldura; isso o código põe):

```text
Imagem parada:
[ASSUNTO], sobre uma mesa de madeira, uma luz quente vindo de cima à esquerda, luz baixa, sombras suaves e
profundas, cores quentes e contidas, assunto no terço do meio, espaço escuro em volta, foto 35 mm,
fundo desfocado, sem texto, sem moldura, imagem inteira.

Movimento (só para a vencedora):
aproximação lenta, 5 segundos, quase parado, luz quente, poeira na luz, sem tremer.
```

**2. Dê o acabamento em código, sem crédito:**

```bash
python3 ferramentas/acabamento.py broll/cafe.jpg broll/cafe-papel.jpg --textura papel.jpg
python3 ferramentas/acabamento.py broll/cafe.mp4 broll/cafe-papel.mp4 --textura papel.jpg
```

Ele faz as 5 camadas: menos cor com tom quente e pretos levantados → textura de papel por cima (opcional: uma foto
ou scan de uma folha de papel) → bordas desfocadas → bordas escurecidas → um pouco de grão. Ajuste com `--cor`,
`--quente`, `--desfoque`, `--vinheta` e `--grao`, e grave os valores que você gostou em `estilo/meu-estilo.md`.

**A regra:** toda imagem de apoio explica a frase em que está.

**O que dá errado:** fazer os clipes primeiro. Custam muito mais e a maioria não entra.

## Trocar o fundo

Ele recorta você e põe outro cenário, sem tela verde. Funciona em trechos curtos, de segundos, não num vídeo
inteiro. Use no começo, onde segurar a atenção mais importa. Como conferir o recorte: `prompts/04-polir.md`.
