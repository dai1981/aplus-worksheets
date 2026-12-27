## A informação muda a chance
Tiro uma carta. Chance de ser rei: {4/52}. Alguém espia e diz: «é uma figura». Agora: {4/12}. A carta é a mesma. O que mudou foi o **conjunto de possibilidades**.

P(A | B) = {casos de A e B//casos de B}

Leia «A, sabendo que B». O denominador encolhe para B.

## Em uma tabela
| | Usa óculos | Não usa | Total |
| 2ª A | 12 | 18 | 30 |
| 2ª B | 8 | 32 | 40 |
| total | 20 | 50 | 70 |

::: Três perguntas
? Usa óculos, sabendo que é da A: 12 ÷ 30 = 40%
É da A, sabendo que usa óculos: 12 ÷ 20 = 60%
É da A **e** usa óculos: 12 ÷ 70 ≈ 17%
= o numerador é o mesmo; o denominador conta a história
:::

P(A | B) e P(B | A) são coisas diferentes. Quase todo brasileiro que ganha a Copa joga futebol; quase ninguém que joga futebol ganha a Copa.

## Independência
A e B são independentes se saber de um não altera o outro: P(A | B) = P(A). Aí, e só aí, P(A e B) = P(A) · P(B).

Na tabela: P(óculos) = {20/70} ≈ 29%, mas na turma A são 40%. **Não** são independentes.

## Sucessão: árvore
::: Urna com 5 azuis e 3 brancas, duas retiradas sem reposição
? AA: {5/8} · {4/7} = {20/56}
AB: {5/8} · {3/7} = {15/56}
BA: {3/8} · {5/7} = {15/56}
BB: {3/8} · {2/7} = {6/56}
= soma {56/56}
:::

Cores diferentes: {30/56}. A segunda ser branca, sem saber a primeira: {15/56} + {6/56} = {3/8}. A mesma chance da primeira! Quem tira depois não tem desvantagem.

## Inverter com Bayes
Um sistema marca como «spam» 98% dos spams e, por engano, 3% das mensagens boas. 40% dos e-mails são spam. Um e-mail foi marcado: é spam mesmo?

Em 1.000: 400 spams, 392 marcados; 600 bons, 18 marcados. 392 ÷ 410 ≈ **96%**.

Se só 1% fosse spam: 9,8 contra 29,7. Apenas 25%! O mesmo filtro, conclusões opostas. Sempre pergunte qual é a **taxa de base**.

Trabalhe com 1.000 ou 10.000 casos imaginários. É mais claro que a fórmula.

## Repetir até conseguir
Chance de 0,2 em cada tentativa independente. Primeiro sucesso na 3ª: 0,8 · 0,8 · 0,2 = 12,8%. Pelo menos um em cinco: 1 − 0,8⁵ ≈ 67%, e não 100%.

## No tribunal
«A chance de um inocente ter este DNA é 1 em 1 milhão. Logo, a chance de ele ser inocente é 1 em 1 milhão.» Inversão indevida. Em um país de 200 milhões, 200 pessoas teriam o mesmo perfil. É preciso mais evidência.

## Teste rápido na turma
Coloquem 100 feijões em um saco: 5 pintados («doentes»). O «teste» acerta 90%: para cada feijão sorteado, usem um número de 1 a 10 para decidir se o resultado sai errado. Registrem todos os positivos. Quantos são de doentes? Comparem com o cálculo. Repitam com 40 doentes. Escrevam para um leigo por que o mesmo teste ficou mais confiável.
