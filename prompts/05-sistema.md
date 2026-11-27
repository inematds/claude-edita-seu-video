# Passo 5 — Sistema: cada correção vira regra

Na próxima conversa o Claude não lembra de nada. Se você explica o estilo de novo a cada vídeo, não tem sistema,
tem retrabalho. O passo 5 junta três coisas: uma página de revisão, as regras escritas e uma skill.

**Faça primeiro uma edição boa** (passos 1 a 4) e só depois monte o sistema. Montar a página antes de ter uma
edição boa guarda um processo que ainda não funciona.

## 1. Cada correção vira regra

Cole no Claude Code ao fim de cada vídeo:

```text
Revise esta conversa e os comentários de revisão deste vídeo.
1. Cada correção que eu fiz e que vale para os próximos vídeos vira UMA regra em regras/REGRAS.md
   (uma linha, curta, testável, com a data — ex.: "uma tela, uma ideia", "no máximo 4 palavras na tela").
2. Não duplique regra que já existe; se uma nova contradiz uma antiga, me pergunte qual fica.
3. Garanta que o CLAUDE.md desta pasta manda ler estilo/meu-estilo.md e regras/ antes de editar.
```

**A regra:** falou duas vezes? Vira regra.

## 2. A página de revisão completa

O kit já traz uma página simples e testada (`ferramentas/revisao.html`: velocidades e comentário no tempo).
Quando quiser a versão completa, ligada ao seu projeto, peça ao Claude para construí-la:

```text
Monte uma página de revisão das minhas edições. Ela roda só no meu computador.
Leia a pasta do projeto: o vídeo final, a lista de cortes, a lista de gráficos, as ideias de B-roll e a lista de sons.
A página tem:
1. Um player com velocidades: 1x, 1,5x, 2x, 3x.
2. Três chaves ao lado do player: Edição, B-roll, Efeitos. Edição sempre ligada. B-roll põe as imagens por cima
   nos tempos delas. Efeitos toca a trilha de efeitos junto. Tudo ligado é o resultado final.
3. Uma linha do tempo embaixo com quatro faixas: cortes em vermelho, gráficos em azul, B-roll com miniaturas,
   sons como marquinhas. Clicar num bloco leva o player até ele.
4. Uma caixa de notas à direita. Quando eu pauso, o cursor vai para a caixa. Enter envia. Cada nota aparece como
   "Em 2:54 você disse '...'" com a minha nota embaixo. Grave cada nota num arquivo, com o tempo.
5. Uma área embaixo com três abas: Ideias de B-roll (imagem, frase, custo, Sim e Não), Gráficos (um cartão cada) e
   O que cortei (as palavras antes, as cortadas em vermelho, as depois, e o botão "Pôr de volta").
6. Um sinal de estado: Pronto para revisar, Trabalhando ou Não está pronto, com o motivo.
7. Uma página de Regras: uma regra por linha, com a data e as minhas palavras.
Grave cada clique e cada nota em arquivos na pasta do projeto, e leia antes da próxima edição.
Visual calmo: uma cor de destaque, texto de 14 px ou mais, sem rolagem para o lado.
Teste com o som desligado. Me mostre uma captura de tela quando funcionar.
```

## 3. Guardar como skill

```text
Guarde tudo o que fizemos como uma skill chamada [minha-edicao].
1. Escreva os passos na ordem: som, palavras, cortes, gráficos, ideias de B-roll, minha revisão, render.
2. Mantenha a lista de regras. Toda vez que eu der uma nota, acrescente como regra, com a data.
3. Leia as regras antes de toda edição.
4. Use a página de revisão: o vídeo, a linha do tempo de cada corte, as ideias com o custo e a caixa de notas.
Da próxima vez eu só dou uma pasta e digo "edite este".
```

## 4. Um comando: dois arquivos entram, o primeiro corte sai

```text
Acrescente um comando à minha skill. Eu dou o arquivo da câmera e o da tela.
Ele faz estes passos, em ordem, e imprime uma linha simples para cada um:
1. Projeto: uma pasta nova. Nunca sobrescreva uma antiga.
2. Sincronia: alinhe câmera e tela pelo som.
3. Som: limpe a voz primeiro. Se custar dinheiro, pare e me pergunte.
4. Palavras: cada palavra com o seu tempo.
5. Cortes: corte o trecho antes de eu começar e as falas "comando". Sugira os retakes, as pausas e as muletas.
6. Prévia: uma cópia pequena para a página de revisão.
7. Ideias: gráficos da minha biblioteca e lugares para B-roll, como sugestão. Não gere nada. Não gaste crédito.
Depois imprima o link da página de revisão.
```

**Ainda não é automático:** o comando entrega o primeiro corte e as ideias. Gráficos, B-roll e efeitos continuam
esperando o seu sim, uma etapa de cada vez.

E no começo de todo vídeo novo, basta:

```text
Vídeo novo em bruto/. Siga o CLAUDE.md. Comece pelos primeiros 60 segundos.
```

**Quanto tempo leva:** o primeiro vídeo é o mais longo (conte umas 2 horas, entre estilo, edição e regras).
Cada vídeo seguinte leva menos, porque as regras já estão escritas.
