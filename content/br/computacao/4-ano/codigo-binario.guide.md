## Uma cidade com dois sinais

O computador é feito de milhões de chavinhas. Cada uma só sabe duas coisas: ligada ou desligada. Escrevemos **1** e **0**. Um 0 ou 1 é um **bit**.

Como contar até trinta e um só com isso? Com cartões!

## Os cartões que dobram

!cells 16 8 4 2 1 noidx | Cada cartão tem o dobro de pontos do que está à direita.

Para formar o 13, vire cartões até somar 13:

| Cartão | 8 | 4 | 2 | 1 |
| virado? | 1 | 1 | 0 | 1 |

8 + 4 + 1 = 13. Escrevemos **1101**.

## Sempre comece pelo grande

::: Monte o 22
? Que cartões somam 22?
Cabe o 16? Sim. Faltam 6.
Cabe o 8? Não: 0.
Cabe o 4? Sim. Faltam 2.
Cabe o 2? Sim. Faltam 0. O 1 fica escondido.
= 10110
:::

Não existe outra combinação. Cada número tem um jeito só. Teste!

## Lendo ao contrário

Recebeu **01001**? Some só onde há 1: 8 + 1 = 9. O zero não quer dizer «zero ponto no total». Quer dizer «este cartão está escondido».

Atenção ao lado: o cartão maior fica à **esquerda**, como a centena no número 325.

## Segredos do último cartão

O cartão de 1 ponto é o único ímpar. Se ele está virado, o número é ímpar. Então basta olhar o último bit para saber se um número é par. Rápido, não?

## E as letras?

Combinamos um número para cada letra e depois escrevemos o número em bits. Se A = 1, B = 2, C = 3, a palavra «CABE» vira 3, 1, 2, 5:

!cells C A B E / 00011 00001 00010 00101 noidx | Cinco bits por letra bastam para o alfabeto.

Cores, sons e vídeos seguem o mesmo caminho: viram números, e os números viram bits.

## Colar binário

Escolha a primeira letra do seu nome. Ache o número dela e escreva em cinco bits. Passe contas em um barbante: cor escura para 1, cor clara para 0. Marque o começo com um nó maior. Por que o nó é importante? Vire o colar e leia do outro lado para descobrir.
