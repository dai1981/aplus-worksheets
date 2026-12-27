## A fila que tem número

Na lista de chamada, o Artur é o 1, a Bruna é a 2, o Caio é o 3. Uma **lista** guarda itens em ordem, e cada um tem a sua **posição**.

!cells uva caju pera noidx | Três itens. O tamanho da lista é 3.

## Três operações

**Acrescentar** no fim é fácil: ninguém se mexe.

**Inserir** no meio empurra quem está atrás. **Remover** puxa todo mundo para a frente.

!cells Antes: uva caju pera / Depois: uva kiwi* caju pera noidx | Inserir kiwi na posição 2: caju e pera andaram uma casa.

É aqui que se erra. Depois de uma mudança, as posições de antes **não valem mais**.

::: Siga as ordens
? [arroz, feijão, café]. Remova o primeiro. Acrescente «sal». Insira «ovo» na posição 1. Como fica?
Sem arroz: [feijão, café].
Com sal: [feijão, café, sal].
Ovo na frente: [ovo, feijão, café, sal].
= [ovo, feijão, café, sal]
:::

Escreva a lista **de novo** a cada ordem. Tentar fazer tudo de cabeça é o caminho do erro.

## Repetir pode?

Em uma lista, pode: [2, 5, 2] tem três itens, mesmo que o 2 apareça duas vezes. A ordem também conta: [a, b] não é igual a [b, a].

## Procurando alguém

Se a lista não está arrumada, só há um jeito: olhar um por um, do começo. Com sorte, é o primeiro. Com azar, o último. Se a lista está em ordem alfabética, você pode abrir no meio, como em um dicionário.

## A lista do computador começa em zero

Aqui contamos a partir de 1. Em muitas linguagens de programação, o primeiro item é o de número **0**. Guarde essa curiosidade: ela vai aparecer no 7º ano.

## Lista ou não?

| Situação | Serve lista? |
| os passos de uma receita | sim: a ordem importa |
| a ficha de um aluno | não: melhor um registro |
| os resultados do campeonato | sim |

## Fila do cinema

Junte seis papéis com nomes e ponha-os em fila. Um colega lê comandos: «remova o 3», «insira Lia na 2», «troque o 1 com o último». Você mexe nos papéis. Troquem depois de cinco comandos. Qual foi o comando que mais mudou a fila? E qual não mexeu em ninguém?
