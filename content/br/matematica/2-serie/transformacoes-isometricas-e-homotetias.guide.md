## Escher e o seu celular
O artista M. C. Escher encheu o plano com lagartos idênticos, só movendo e girando. Seu celular amplia uma foto com dois dedos sem deformá-la. São as duas grandes famílias: **isometrias**, que conservam distâncias, e **homotetias**, que conservam formas.

## As isometrias
| Isometria | Pontos que não se movem |
| reflexão | todos os do eixo |
| rotação | só o centro |
| translação | nenhum |

E a **reflexão com deslizamento**: espelha e avança, como pegadas na areia. Um belo teorema garante: toda isometria do plano é uma dessas quatro.

Em coordenadas:

- eixo x: (x, −y); eixo y: (−x, y); reta y = x: (y, x);
- translação: (x + a, y + b);
- rotação de 90° em torno da origem: (−y, x).

::: Refletir (7, 2) na reta y = x e depois girar 90°
? (2, 7), depois (−7, 2)
= o mesmo que refletir (7, 2) no eixo y
:::

Duas transformações compostas viraram uma só. Isso acontece sempre: experimente outras.

## Homotetia
Um projetor: a lâmpada é o centro O; cada ponto A vai para A′ na mesma reta, com OA′ = k · OA.

!geo O=0,0 A=1.5,0.4 B=2.4,0.6 C=1.7,1.5 -D=3,0.8 -E=4.8,1.2 -F=3.4,3 [DEF] [ABC] AB BC CA DE EF FD ~OD ~OE ~OF | Homotetia de centro O e razão 2.

| k | Efeito |
| k > 1 | amplia |
| 0 < k < 1 | reduz |
| k = −1 | meia-volta |
| k < 0 | passa para o outro lado do centro |

Lados paralelos aos originais, ângulos iguais, comprimentos × |k|, áreas × **k²**.

::: Uma figura de área 12 cm² com k = 1,5
? 12 × 2,25
= 27 cm²
:::

::: Áreas 8 e 50: qual a razão?
? k² = 6,25
= k = 2,5
:::

Com centro na origem: (kx, ky). Com centro em (a, b): subtraia o centro, multiplique, some de volta.

## Compor as duas famílias
Isometria seguida de homotetia dá uma **semelhança**. É por isso que duas figuras semelhantes podem estar giradas e viradas, e ainda assim uma é a ampliação da outra.

## Fractais
Reduza um triângulo com k = {1/2} em três cópias, uma em cada canto. Repita dentro de cada cópia. Surge o triângulo de Sierpinski: partes iguais ao todo. A cada etapa a área é multiplicada por {3/4} e o número de triângulos, por 3.

## Estampa de chita
A chita brasileira usa flores grandes repetidas sobre fundo colorido. Criem um motivo em papel vegetal ou programa. Gerem um tecido usando pelo menos duas isometrias e uma homotetia. Marquem o menor pedaço que, transladado, produz o tecido inteiro. Escrevam as transformações em coordenadas para que um programa o repita sem fim.
