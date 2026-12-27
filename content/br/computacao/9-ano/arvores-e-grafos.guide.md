## De cabeça para baixo

Na computação, a árvore cresce para baixo. A **raiz** está em cima, as **folhas** embaixo. Quem está logo acima é o pai; logo abaixo, os filhos. Cada nó tem **um** pai só, menos a raiz, que não tem nenhum.

!tree Livro(Parte_1(cap_1,cap_2),Parte_2(cap_3)) | Raiz: Livro. Folhas: os três capítulos.

## Árvore ou grafo?

Toda árvore é um grafo, mas nem todo grafo é árvore. Teste em dois passos:

1. Dá para ir de qualquer ponto a qualquer outro?
2. O número de arestas é o de vértices **menos um**?

Se as duas respostas forem sim, é árvore. Uma aresta a mais cria um ciclo. Uma a menos parte tudo em dois pedaços. Por isso a árvore é a rede mais econômica possível, e também a mais frágil: qualquer corte isola alguém.

## Uma árvore que se arruma sozinha

Na **árvore binária de busca**, cada nó é uma placa: menores à esquerda, maiores à direita. Insira 50, 30, 70, 20, 40, 60.

!tree 50(30(20,40),70(60)) | O 60 é o único filho do 70 e fica à esquerda dele.

Procurar o 40: menor que 50, esquerda; maior que 30, direita. Achou com três olhadas.

::: Onde entra o 65?
? Siga as placas a partir da raiz.
65 > 50: direita.
65 < 70: esquerda.
65 > 60: direita.
= à direita do 60
:::

## A ordem de chegada pesa

Insira 10, 20, 30, 40 nessa ordem. Cada um é maior que o anterior: tudo pende para a direita. A árvore virou uma **lista** torta, e a vantagem sumiu. Os mesmos números em outra ordem, 20, 10, 30, 40, dão uma árvore baixinha. Bancos de dados usam árvores que se reequilibram.

## O percurso que ordena

```py
arv = (50, (30, (20, None, None), (40, None, None)), (70, (60, None, None), None))

def em_ordem(no):
    if no is None:
        return []
    valor, esq, dir = no
    return em_ordem(esq) + [valor] + em_ordem(dir)

print(em_ordem(arv))
---
[20, 30, 40, 50, 60, 70]
```

Esquerda, eu, direita. A recursão do 8º ano voltou, porque cada filho é uma árvore menor.

## Largura ou profundidade?

Diante de um labirinto, há dois temperamentos. O cauteloso explora **por camadas**: tudo a um passo, tudo a dois passos. É a busca em largura, com uma **fila**. O teimoso vai até o fim de um corredor e só volta quando bate na parede. É a busca em profundidade, com uma **pilha**. O primeiro acha o caminho mais curto. O segundo gasta menos memória em muitos casos.

## Árvore de decisão dos bichos

Escolha oito animais brasileiros. Construa uma árvore em que cada nó é uma pergunta de sim ou não e cada folha é um animal. Tente chegar a qualquer um com **três** perguntas. Que perguntas dividem o grupo ao meio? Depois acrescente um nono animal: onde ele se encaixa sem desmontar tudo?
