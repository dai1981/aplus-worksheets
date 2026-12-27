## O cadeado da bicicleta
Quatro rodinhas, cada uma de 0 a 9. Quantas senhas um ladrão precisaria testar? 10 × 10 × 10 × 10 = **10.000**. A 3 segundos cada, mais de 8 horas. Com uma rodinha a mais, dez vezes isso.

Cada etapa **multiplica** o total. Por isso senhas longas são fortes.

## O roteiro de perguntas
1. Quantas etapas (posições) há?
2. Quantas opções em cada uma?
3. Pode repetir?
4. Alguma posição tem restrição? **Comece por ela.**

## Com e sem repetição
| Senha de 3 algarismos | Conta | Total |
| pode repetir | 10 × 10 × 10 | 1.000 |
| sem repetir | 10 × 9 × 8 | 720 |

## O zero na frente
Números de três algarismos: 9 × 10 × 10 = 900, porque a centena não pode ser zero. Uma **senha** pode começar com 0; um **número** não.

::: Números de 3 algarismos distintos
? Centena: 9 (sem o 0). Dezena: 9 (o 0 volta, sai o usado). Unidade: 8.
9 × 9 × 8
= 648
:::

## Restrição no fim
::: Pares de 3 algarismos distintos com 1, 2, 3, 4, 5
? Unidade primeiro: 2 ou 4, 2 opções.
Centena: 4. Dezena: 3.
2 × 4 × 3
= 24
:::

Quem começa pela centena não sabe quantos pares sobraram.

## Dividir em casos
::: Pares de 3 algarismos distintos, com 0 a 9
? Termina em 0: 9 × 8 = 72
Termina em 2, 4, 6 ou 8: 4 opções; centena 8; dezena 8: 256
72 + 256
= 328
:::

Os casos são separados: **somamos**. Dentro de cada caso, **multiplicamos**.

## Filas
Cinco pessoas em fila: 5 × 4 × 3 × 2 × 1 = 120. Esse produto se chama 5! (cinco **fatorial**). E se Ana e Bia querem ficar juntas? Trate-as como um bloco: 4! = 24 filas, vezes 2 ordens do bloco: 48.

Anagramas de PATO: 4! = 24. Os de OVO são só 3, porque os dois O são iguais: 6 ÷ 2.

## Contar o que não quero
Senhas de 3 algarismos com **pelo menos** um repetido: 1.000 − 720 = 280.

## Quão forte é a senha?
Comparem: (a) 8 algarismos; (b) 8 letras minúsculas; (c) 8 caracteres entre letras minúsculas, maiúsculas e algarismos; (d) 4 palavras sorteadas de uma lista de 7.000. Calculem as possibilidades em notação científica. Um programa que testa um bilhão por segundo levaria quanto tempo em cada caso? Que recomendação vocês fariam à família?
