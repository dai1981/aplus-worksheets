## O programa que funcionava na sala de aula

> Com os 40 alunos da turma, instantâneo. /
> Com os 1.200 da escola, alguns segundos. /
> Com os 300 mil da rede estadual… a equipe foi almoçar, voltou, e ele não tinha terminado.

O código era o mesmo. O que cresceu foi a entrada, e o tempo cresceu **muito mais** que ela. Eficiência é a arte de prever isso antes do almoço.

## Conte passos, não segundos

Segundos dependem da máquina. Passos, não. Dado n, quantas vezes a linha mais interna é executada?

```py
def pares(n):
    c = 0
    for i in range(n):
        for j in range(n):
            c = c + 1
    return c

print(pares(10), pares(20), pares(40))
---
100 400 1600
```

Dobrou a entrada, **quadruplicou** o trabalho. É a assinatura de O(n²).

## Teste do dobro

| Ordem | Se n dobra, o tempo… |
| O(1) | não muda |
| O(log n) | soma um passo |
| O(n) | dobra |
| O(n log n) | dobra e um pouquinho |
| O(n²) | quadruplica |

Meça dois tamanhos, divida os tempos e você saberá com que ordem está lidando.

## O que se joga fora

Se o total é 3n² + 50n + 200, dizemos O(n²). Parece desleixo? Com n = 1.000, os três termos valem 3.000.000, 50.000 e 200. O primeiro manda sozinho. Constantes também somem, porque dependem da máquina.

Isso tem um preço: um O(n) com constante enorme pode perder para um O(n²) quando n é **pequeno**. A notação fala do futuro, não do presente.

## Melhor caso, pior caso

Procurar em lista: pode ser o primeiro. Mas quem promete prazo pensa no **pior caso**. O melhor caso costuma ser propaganda.

## Trocar memória por tempo

::: Há repetidos?
? Uma lista tem 50.000 CPFs. Comparar todos com todos ou anotar os já vistos?
Todos com todos: cerca de 50.000 × 50.000 ÷ 2 = 1.250.000.000 comparações.
Com um conjunto dos já vistos: 50.000 consultas.
= anotar os vistos: usa mais memória e é milhares de vezes mais rápido
:::

```py
def tem_repetido(lista):
    vistos = set()
    for x in lista:
        if x in vistos:
            return True
        vistos.add(x)
    return False

print(tem_repetido([4, 9, 2, 9, 7]))
---
True
```

## Dividir para ordenar

O *merge sort* corta a lista ao meio até sobrar um item e depois intercala as metades já ordenadas. Para 1.024 elementos são 10 níveis de cortes; em cada nível, no máximo 1.024 comparações: por volta de 10 mil. A bolha faria mais de 500 mil.

## A conta de luz também conta

Um algoritmo ruim em um servidor que roda dia e noite consome energia. No celular, consome bateria. Melhorar o algoritmo é, às vezes, a medida ambiental mais barata que existe.

## Laboratório: descubra a ordem

Usando *time.perf_counter()*, meça três funções suas com n, 2n e 4n. Monte a tabela, aplique o teste do dobro e dê o veredito. Repita cada medição cinco vezes e use a mediana: o computador faz outras coisas enquanto você mede. Alguma função contrariou a previsão? Investigue o motivo.
