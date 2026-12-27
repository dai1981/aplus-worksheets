## Pódio ou comissão?
Oito atletas. Quantos pódios (ouro, prata, bronze)? 8 × 7 × 6 = 336. Quantas equipes de 3 para o revezamento? Agora Ana-Bia-Cris e Cris-Ana-Bia são a **mesma** equipe. Cada equipe foi contada 6 vezes. 336 ÷ 6 = **56**.

Toda a diferença está em uma pergunta: **trocar a ordem muda o resultado?**

!flow uso todos os elementos? permutação ; escolho alguns, a ordem importa: arranjo ; escolho alguns, a ordem não importa: combinação | Pergunte nesta sequência.

## As fórmulas são atalhos
- Pₙ = n!
- A(n, p) = {n!//(n − p)!}
- C(n, p) = {n!//p! · (n − p)!}

Na prática: comece a multiplicar por n, com p fatores. Para combinação, divida por p!.

::: C(10, 4)
? 10 · 9 · 8 · 7 = 5.040
4! = 24
= 210
:::

E 0! = 1: há um único jeito de não fazer nada.

## Escolher é também deixar de fora
C(10, 7) = C(10, 3) = 120. Escolher 7 convidados é o mesmo que escolher 3 excluídos. Use o lado menor.

## Letras repetidas
BANANA: se as letras fossem diferentes, 6! = 720. Mas os três A trocados entre si não mudam nada (3!), nem os dois N (2!). 720 ÷ 12 = **60**.

Caminhos em uma cidade quadriculada, 5 quadras a leste e 3 ao norte: são anagramas de LLLLLNNN: {8!//5! · 3!} = 56.

## Bloco e separação
::: Seis amigos em fila, dois deles **não** querem ficar juntos
? Total: 720
Juntos: 5! × 2 = 240
= 480
:::

## Combinar grupos
::: Comissão com 2 professoras de 5 e 3 alunos de 8
? C(5, 2) = 10. C(8, 3) = 56.
«e»: multiplique
= 560
:::

::: Com **pelo menos** uma mulher: 4 pessoas entre 6 mulheres e 4 homens
? Todas: C(10, 4) = 210. Só homens: 1.
= 209
:::

O erro sutil: escolher 1 mulher (6) e completar com 3 quaisquer (84), 504. Conta-se a mesma comissão várias vezes.

## Círculos
Cinco pessoas em mesa redonda: 5! ÷ 5 = 4! = 24. Girar a mesa não muda quem está ao lado de quem.

## Mega-Sena
C(60, 6) = **50.063.860**. Se você fizer um jogo diferente por semana, ganhará em média uma vez a cada 960 mil anos. Um jogo de 7 números equivale a 7 jogos simples, e custa exatamente isso.

## Triângulo de Pascal
Escrevam C(n, p) em linhas, de n = 0 até n = 8. Descubram por que cada número é a soma dos dois de cima (pensem em um elemento especial: ele entra ou não?). Somem cada linha. Pintem os ímpares até a linha 15: que figura aparece? Expliquem a soma com subconjuntos: cada elemento tem duas escolhas.
