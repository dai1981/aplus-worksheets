## Tiro na água!

Na batalha naval ninguém diz «atire ali do lado». Diz «C4». Duas informações, uma casa só. Uma tabela em que cada casa tem um endereço de **coluna** e **linha** é uma **matriz**.

!cells A1 B1 C1 D1 / A2 B2 C2* D2 / A3 B3 C3 D3 noidx | A casa marcada é a C2.

## Primeiro a letra, depois o número

O dedo de uma mão desce pela coluna C. O da outra anda pela linha 2. Onde os dois se encontram está a C2.

Trocar a ordem leva a outro lugar. Em um mapa de assentos numerado só com números, a casa (2, 3) não é a (3, 2)! Por isso é preciso saber a regra: quem vem primeiro?

## De cima ou de baixo?

Aqui mora uma armadilha.

| Onde | A linha 1 fica… |
| planilha | em cima |
| tabuleiro de xadrez | embaixo, para quem joga de brancas |
| malha das atividades do robô | embaixo, se o texto avisar |

Antes de responder, procure o número 1.

## Quantas casas há?

::: A caixa de ovos
? A caixa tem 5 linhas e 6 colunas. Quantos ovos cabem?
Cada linha tem 6.
5 × 6 = 30.
= 30 ovos
:::

## Vizinhos

A casa B2 tem vizinhas em cima, embaixo, à esquerda e à direita: B1, B3, A2 e C2. Repare: ao andar de lado, muda a **letra**. Ao subir ou descer, muda o **número**. Só um dos dois muda por vez.

Quem está no canto tem só duas vizinhas. É por isso que os programas de jogo precisam testar as bordas.

## Onde há matrizes

O calendário é uma: semanas nas linhas, dias nas colunas. O bordado em ponto-cruz também. A tela do celular é uma matriz enorme de pontinhos coloridos.

## Horário da turma

Desenhe uma matriz com os dias da semana nas colunas e as aulas nas linhas. Preencha com as matérias. Agora faça perguntas a um colega: «o que há na quarta, terceira aula?». Depois ao contrário: «em que casas está Matemática?». Qual das duas perguntas é mais rápida de responder? Por quê?
