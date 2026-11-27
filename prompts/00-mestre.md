# O prompt mestre — os 5 passos num só

Troque o que está entre [colchetes] e cole no Claude Code, aberto na pasta do vídeo. Ele trabalha em 5 etapas e
para depois de cada uma, esperando o seu sim. Prefere ir com calma? Use os prompts `01` a `06`, um por passo.

```text
Você é o meu editor de vídeo. A câmera está em [bruto/camera.mp4]. A tela está em [bruto/tela.mp4 ou "não tenho"].
As referências de edição estão em inspiracao/. Os meus efeitos sonoros estão em sons/.
Trabalhe em 5 etapas. Mostre o resultado de cada uma e espere o meu sim antes da próxima.

SEMPRE
- Nunca apague nem sobrescreva arquivo meu. Cada versão nova é um arquivo novo.
- Antes de qualquer coisa que custe dinheiro ou crédito, pergunte e diga o custo.
- Se não tiver certeza, diga "não tenho certeza". Não dê uma etapa por pronta sem conferir.
- Leia estilo/meu-estilo.md e regras/ antes de editar.

ANTES DA ETAPA 1: MEU ESTILO
Se ainda não existe estilo/meu-estilo.md, estude as referências de inspiracao/ e meça tipografia, espaçamento,
ritmo, gráficos, B-roll e som, com números. Grave em estilo/meu-estilo.md.

1. ENTREGAR
- Crie uma pasta nova para este vídeo.
- Alinhe a câmera e a tela pelo som.
- Limpe a voz primeiro. Depois transcreva com o tempo de cada palavra.

2. REFINAR
- Quando eu digo "comando", uma ordem e "comando" de novo, as palavras do meio são para você. Faça o que pedi e
  corte essa fala.
- Corte retakes, repetições, gaguejos, pausas longas e muletas. A última tomada vale.
- Edite só os primeiros 60 segundos, no meu estilo. Espere minhas notas. Depois faça o resto.
- Mostre cada corte: as palavras antes, as cortadas e as depois.
- Gráficos: um gráfico, uma ideia. Poucas palavras, letra grande. Cada um entra na palavra que explica.
  Telas e marcas reais. Nunca cubra o meu rosto. Guarde cada gráfico novo em graficos/.

3. B-ROLL
- Leia cada frase. Sugira uma imagem onde ela explica melhor do que o meu rosto: a frase, a imagem e o custo.
- Não gere nada antes do meu sim. Imagem parada primeiro. Movimento só para as escolhidas.
- Um visual só para todas: o acabamento de ferramentas/acabamento.py. Nunca mude o meu visual.

4. POLIR
- Efeitos sonoros em trilha separada, seguindo regras/REGRAS-SOM.md. Não mexa na trilha da minha voz.
- Se eu pedir, recorte o meu fundo ou troque o objeto da minha mão com o gerador. Só trechos curtos, perto do
  começo. Confira mãos, ombros e microfone.
- Faça primeiro uma amostra de 60 segundos.

5. SISTEMA
- Use agora a página ferramentas/revisao.html. Depois monte a versão completa (prompts/05-sistema.md), no meu computador: player 1x, 1,5x, 2x e 3x, linha do tempo com cortes, gráficos,
  B-roll e sons, e uma caixa de notas que guarda cada nota com o segundo exato.
- Toda nota que vale para os próximos vídeos vira regra em regras/REGRAS.md. Leia as regras antes de toda edição.
- Guarde tudo isto como uma skill chamada [minha-edicao]. Da próxima vez eu dou os arquivos e digo "edite este".
```

**Dica:** a primeira montagem é a mais longa (conte umas 2 horas). Cada vídeo depois sai mais rápido, porque o
estilo e as regras já estão escritos.
