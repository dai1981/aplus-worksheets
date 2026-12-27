## O armário e a ficha

Pense em um corredor de armários iguais, numerados. Você não diz «o armário da toalha»; diz «o armário 4». É assim um **vetor**: valores do mesmo tipo de coisa, encontrados pelo **número**.

Pense agora em uma ficha de sócio do clube: nome, idade, modalidade. Você não diz «o segundo dado»; diz «a idade». É assim um **registro**: dados diferentes de uma mesma coisa, encontrados pelo **nome**.

## Por que o primeiro é zero?

O índice não conta elementos. Ele mede **quantos passos** você dá a partir do começo. Para o primeiro, nenhum passo: índice 0.

!cells 12 7 30 5 18 | Cinco elementos, índices de 0 a 4.

O último índice é sempre o tamanho menos um. Pedir o índice 5 aqui dá erro: não há sexto armário.

```py
gols = [12, 7, 30, 5, 18]
print(len(gols), gols[0], gols[4], gols[-1])
---
5 12 18 18
```

## Percorrer: valor ou índice?

```py
gols = [12, 7, 30]
for g in gols:
    print("fez", g)
for i in range(len(gols)):
    print(i, gols[i])
---
fez 12
fez 7
fez 30
0 12
1 7
2 30
```

Use a primeira forma quando só o valor interessa. Use a segunda quando precisa saber **onde** ele está ou mudar o que está guardado.

::: O maior da lista
? Como achar o maior sem usar função pronta?
Finja que o primeiro é o maior: 12.
Compare com cada um: 7 não ganha, 30 ganha.
Guarde o 30 e siga até o fim.
= 30
:::

Começar com «maior = 0» parece certo, mas falha com temperaturas abaixo de zero.

## O registro em Python

```py
atleta = {"nome": "Iracema", "idade": 13, "prova": "salto"}
atleta["idade"] = 14
print(atleta["nome"], atleta["idade"])
---
Iracema 14
```

As aspas no nome do campo são obrigatórias. Sem elas, o Python procura uma variável.

## A dupla mais útil: vetor de registros

```py
turma = [{"nome": "Ana", "nota": 8}, {"nome": "Rui", "nota": 5}, {"nome": "Bia", "nota": 9}]
for a in turma:
    if a["nota"] >= 7:
        print(a["nome"])
---
Ana
Bia
```

Leia turma[1]["nota"] da esquerda para a direita: a turma, o segundo aluno, a nota dele. Dá 5.

## O erro das listas paralelas

Há quem guarde nomes em uma lista e notas em outra. Funciona até alguém ordenar **só uma** delas. Aí a nota do Rui vai parar na Bia. O registro mantém junto o que pertence à mesma pessoa.

## Projeto: figurinhas

Crie um vetor de registros com seis figurinhas: número, jogador e repetida (sim ou não). Escreva três perguntas que o seu programa deve responder, por exemplo «quais posso trocar?». Programe uma delas. Que campo você percebeu que faltava?
