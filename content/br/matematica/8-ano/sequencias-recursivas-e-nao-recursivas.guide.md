## Duas maneiras de dar a receita
«Comece com 5 e vá somando 3.» «Multiplique a posição por 3 e some 2.» As duas produzem 5, 8, 11, 14, 17…

A primeira é **recursiva**: olha para trás. A segunda é **não recursiva**: vai direto. Qual é melhor? Depende da pergunta.

| Pergunta | Melhor |
| Qual o próximo termo? | recursiva |
| Qual o 200º termo? | não recursiva |
| Como programar um laço? | recursiva |

## Ler a notação
a₁ = 5; aₙ = aₙ₋₁ + 3. O índice n − 1 significa «o anterior». Sem o a₁, a lei não define nada: 1, 4, 7… também soma 3.

Não confunda aₙ₋₁ (o termo anterior) com aₙ − 1 (o termo menos um).

## Passar de uma para outra
Do 1º ao nº termo são **n − 1** passos. Com passo r:

aₙ = a₁ + (n − 1) · r

::: a₁ = 5, r = 3
? 5 + 3(n − 1) = 5 + 3n − 3
= 3n + 2. O 200º termo: 602
:::

Usar n passos em vez de n − 1 é o erro mais comum. Entre 4 postes há 3 vãos.

## Quando multiplica
a₁ = 3; aₙ = 2 · aₙ₋₁: 3, 6, 12, 24. Não recursiva: aₙ = 3 · 2ⁿ⁻¹. Cresce muito depressa: o 11º já é 3.072.

## Recursivas sem fórmula simples
**Fibonacci**: 1, 1, 2, 3, 5, 8, 13. Precisa de **dois** termos iniciais. Existe uma fórmula direta, mas com √5!

Outra: «se for par, divida por 2; se for ímpar, multiplique por 3 e some 1». Começando em 6: 6, 3, 10, 5, 16, 8, 4, 2, 1. Parece que sempre termina em 1. Ninguém conseguiu provar.

## Algoritmo
1. Guarde 5 na memória e escreva-o.
2. Some 3 ao que está na memória e escreva.
3. Já escreveu dez termos? Se não, volte ao passo 2.
4. Se sim, pare.

Esse laço é a lei recursiva em ação: a máquina só precisa lembrar **um** número.

## Sequências em figuras
Quadrados de palitos em fila: 4, 7, 10, 13. Recursiva: cada quadrado novo traz 3 palitos. Direta: 3n + 1, porque há 1 palito inicial e 3 por quadrado.

Com 100 palitos, 3n + 1 = 100, n = 33 quadrados, exatos.

## Dívida como sequência
Devo 1.200 e pago 150 por mês: dₙ = dₙ₋₁ − 150. Com juros de 5% ao mês: dₙ = 1,05 · dₙ₋₁ − 150. A planilha calcula a segunda com facilidade, enquanto a fórmula direta é complicada. É por isso que bancos usam recursão.

## Laboratório de planilha
Coloquem 1.200 em A1 e, em A2, «=1,05*A1-150». Arrastem. Em que linha a dívida acaba? Mudem o pagamento para 60: o que acontece, e por quê? Encontrem o pagamento em que a dívida fica parada. Expliquem esse valor sem a planilha.
