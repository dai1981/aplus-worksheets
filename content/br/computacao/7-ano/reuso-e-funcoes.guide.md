## A receita do vizinho

Quando a vizinha pede um bolo, você não explica cada passo: diz «faz o bolo de fubá da vó». Um **nome** carrega a receita toda. Programar com funções é isso: dar nome a um grupo de passos e chamá-lo quando precisar.

## Definir não é executar

```py
def saudar(nome):
    print("Bom dia,", nome)

print("começou")
saudar("Zeca")
saudar("Marli")
---
começou
Bom dia, Zeca
Bom dia, Marli
```

O **def** só ensina a receita. Nada acontece até alguém **chamar**. Por isso «começou» aparece antes.

## Mostrar ou devolver?

Eis a confusão mais comum do 7º ano.

```py
def mostra(x):
    print(x * 2)

def devolve(x):
    return x * 2

a = mostra(5)
b = devolve(5)
print(a, b)
---
10
None 10
```

O print escreve na tela para **gente** ler. O return entrega o valor para o **programa** usar. A função que só mostra devolve *None*, que quer dizer «nada».

Pense na cozinha: print é mostrar o prato pela janela; return é pôr o prato na sua mão.

## Depois do return, silêncio

Quando o return é executado, a função acaba. O que estiver embaixo dele não roda.

```py
def teste(n):
    if n < 0:
        return "negativo"
    return "zero ou positivo"

print(teste(-3), teste(8))
---
negativo zero ou positivo
```

Não foi preciso escrever else: se era negativo, já saímos.

## O que acontece na função fica na função

Uma variável criada dentro é **local**: nasce quando a função começa e some quando termina. Parece ruim, mas é um alívio. Dois colegas podem usar o nome «total» em funções diferentes sem que uma estrague a outra.

## Caixa de ferramentas pronta

```py
import math
print(math.sqrt(81), math.floor(7.9))
---
9.0 7
```

Uma **biblioteca** é um conjunto de funções que alguém já escreveu e testou. Antes de inventar, procure. Mas leia a documentação: o que entra, o que sai?

::: Cortar repetição
? Um programa calcula 10% de desconto em seis lugares. A loja muda para 15%. Quantas linhas mudar?
Sem função: seis, e é fácil esquecer uma.
Com função desconto(preco): uma.
= uma linha só
:::

## Função boa cabe em uma frase

Se para explicar o que ela faz você precisa dizer «e também…», provavelmente são duas funções. O nome ajuda: *calcula_media* é claro; *faz_coisas* não.

## Biblioteca da turma

Cada dupla escreve uma função útil: converter reais em centavos, dizer se um ano é bissexto, contar vogais. Regras: nome claro, um comentário com um exemplo, sem print dentro. Juntem todas em um arquivo. Depois usem **só** as funções dos outros para fazer um programa novo. Alguma documentação deixou dúvidas?
