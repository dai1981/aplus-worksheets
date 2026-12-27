## Aposte na soma
Dois dados. Você ganha se a soma for 7. Seu adversário, se for 12. Justo?

São 6 × 6 = **36** resultados. A soma 12 só aparece com (6, 6). A soma 7, com (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) e (6, 1).

| Soma | 2 | 3 | 4 | 5 | 6 | 7 |
| Jeitos | 1 | 2 | 3 | 4 | 5 | 6 |

Do 8 ao 12 os jeitos descem: 5, 4, 3, 2, 1. Total: 36. A chance do 7 é {6/36} = {1/6}; a do 12, {1/36}. Seis vezes menor.

## (1, 6) e (6, 1) são dois
Pinte um dado de azul e outro de vermelho. «Azul 1, vermelho 6» é diferente de «azul 6, vermelho 1». A cor não muda a física dos dados. Quem conta só um chega a 21 resultados, que **não** são igualmente prováveis.

## Contar pelo contrário
::: Chance de pelo menos um 6 em dois dados
? Sem nenhum 6: 5 × 5 = 25 casos
Com pelo menos um: 36 − 25 = 11
= {11/36}, perto de 31%
:::

Não é {1/6} + {1/6} = {12/36}: assim, o (6, 6) seria contado duas vezes.

## Frequência relativa
É a proporção observada. Uma turma lançou dois dados 180 vezes e obteve soma 7 em 34. Frequência: 34 ÷ 180 ≈ 0,189. Previsto: 0,167. Está dentro do que se espera de poucas repetições.

!trend 0 5 25 20:25 50:22 100:19 300:18 600:17 1000:16.8 | Porcentagem de somas 7 conforme o número de lançamentos. Aproxima-se de 16,7%.

## Quando não há simetria
Lançar uma tampinha: cair virada para cima ou para baixo não tem chances iguais. Só o experimento responde. Se em 500 lançamentos ela caiu para cima em 340, estimamos 0,68.

O mesmo vale para previsão do tempo, acidentes e eficácia de vacinas: probabilidades **estimadas** por frequências, com muitos dados.

## Simular
Para não lançar mil dados, um programa sorteia. Algoritmo:

1. Zere o contador.
2. Repita 1.000 vezes: sorteie a e b de 1 a 6; se a + b = 7, some 1 ao contador.
3. Mostre contador ÷ 1.000.

## Previsão para grupos
Se a chance de um cliente aceitar uma oferta é 0,2, em 400 clientes esperamos **perto de** 80. Não exatamente. E nada se pode afirmar sobre um cliente específico.

## Corrida de cavalos
Onze cavalos, numerados de 2 a 12. Lançam-se dois dados e avança o cavalo da soma. Ganha quem andar 8 casas. Antes de jogar, cada um escolhe um cavalo e justifica. Joguem 5 corridas. Depois proponham distâncias diferentes para que todos tenham chances parecidas. Que cavalo deveria correr 1 casa?
