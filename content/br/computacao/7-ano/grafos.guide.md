## Dá para passear por todas as pontes?

No século XVIII, os moradores de uma cidade cortada por um rio tinham uma mania: tentar atravessar as sete pontes, cada uma **uma vez só**. Ninguém conseguia. O matemático Leonhard Euler trocou as terras por pontos e as pontes por linhas. Com isso provou que era impossível. Tinha nascido o estudo dos grafos.

!net N=150,20 I=110,80 L=260,80 S=150,140 N-I S-I N-L S-L I-L 330x160 | Desenho simplificado: na cidade havia duas pontes em N–I e duas em S–I.

## O truque dos graus ímpares

Quando você passa por um ponto, gasta duas linhas: uma para entrar, outra para sair. Então todo ponto do meio do passeio precisa de **grau par**. Só o começo e o fim podem ser ímpares.

- nenhum vértice ímpar: dá, e termina onde começou;
- dois vértices ímpares: dá, começando em um e terminando no outro;
- mais de dois: não dá.

Na cidade das pontes os quatro eram ímpares. Isso vale quando o grafo é todo ligado.

## Guardar um grafo no computador

A figura é para os olhos. Para o programa, basta uma lista de **vizinhos**.

```py
g = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B", "D"], "D": ["C"]}
for v in g:
    print(v, len(g[v]))
soma = sum(len(g[v]) for v in g)
print("arestas:", soma // 2)
---
A 2
B 2
C 3
D 1
arestas: 4
```

Por que dividir por 2? A aresta A–B foi contada na lista do A **e** na do B.

## Ondas na água

Como achar o caminho com menos arestas? Jogue uma pedra no ponto de partida. Primeiro a onda alcança os vizinhos; depois os vizinhos dos vizinhos. É a **busca em largura**.

!net Casa=40,75 P=130,30 Q=130,120 R=220,75 Escola=310,75 Casa-P Casa-Q P-R Q-R R-Escola P-Q 350x150 | Onda 1: P e Q. Onda 2: R. Onda 3: Escola.

::: Menor número de trechos
? Da Casa à Escola, quantas arestas no mínimo?
A Escola é tocada na onda 3.
Antes disso ninguém chega lá.
= 3 arestas
:::

Marque quem já foi visitado! Sem marcas, o programa volta à Casa e fica rodando.

## Menos trechos não é menos tempo

Um voo com uma escala pode demorar mais que uma viagem com duas. Se cada aresta tem um **peso** (minutos, quilômetros, reais), somamos os pesos. Contar arestas só basta quando todas valem o mesmo.

## Pergunta que confunde

«Quantos vértices tem o caminho Casa–P–R–Escola?» Quatro. «Qual o comprimento?» Três. Conta-se a corda, não os nós.

## Desenhe sem tirar o lápis

Procure figuras para desenhar sem levantar o lápis nem repetir linha: um envelope aberto, um envelope fechado, uma estrela de cinco pontas. Antes de tentar, conte os graus e faça a previsão. Depois crie uma figura **impossível** e desafie alguém. Quanto tempo a pessoa insiste antes de desconfiar?
