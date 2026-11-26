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
