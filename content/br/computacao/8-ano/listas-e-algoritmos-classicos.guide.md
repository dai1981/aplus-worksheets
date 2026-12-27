## O jogo do «maior ou menor»

Pense em um número de 1 a 100. Seu amigo chuta 50. «Maior.» Chuta 75. «Menor.» Em sete palpites ele acerta, **sempre**. Sem saber, vocês jogaram busca binária.

## Quanto vale estar arrumado

Procurar uma palavra em um livro bagunçado: página por página. No dicionário: abre no meio, descarta metade.

| Tamanho da lista | Sequencial, no pior caso | Binária, no pior caso |
| 7 | 7 | 3 |
| 1.000 | 1.000 | 10 |
| 1.000.000 | 1.000.000 | 20 |

De mil para um milhão, a sequencial ficou mil vezes mais trabalhosa. A binária precisou de **dez** comparações a mais.

## Binária sem tropeços

```py
def busca(t, x):
    ini, fim = 0, len(t) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if t[meio] == x:
            return meio
        if t[meio] < x:
            ini = meio + 1
        else:
            fim = meio - 1
    return -1

print(busca([4, 8, 15, 16, 23, 42], 23))
print(busca([4, 8, 15, 16, 23, 42], 20))
---
4
-1
```

Três detalhes derrubam muita gente: o **<=** no while, o **+ 1** e o **− 1**. Sem eles, o programa perde o último elemento ou nunca para.

## Três maneiras de arrumar cartas

**Inserção.** Como quem recebe cartas de baralho: pega a próxima e encaixa entre as que já estão na mão.

!cells Mão: 3* 7* 9* 5! / Depois: 3* 5! 7* 9* noidx | A carta 5 passa pela 9 e pela 7 e para depois da 3.

**Seleção.** Olha tudo, acha a menor, põe na frente. Repete com o resto.

**Bolha.** Compara vizinhas e troca se estiverem invertidas. A maior «sobe» até o fim, como bolha na água.

::: Uma passada da bolha
? [6, 2, 5, 1]. Como fica depois de uma passada?
6 e 2: troca → [2, 6, 5, 1].
6 e 5: troca → [2, 5, 6, 1].
6 e 1: troca → [2, 5, 1, 6].
= [2, 5, 1, 6]
:::

Só o 6 está garantido no lugar. Dizer que a lista ficou ordenada é o erro clássico.

## Qual é a melhor?

Depende! Se a lista já está quase em ordem, a inserção faz pouquíssimo trabalho. A seleção compara tudo do mesmo jeito, mas troca pouco. Para listas enormes, nenhuma das três é boa: existem métodos mais rápidos, que você verá no ensino médio.

## Ordenar compensa?

Vai procurar **uma** vez? Procure na bagunça mesmo. Vai procurar mil vezes? Ordene antes. O custo de arrumar se paga com o uso, como em uma cozinha.

## Dança dos algoritmos

Oito pessoas seguram números e formam uma linha. Um grupo as ordena por bolha; outro, por inserção. Um juiz conta comparações e trocas. Repitam começando com a fila quase ordenada e com a fila ao contrário. Montem a tabela. Que algoritmo mudou mais de um caso para o outro?
