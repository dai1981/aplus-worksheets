## Duas bolas, duas histórias
Uma urna tem 3 bolas verdes e 2 amarelas. Tiro uma, depois outra. Qual a chance de duas verdes? Falta uma informação decisiva: **devolvi** a primeira?

- Com reposição: {3/5} · {3/5} = {9/25} = 36%.
- Sem reposição: {3/5} · {2/4} = {6/20} = 30%.

Na segunda história, a urna **mudou**. Resta uma verde a menos e uma bola a menos.

## Independentes e dependentes
| Situação | Tipo |
| dois lançamentos de dado | independentes |
| sorteio com reposição | independentes |
| duas cartas seguidas, sem devolver | dependentes |
| chover hoje e chover amanhã | dependentes, em geral |

Independentes: P(A e B) = P(A) · P(B). Dependentes: multiplique também, mas a segunda probabilidade é **atualizada**.

## A árvore organiza
!tree início(V_3/5(V_2/4,A_2/4),A_2/5(V_3/4,A_1/4)) | Sem reposição. Ao longo de um caminho, multiplique.

- VV: {6/20}
- VA: {6/20}
- AV: {6/20}
- AA: {2/20}

Soma: {20/20}. Se não der 1, há erro.

::: Uma de cada cor
? VA ou AV: {6/20} + {6/20}
= {12/20} = 60%
:::

«E» ao longo do caminho: multiplica. «Ou» entre caminhos: soma.

## Pelo menos um
::: Quatro lançamentos de dado: pelo menos um 6
? Nenhum 6: ({5/6})⁴ = {625/1296} ≈ 0,482
1 − 0,482
= perto de 52%
:::

Este problema, de um jogador francês do século XVII, ajudou a criar a teoria das probabilidades.

## Reposição quase não importa em grandes populações
De 100.000 eleitores, retirar um muda pouco o total. Por isso as pesquisas podem tratar as respostas como independentes.

## Testes de saúde
Uma doença atinge 1 em cada 100 pessoas. O teste acerta 95% das vezes, em doentes e em saudáveis. Deu positivo: a chance de estar doente é 95%?

Em 10.000 pessoas: 100 doentes, 95 positivos. 9.900 saudáveis, 495 falsos positivos. Entre os 590 positivos, só 95 estão doentes: cerca de **16%**. Por isso se repete o exame.

## Coincidências
A chance de um vizinho sonhar com um número da loteria e acertar é minúscula. Mas entre 200 milhões de brasileiros, algo assim acontece toda semana. Improvável para um, quase certo para **alguém**.

## O programa das três portas
Atrás de uma de três portas há um carro. Você escolhe. O apresentador, que sabe onde ele está, abre outra porta, vazia, e pergunta: quer trocar? Joguem 30 vezes trocando e 30 sem trocar, com três copos. Comparem as frequências. Expliquem com uma árvore por que a troca vence em {2/3} das vezes.
