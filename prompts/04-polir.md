# Passo 4 — Polir: comentários no tempo exato, som, recorte

Polir é a última etapa, e só nos trechos que ficam.

## Comentários no segundo exato

Revisar falando "lá pelo meio, sabe aquela parte…" não funciona. Abra `ferramentas/revisao.html` no navegador
(é um arquivo, não precisa de internet), abra o vídeo, assista em **2× ou 3×** e, onde quiser mudar, aperte **C** e
escreva. Cada comentário fica com o tempo. No fim, "Baixar para o Claude (.json)".

```text
Em revisao/ está o arquivo de comentários (.json) da página de revisão. Cada comentário tem o tempo.
1. Para cada comentário: diga o que vai mudar, faça, e marque como feito.
2. Se um comentário for gosto geral (não só aquele ponto), proponha uma regra para regras/REGRAS.md.
3. Me entregue o vídeo novo e a lista do que mudou.
```

## Voz

Antes dos efeitos, acerte a voz: se tem ruído ou eco, passe num limpador de voz (há serviços com algumas horas
grátis); depois normalize para -14 LUFS e pico de -1 dBTP (ffmpeg `loudnorm`, duas passadas). As pessoas perdoam
imagem simples; não perdoam áudio ruim. Os efeitos, depois, **não mexem** nessa trilha.

## Efeitos sonoros, com regra

Pôr efeito em todo gráfico e em todo corte deixa o vídeo com cara de barato. O kit traz 14 regras e uma tabela de
"qual som para qual momento" em `regras/REGRAS-SOM.md`. O caminho é listar todos os momentos possíveis e depois
**tirar** a maioria.

```text
Ponha efeitos sonoros nos trechos que eu aprovei. Meus sons estão em sons/. Siga regras/REGRAS-SOM.md.
1. Primeiro liste os sons da pasta: nome, tipo, duração e volume. Não toque nenhum.
2. Liste todos os momentos que poderiam ter som. Depois tire a maioria com as regras.
3. Me entregue dois arquivos: o vídeo limpo e o vídeo com sons. E a lista: tempo, som, nível, motivo.
   Diga o que você tirou e por quê.
4. Faça primeiro uma amostra de 60 segundos. Eu escuto e digo sim.
```

**O que dá errado:** um som em cada gráfico e em cada corte.

**Biblioteca de sons:** baixe uma vez os efeitos que combinam com você (de um banco de efeitos que você assina ou
gratuito) e guarde em `sons/` com nomes claros (`whoosh-suave.wav`, `toque-papel.wav`, `caneta.wav`).

## Recorte e troca de fundo (opcional)

O gerador que você usa recorta você do fundo; o Claude confere o recorte e põe você em outro cenário. Cada cenário
é uma imagem parada, descrita em uma linha. Use em trechos curtos, perto do começo.

```text
Confira o recorte antes de renderizar.
1. Mostre 5 quadros sobre fundo cinza: a borda do boné ou do cabelo, os dois ombros, as mãos, um movimento
   rápido e um quadro com a mão perto do microfone.
2. Diga cada quadro em que falta uma parte de mim ou em que estou atrás do microfone.
3. Se faltar algo, faça um segundo recorte e junte os dois. Guarde todas as versões anteriores.
4. Ponha uma luz suave atrás da minha cabeça e dos ombros em cada cenário novo.
5. Se não ficar limpo, diga "rascunho" e explique por quê.
```

**Trocar o objeto da mão:** o gerador também troca o que você segura, por poucos segundos de cada vez. Use no
começo do vídeo, onde a pessoa decide se fica.

```text
Pegue o trecho de [início] a [fim]. Com o meu gerador, troque o [objeto] da minha mão por [novo objeto].
Mantenha o meu rosto, as mãos, a voz e o tempo iguais. Diga o custo antes. Mostre antes e depois.
```

**Grave pensando no recorte:** use uma cor de roupa que não está no cenário (preto em sala escura não tem borda);
uma luz atrás de você, na cabeça e nos ombros; mãos no quadro e longe do microfone; sente um palmo à frente do
encosto da cadeira.

**A regra:** polir por último, e só o que fica.
