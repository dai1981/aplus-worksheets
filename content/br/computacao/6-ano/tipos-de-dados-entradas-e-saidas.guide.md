## Por que 2 + 2 às vezes dá 22?

Digite isto em Python e observe:

```py
print(2 + 2)
print("2" + "2")
---
4
22
```

A máquina não errou. Na segunda linha há **aspas**, e o que está entre aspas é texto. Somar textos é colar um no outro. O sinal é o mesmo; o **tipo** do dado mudou o que ele faz.

## Quatro caixas, quatro usos

| Tipo | Em Python | Bom para |
| inteiro | int | contar pessoas, gols, andares |
| real | float | medir peso, preço, temperatura |
| texto | str | nomes, CEP, telefone |
| lógico | bool | respostas de sim ou não |

Contar dá inteiro: ninguém tem 2,5 irmãos. Medir costuma dar real: 1,62 m de altura. Essa pergunta — *conto ou meço?* — resolve metade das dúvidas.

## Vírgula ou ponto?

No caderno escrevemos 3,5. Em Python, o decimal usa **ponto**: 3.5. Com vírgula, a linguagem entende dois valores separados.

## O CEP que perdeu o zero

Um programa guardou o CEP 01310 como número. Na hora de imprimir a carta, saiu 1310. Número não guarda zero à esquerda! Além disso, ninguém soma dois CEPs. Regra prática: **se não faz sentido calcular, guarde como texto**.

## Entra, processa, sai

!flow comprimento_e_largura ; multiplicar ; área_do_terreno | Entradas, processamento, saída.

Para achar as entradas, pergunte: «o que o programa não tem como adivinhar?». Para achar a saída: «o que a pessoa quer saber no fim?».

::: O troco da cantina
? Um programa calcula o troco. O que entra, o que sai e de que tipo?
Ele não adivinha o preço nem o dinheiro entregue.
A pessoa quer saber quanto volta.
Valores em reais podem ter centavos.
= entram preço e pagamento (reais); sai o troco (real)
:::

## O input entrega sempre texto

Esta é a armadilha número um de quem começa.

```py
# input: 12
idade = input()
print(idade * 2)
print(int(idade) * 2)
---
1212
24
```

Na primeira conta, o texto «12» foi repetido. Só depois do **int** ele virou número.

## Laboratório de tipos

Pegue uma conta de luz ou uma embalagem com um adulto. Liste dez informações escritas nela. Diga o tipo de cada uma e justifique em uma palavra: *conto*, *meço*, *leio* ou *sim/não*. Encontrou algum número que deveria ser texto? O código de barras é um bom candidato.
