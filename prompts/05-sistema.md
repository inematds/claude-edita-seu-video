# Passo 5 — Sistema: cada correção vira regra

Na próxima conversa o Claude não lembra de nada. Se você explica o estilo de novo a cada vídeo, não tem sistema,
tem retrabalho. O passo 5 transforma toda correção que você deu em **regra escrita**, num arquivo que ele lê
antes de começar qualquer edição.

Cole no Claude Code ao fim de cada vídeo:

```text
Revise esta conversa e os comentários de revisão deste vídeo.
1. Cada correção que eu fiz e que vale para os próximos vídeos vira UMA regra em regras/REGRAS.md
   (uma linha, curta, testável — ex.: "uma página, uma ideia", "no máximo 4 palavras na tela",
   "a última tomada vale: retake, pausa e respiração saem").
2. Não duplique regra que já existe; se uma nova contradiz uma antiga, me pergunte qual fica.
3. Garanta que o CLAUDE.md desta pasta manda ler estilo/meu-estilo.md e regras/REGRAS.md antes de editar.
```

E no começo de todo vídeo novo, basta:

```text
Vídeo novo em bruto/. Siga o CLAUDE.md. Comece pelos primeiros 60 segundos.
```

**Shorts:** o mesmo sistema, com um arquivo de regras para o vertical (`regras/REGRAS-SHORTS.md`): rosto em cima
ou embaixo, texto no centro, até 60 s.

**Quanto tempo leva:** o primeiro vídeo é o mais longo (conte umas 2 horas, entre estilo, edição e regras).
Cada vídeo seguinte leva menos, porque as regras já estão escritas.
