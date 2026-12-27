## Errar é o normal

Ninguém escreve um programa grande que funciona de primeira. A diferença entre quem começou ontem e quem programa há anos não é errar menos: é **achar mais depressa**. Achar erro tem método.

## Primeiro, que tipo de erro é?

| Quando aparece | Tipo | Pista |
| antes de rodar | sintaxe | a linha vem apontada |
| no meio do caminho | execução | o programa para |
| nunca avisa | lógica | o resultado é estranho |

O terceiro é o mais traiçoeiro, porque a tela parece tranquila.

## Ler a mensagem até o fim

```py norun
notas = [7, 9]
print(notas[2])
```

O Python responde algo como *IndexError: list index out of range*. Traduzindo: índice fora do alcance da lista. A **última** linha da mensagem diz o quê; as de cima dizem onde. Muita gente fecha a janela sem ler e perde a melhor pista.

Aliás: no erro de sintaxe, a linha apontada às vezes está certa. O parêntese que falta pode ser da linha **anterior**.

## O teste de mesa

Faça-se de computador. Uma coluna por variável, uma linha por passo.

```py
s = 0
for i in range(1, 4):
    s = s + i * 2
print(s)
---
12
```

| i | s |
| — | 0 |
| 1 | 2 |
| 2 | 6 |
| 3 | 12 |

Escreva o que o programa **faz**, não o que você queria que fizesse. É aí que o bug aparece.

## O print espião

Quando o programa é longo, coloque prints temporários.

```py
def media(lista):
    soma = 0
    for x in lista:
        soma = x
        print("espião:", soma)
    return soma / len(lista)

print(media([6, 8, 10]))
---
espião: 6
espião: 8
espião: 10
3.3333333333333335
```

A soma deveria crescer: 6, 14, 24. Ela só troca de valor. Descobrimos: falta «soma +» antes do x.

## Cortar pela metade

::: Onde procurar primeiro?
? Um programa de 40 linhas dá resultado errado. A variável está certa na linha 20. E agora?
A primeira metade está inocente.
O erro está entre 21 e 40.
Olhe na linha 30 e corte de novo.
= a cada olhada, metade das linhas sai da lista
:::

## Escolher bons testes

Teste um caso comum, um de **fronteira** e um esquisito. Para «maior de 18 entra»: 25, 18 e 0. Anote o resultado esperado **antes** de rodar. Se anotar depois, você vai achar que está certo.

## Consertar sem criar outro

Mude **uma** coisa por vez e rode de novo. Se mudar três e funcionar, você não saberá qual era o problema. E repita os testes antigos: um remendo pode furar outro lugar.

## Troca de bugs

Escreva um programa de dez linhas que funcione. Esconda nele um erro de cada tipo. Troque com um colega e marquem o tempo. Qual demorou mais para ser achado? Conte ao outro **como** achou: a estratégia vale mais do que o acerto.
