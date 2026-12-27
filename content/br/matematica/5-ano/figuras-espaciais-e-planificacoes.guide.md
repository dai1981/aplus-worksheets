## Uma fábrica de embalagens
Você trabalha em uma fábrica que faz caixas em forma de prisma e de pirâmide. O cliente informa só a **base**. Dá para saber todo o resto?

!pic br_prisma | Base triangular: 2 bases e 3 faces laterais.

## Do número de lados a tudo
Se a base tem **n** lados:

| | Prisma | Pirâmide |
| faces | n + 2 | n + 1 |
| vértices | 2 × n | n + 1 |
| arestas | 3 × n | 2 × n |

Por que 3 × n no prisma? São n arestas embaixo, n em cima e n em pé.

::: Prisma de base hexagonal
? n = 6
Faces: 6 + 2 = 8
Vértices: 2 × 6 = 12
Arestas: 3 × 6 = 18
= 8 faces, 12 vértices, 18 arestas
:::

## Uma relação surpreendente
Some faces e vértices e tire as arestas: 8 + 12 − 18 = 2. Faça com a pirâmide de base quadrada: 5 + 5 − 8 = 2. Com o cubo: 6 + 8 − 12 = 2. É a **relação de Euler**, e funciona para todos os prismas e pirâmides. Serve para conferir contagens.

## Planificar
A planificação é a figura aberta. Regras para saber se ela fecha:

1. As peças são as certas? Prisma: 2 bases iguais e n retângulos. Pirâmide: 1 base e n triângulos.
2. Os lados que vão se colar têm o **mesmo comprimento**?
3. Nenhuma face vai cair em cima de outra?

!draw 320 170 ; - 40,60 240,60 240,110 40,110 40,60 B 3 ; - 90,60 90,110 B 2 ; - 140,60 140,110 B 2 ; - 190,60 190,110 B 2 ; - 90,60 90,10 140,10 140,60 O 3 ; - 90,110 90,160 140,160 140,110 O 3 | Uma planificação do cubo: uma faixa de quatro e uma tampa de cada lado.

Existem 11 planificações diferentes do cubo. Se as duas tampas ficarem do **mesmo** lado da faixa, elas se sobrepõem e a caixa fica aberta.

## Faces opostas
Na faixa de quatro quadrados, o 1º fica oposto ao 3º, e o 2º ao 4º. Nos dados comuns, faces opostas somam 7. Escreva os números na planificação antes de dobrar!

## Corpos redondos
O cilindro abre em 2 círculos e 1 retângulo. O cone, em 1 círculo e um setor, como uma fatia de pizza. A esfera não pode ser planificada sem rasgar ou esticar. Por isso todo mapa do mundo tem alguma deformação.

## Desafio de projeto
Projetem uma embalagem para 6 brigadeiros. Decidam a forma da base, desenhem a planificação com medidas e abas, recortem e montem. Avaliem: ela fecha bem? Quanto papel sobrou como retalho? Mudem o desenho para desperdiçar menos.
