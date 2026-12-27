## Placas que não se repetem
A placa Mercosul tem o formato LLL N L NN: quatro letras e três algarismos. 26⁴ × 10³ = 456.976.000. A antiga, LLL NNNN: 175.760.000. Trocar **um** algarismo por letra multiplicou as possibilidades por 2,6. Contar bem decidiu a política pública.

## «E» multiplica, «ou» soma
| Palavra | Situação | Conta |
| e | camisa **e** calça | × |
| ou | ônibus **ou** metrô | + |

::: Vou de A a C passando por B ou por D
? Por B: 3 × 4 = 12. Por D: 2 × 5 = 10.
= 22 caminhos
:::

A maioria dos problemas mistura os dois: **some casos**, e em cada caso **multiplique etapas**.

## Organizar o ataque
1. Desenhe um traço para cada decisão.
2. Preencha primeiro a decisão **mais restrita**.
3. O número de opções de um traço depende do que foi escolhido antes? Se sim, talvez precise de casos.
4. Teste o raciocínio com números pequenos, listando tudo.

::: Senhas de 4 algarismos distintos que terminam em ímpar
? Último: 5. Primeiro: 9 restantes. Depois 8 e 7.
5 × 9 × 8 × 7
= 2.520
:::

::: Números de 4 algarismos distintos, ímpares
? Último: 5. Primeiro: não pode ser 0 nem o último: 8.
Meio: 8 e 7.
5 × 8 × 8 × 7
= 2.240
:::

Senha pode começar com zero; número, não. Uma palavra muda 280 casos.

## Quando a restrição se divide
Números **pares** de 3 algarismos distintos: se termina em 0, 9 × 8 = 72. Se termina em 2, 4, 6 ou 8: 4 × 8 × 8 = 256. Total: 328.

Por que separar? Porque o 0 no fim **libera** a primeira posição.

## Contar pelo complemento
Quantas senhas de 5 letras têm **pelo menos** uma vogal? Todas menos as sem vogal: 26⁵ − 21⁵ = 11.881.376 − 4.084.101 = 7.797.275. O caminho direto teria cinco casos.

## Colorir mapas
Quatro estados em volta de um ponto, 3 cores, vizinhos com cores diferentes. A cor do último depende de os dois vizinhos dele serem iguais ou não. Separe:

- 1º e 3º iguais: 3 × 1 × 2 × 2 = 12.
- 1º e 3º diferentes: 3 × 2 × 1 × 1 = 6.

Total: 18. O ENEM já usou variações disso com bandeiras e jardins.

## Quando o computador ajuda
A contagem cresce tão depressa que testar tudo se torna inviável: 60! ordens de visitar 60 cidades passa do número de átomos do universo observável. Contar serve também para saber o que **não** tentar.

## Projeto: uma placa para bicicletas
O município quer emplacar 80 mil bicicletas com um código curto, fácil de lembrar e sem confusão entre 0 e O, 1 e I. Proponham o formato. Calculem quantos códigos há, por quantos anos serviria se a frota crescer 10% ao ano e quantos códigos ofensivos conviria excluir. Defendam a proposta em uma página.
