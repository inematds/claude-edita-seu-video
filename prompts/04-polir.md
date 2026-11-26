# Passo 4 — Polir: comentários no tempo exato + som

Revisar falando "lá pelo meio, sabe aquela parte…" não funciona. Abra `ferramentas/revisao.html` no navegador
(é um arquivo, não precisa de internet), abra o vídeo, assista em **2× ou 3×** e, onde quiser mudar, aperte **C** e
escreva. Cada comentário fica com o tempo. No fim, "Baixar para o Claude (.json)".

Cole no Claude Code:

```text
Em revisao/ está o arquivo de comentários (.json) da página de revisão. Cada comentário tem o tempo.
1. Para cada comentário: diga o que vai mudar, faça, e marque como feito.
2. Se um comentário for gosto geral (não só aquele ponto), proponha uma regra para estilo/meu-estilo.md.
3. Som:
   - efeitos: use só os arquivos da pasta sons/ (minha biblioteca), nos momentos que o estilo pede;
   - voz: normalize para -14 LUFS e pico máximo -1 dBTP (ffmpeg loudnorm, duas passadas);
   - trilha sempre abaixo da voz.
4. Me entregue o vídeo novo e a lista do que mudou.
```

**Biblioteca de sons:** baixe uma vez os efeitos que combinam com você (de um banco de efeitos sonoros que você
assina ou gratuito) e guarde em `sons/` com nomes claros (`whoosh-curto.wav`, `clique.wav`). O Claude reusa em todo vídeo.

**Voz limpa:** se a gravação tem ruído ou eco, passe antes num limpador de voz (há serviços com algumas horas grátis).
As pessoas perdoam imagem simples; não perdoam áudio ruim.
