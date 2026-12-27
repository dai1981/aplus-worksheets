## O pedido da cantina

A cantina da escola quer um sistema. Alunos fazem fila, produtos têm preço, a cozinheira às vezes erra um pedido e quer desfazer, e as mesas formam uma malha. Quatro necessidades, quatro estruturas. Quem escolhe bem escreve metade do código.

## Reconheça pela palavra do cliente

| Ele diz… | Você pensa em… |
| «quem chegou primeiro» | fila |
| «desfazer», «voltar» | pilha |
| «procurar pelo nome» | dicionário |
| «linha tal, coluna tal» | matriz |

## Fila de verdade

!pic fila_pilha_br | A pilha usa uma ponta; a fila usa as duas.

```py
fila = []
fila.append("Noé")
fila.append("Rita")
fila.append("Gil")
print(fila.pop(0))
print(fila)
---
Noé
['Rita', 'Gil']
```

O pop(0) tira do começo. O pop() sem número tira do **fim**, e aí a sua fila virou pilha sem aviso.

## Dicionário: a chave abre direto

```py
preco = {"suco": 4, "tapioca": 7}
preco["bolo"] = 5
print(preco["tapioca"])
print(preco.get("pastel", 0))
---
7
0
```

Pedir preco["pastel"] daria erro: a chave não existe. O get devolve um valor combinado. Duas chaves iguais não convivem: a segunda apaga a primeira.

## Matriz: linha primeiro

!cells livre ana livre / bia livre leo noidx | mesas[1][2] é «leo»: linha 1, coluna 2, contando do zero.

Trocar a ordem, mesas[2][1], pede uma terceira linha que não existe.

::: Combine estruturas
? Cada aluno pode ter vários pedidos. Como guardar para achar rápido pelos nomes?
Achar pelo nome: dicionário.
Vários pedidos por nome: cada valor é uma lista.
= um dicionário de listas
:::

## O projeto em ciclo

!cycle entender ; escolher ; prototipar ; testar_com_gente | Depois do teste, volta-se a entender melhor.

**Protótipo** não é o produto feio. É uma pergunta em forma de objeto. Papel e lápis já servem: desenhe as telas, peça a alguém que «toque» e observe onde o dedo hesita. Não explique nada! A explicação não irá junto com o aplicativo.

## Critérios antes, não depois

Combinem o que significa dar certo: «um aluno novo faz o pedido em menos de um minuto, sem ajuda». Com um critério assim, a equipe para de discutir gosto e passa a medir.

## Consultoria

Procure uma pessoa com um problema de organização: a biblioteca, uma costureira, o time do bairro. Faça cinco perguntas e anote as **palavras** que ela usa. Escolha as estruturas, justifique e mostre um protótipo em papel. Que palavra dela fez você mudar de ideia?
