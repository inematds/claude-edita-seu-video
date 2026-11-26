# Passo 2 — Peça só os primeiros 60 segundos

Editar o vídeo inteiro na primeira tentativa gasta tempo (e crédito) num resultado que ainda não é o seu.
Trave o estilo num minuto, em 2 ou 3 rodadas, e só depois faça o resto.

**Dica de gravação:** enquanto grava, quando quiser dar uma ordem para a edição, diga **"comando"**, a ordem, e
**"comando"** de novo. Ex.: "comando: corta essa frase, ficou ruim, comando". O kit acha essas falas
(`ferramentas/comandos.py`) e o Claude obedece e tira a fala do vídeo.

Cole no Claude Code:

```text
Meu bruto está em bruto/. Siga estilo/meu-estilo.md.
1. Transcreva o áudio com tempo por palavra (Whisper local) e grave transcricao.json.
2. Rode: python3 ferramentas/comandos.py transcricao.json  — e me mostre as ordens que eu falei.
3. Monte SÓ os primeiros 60 segundos:
   - corte pausas e repetições (python3 ferramentas/cortes.py transcricao.json --tirar-comandos --pausa 0.7);
   - obedeça as ordens faladas;
   - ponha os gráficos e textos que o meu estilo pede, ligados ao que eu estou falando naquele momento.
4. Me entregue o arquivo e uma lista do que você fez em cada trecho (tempo → o quê).
Não faça o vídeo inteiro.
```

**Depois:** assista e responda com o que não ficou do seu jeito ("corta aqui", "texto menor", "gráfico mais cedo").
Conte com 2 ou 3 rodadas. Quando gostar, peça: "grave o que mudou em estilo/meu-estilo.md".

**Gráficos que você gostou:** peça "salve este gráfico como modelo em graficos/<nome>/" — no próximo vídeo ele reaproveita.
