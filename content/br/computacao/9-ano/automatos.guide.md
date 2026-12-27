## A catraca que não pensa

Ela não sabe quem você é, quantos já passaram nem que dia é hoje. Sabe uma coisa só: estou **travada** ou estou **destravada**. E isso basta. Um autômato é uma máquina com memória mínima: o seu **estado** é tudo o que ela lembra.

!draw 320 130 ; e 80 65 50 26 none ; e 240 65 56 26 none ; t 80 70 "travada" 14 K ; t 240 70 "destravada" 14 K ; > 112,42 200,42 G ; > 200,88 112,88 O ; t 157 32 "cartão" 14 G ; t 157 108 "empurrão" 14 O | Elipses são estados. Setas são transições, com o evento escrito em cima.

## A tabela diz tudo

| Estado | cartão | empurrão |
| travada | destravada | travada |
| destravada | destravada | travada |

Quatro casas, nenhuma vazia. Empurrar travada não faz nada: é uma seta que volta ao **mesmo** estado. Esquecer essa seta é o erro mais comum. A pergunta que o evita: «para **cada** estado, o que acontece com **cada** evento?».

E passar o cartão duas vezes? Continua destravada, e você pagou à toa. O modelo revelou um defeito do projeto!

## Simular é andar com o dedo

::: Quem fica preso?
? Começa travada. Eventos: cartão, empurrão, empurrão, cartão. Onde termina?
cartão: destravada.
empurrão: travada.
empurrão: travada.
cartão: destravada.
= destravada
:::

## Autômatos que leem

Troque eventos por letras. A máquina lê uma palavra letra por letra. Se terminar em um **estado final**, aceita. Este aceita palavras de 0 e 1 com quantidade **par** de uns:

```py
def aceita(palavra):
    estado = "par"
    for c in palavra:
        if c == "1":
            if estado == "par":
                estado = "ímpar"
            else:
                estado = "par"
    return estado == "par"

print(aceita("1010"))
print(aceita("111"))
print(aceita(""))
---
True
False
True
```

A palavra vazia foi aceita: zero uns é par. O estado inicial também é final. Repare que a máquina **não conta**. Ela só troca de lado a cada 1.

Uma conferência assim, o bit de paridade, ajuda a descobrir erros de transmissão.

## O que ele não consegue

Verificar se há a mesma quantidade de parênteses abrindo e fechando, sem limite de tamanho, é impossível para um autômato com número finito de estados. Ele precisaria lembrar um número que pode crescer para sempre. Para isso, acrescenta-se uma pilha.

## Eles estão por toda parte

- O semáforo: três estados e um relógio como evento.
- O inimigo do jogo: patrulha, persegue, foge.
- O campo de CPF que só deixa digitar números e pontos.

Pensar em estados evita um monte de «se» embolados.

## Desenhe a máquina de lavar

Observe uma máquina de lavar, um micro-ondas ou um portão eletrônico. Liste os estados e os eventos. Faça a tabela **completa**, sem casa vazia. O que acontece se abrirem a porta durante o funcionamento? Se a sua tabela não souber responder, você achou o que falta. Troque com um colega, que deve tentar quebrar o seu modelo com uma sequência maluca de eventos.
