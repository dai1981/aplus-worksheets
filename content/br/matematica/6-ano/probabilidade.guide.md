## Qual é a chance?
«Tenho chance de ganhar?» «Meio a meio: ou ganho, ou não ganho.» Essa resposta é falsa! Ter dois resultados possíveis não significa que eles tenham a **mesma** chance. Ou chove ou não chove, mas no sertão, em agosto, não é meio a meio.

## Calcular
Se todos os resultados têm a mesma chance:

!flow favoráveis ; ÷ possíveis ; probabilidade | De 0, impossível, até 1, certo.

::: Uma urna com 6 azuis, 9 verdes e 5 amarelas
? Total: 20
Azul: {6/20} = {3/10}
= 0,3 = 30%
:::

Três escritas, o mesmo valor. Uma confusão frequente: dividir 6 por 14 (azuis pelas **outras**). O denominador é o total.

## O complementar
A chance de **não** sair azul: 1 − 0,3 = 0,7. Muitas vezes é mais fácil calcular o que não queremos e subtrair de 1.

## Experimentar
Probabilidade é previsão. **Frequência relativa** é o que ocorreu: vezes que saiu ÷ total de tentativas.

| Lançamentos da moeda | Caras | Frequência |
| 10 | 7 | 0,70 |
| 100 | 56 | 0,56 |
| 1.000 | 509 | 0,509 |

Com poucas tentativas, a frequência oscila. Com muitas, aproxima-se de 0,5. Dez lançamentos com 7 caras **não** provam que a moeda está viciada.

Repare: a diferença em número de caras pode até crescer (2, 6, 9 a mais que a metade). O que diminui é a diferença **relativa**.

## Quando só resta experimentar
Qual a chance de uma tachinha cair com a ponta para cima? Não há simetria, então não dá para contar casos. Jogue 200 vezes e use a frequência como estimativa.

## Dois lançamentos
!tree moeda(cara(cara,coroa),coroa(cara,coroa)) | Quatro caminhos iguais.

Uma cara e uma coroa, em qualquer ordem: {2/4} = 50%. Duas caras: 25%.

## A falácia do jogador
Saiu coroa cinco vezes. «Agora é a vez da cara!» A moeda não tem memória. A chance continua 50%.

Já ao tirar cartas **sem devolver**, o total muda, e aí o passado importa.

## Loterias
Na Mega-Sena, uma aposta simples tem 1 chance em 50.063.860. Quem jogasse uma vez por semana esperaria, em média, quase um milhão de anos. 1, 2, 3, 4, 5, 6 é tão improvável quanto qualquer outra combinação.

## Simulação
Sem dados à mão? Usem uma planilha com um gerador de números inteiros de 1 a 6. Simulem 60, 600 e 6.000 lançamentos, contem os «6» e calculem a frequência relativa. Façam um gráfico com os três valores e a linha de {1/6} ≈ 0,167. Escrevam em uma frase o que os três pontos mostram.
