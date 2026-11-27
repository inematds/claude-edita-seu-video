# Passo 1 — Ensine o seu estilo (material + inspiração)

**Antes:** separe uns 5 vídeos de criadores cuja EDIÇÃO você admira (não o assunto, a edição). Baixe ou tire
prints/trechos de cada um e ponha na pasta `inspiracao/`. Seu bruto vai em `bruto/`.

Cole no Claude Code, aberto na pasta do vídeo:

```text
Na pasta inspiracao/ estão referências de edição que eu gosto. Para cada uma, olhe quadros a cada
poucos segundos (use ffmpeg para extrair) e descreva com NÚMEROS, não com adjetivos:
1. Tipografia: fonte (ou parecida), tamanho relativo, peso, cor, onde fica na tela.
2. Espaçamento e layout: margens, onde fica o rosto, quanto da tela o texto ocupa.
3. Ritmo: a cada quantos segundos muda a imagem; quantas palavras aparecem por vez.
4. Gráficos e animações: que tipo, quanto tempo até o primeiro, como entram e saem.
5. B-roll: quando aparece, quanto dura, que estilo de imagem (foto, ilustração, textura).
6. Som: trilha, efeitos (em que momentos), volume da voz em relação à trilha.

Depois junte o que se repete e grave estilo/meu-estilo.md com uma regra por linha, cada uma
medível (ex.: "troca de imagem a cada 4–6 s", "no máximo 4 palavras na tela", "primeiro gráfico
antes de 1,5 s"). Se não tiver certeza de algo, escreva "não sei" em vez de inventar.
Não edite nada ainda.
```

**Resultado:** `estilo/meu-estilo.md` — o seu estilo escrito em números. É ele que o Claude vai seguir.

## Mais fundo: a folha de medição

Quando quiser medir uma referência com precisão (vale fazer em 2 ou 3 delas):

```text
Para cada vídeo, olhe só os primeiros 60 segundos.
1. Faça folhas de imagens: 2 quadros por segundo, 10 segundos por folha, com o tempo escrito em cada quadro.
2. Ache cada corte. Diga quantos cortes há por minuto e quanto dura cada tomada.
3. Dê nome a cada tomada: rosto, rosto com texto, tela dividida, gravação de tela, gráfico cheio, B-roll,
   cartão de título. Diga quantos segundos de cada tipo.
4. Os 3 primeiros segundos: o que aparece, o que é dito, que texto surge.
5. Texto: o jeito da fonte, o peso, a cor, o tamanho em % da altura da tela, a posição, quantas palavras por vez.
6. Cor e textura: as 5 cores principais em código hex, o fundo, o grão, as bordas.
7. Som: tem música desde o começo? qual o andamento? cada efeito com o tempo e a coisa em que ele cai.
8. Os três movimentos que fazem esse estilo. Um ponto fraco.
Meça, não chute. O que não der para medir, escreva "não tenho certeza".
Não toque nenhum som em voz alta. Baixe um vídeo de cada vez.
```

**A regra:** mostre ao Claude como é o bom antes de pedir.

**O que dá errado:** pedir "deixa bonito". Sem números, toda edição sai com a mesma cara de IA.
