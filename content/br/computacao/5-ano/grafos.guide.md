## Quem conhece quem?

A Ana conhece o Beto. O Beto conhece a Cida e o Davi. A Cida conhece o Davi. Escrito assim, confunde. Desenhado, fica claro:

!net Ana=50,40 Beto=160,40 Cida=110,120 Davi=230,120 Ana-Beto Beto-Cida Beto-Davi Cida-Davi 300x150 | Pessoas são pontos, amizades são linhas.

Este desenho é um **grafo**. Os pontos são **vértices** e as linhas são **arestas**.

## Contando ligações

O **grau** de um vértice é o número de arestas que tocam nele.

| Pessoa | Grau |
| Ana | 1 |
| Beto | 3 |
| Cida | 2 |
| Davi | 2 |

Some os graus: 1 + 3 + 2 + 2 = 8. E as arestas são 4. O dobro! Sempre é assim, porque cada linha tem **duas** pontas. Use isso para conferir as suas contas.

## O desenho pode mudar

Arraste a Ana para o outro lado do papel. Mudou alguma coisa? Não. Quem conhecia continua conhecendo. O grafo não liga para distância nem para linha torta. Liga só para **quem está ligado a quem**.

Cruzamento de linhas também não é vértice! Se não há bolinha, as linhas só passam uma por cima da outra.

::: Caminhos
? Como um recado vai da Ana ao Davi, passando de amigo em amigo?
Ana → Beto → Davi: duas arestas.
Ana → Beto → Cida → Davi: três arestas.
= o mais curto passa só pelo Beto
:::

## O ônibus da cidade

!pic onibus_br gr,is | O terminal tem grau 4. O sítio está isolado.

A prefeitura olha um grafo destes e percebe: se o terminal fechar, quase ninguém chega a lugar nenhum. E falta uma linha para o sítio.

## Modelo de muita coisa

Cidades e estradas, computadores e cabos, páginas da internet e links, animais e «quem come quem». Quando a pergunta tem a palavra **ligação**, pense em grafo.

## Mapa do recreio

Escolha seis lugares da escola: portão, quadra, cantina, biblioteca, banheiro e sua sala. Ligue dois lugares só se der para ir de um ao outro **sem passar** por um terceiro. Ache o de maior grau. É ali que vale a pena pôr um cartaz? Discuta com a turma.
