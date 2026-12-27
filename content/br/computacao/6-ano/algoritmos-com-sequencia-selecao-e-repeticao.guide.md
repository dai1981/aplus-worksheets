## Três peças de montar

Com poucas peças de encaixe dá para montar um castelo, um barco ou um dinossauro. Nos algoritmos as peças são só três. O que muda é a maneira de combiná-las.

| Peça | Pergunta que ela responde |
| sequência | o que vem depois? |
| seleção | por qual caminho? |
| repetição | mais uma vez? |

## Sequência: a variável guarda só o último valor

```py
x = 8
y = x
x = 3
print(x, y)
---
3 8
```

O y não «segue» o x. Na segunda linha ele copiou o 8 e ficou com ele. Leia o **=** como «recebe», não como «é igual».

## Seleção: uma porta por vez

Um cinema cobra meia de quem tem menos de 12 anos ou mais de 59.

```py
idade = 63
if idade < 12:
    print("meia")
elif idade >= 60:
    print("meia")
else:
    print("inteira")
---
meia
```

O elif só é olhado quando o if falhou. O else é o «resto do mundo».

## O recuo é a cerca

!mark if_chove:=porta leve_capa=dentro feche_a_janela=dentro saia=fora | O que está recuado pertence ao if. «saia» acontece sempre.

Em português a vírgula muda a frase. Em Python, quatro espaços mudam o programa.

## Repetição: range para antes

range(3, 8) gera 3, 4, 5, 6, 7. O 8 é a placa de «pare»: não entra. Para saber quantas voltas, subtraia: 8 − 3 = 5.

```py
total = 0
for dia in range(1, 6):
    total = total + dia
print(total)
---
15
```

::: Acompanhe na tabela
? No programa acima, quanto vale total depois da terceira volta?
Volta 1: 0 + 1 = 1.
Volta 2: 1 + 2 = 3.
Volta 3: 3 + 3 = 6.
= 6
:::

E se a linha «total = 0» estivesse **dentro** do for? A cada volta tudo recomeçaria, e a resposta seria 5. Vale testar.

## Tudo junto: números pares

```py
cont = 0
for n in range(1, 11):
    if n % 2 == 0:
        cont = cont + 1
print(cont)
---
5
```

Uma repetição, com uma seleção dentro, dentro de uma sequência. O sinal % dá o **resto** da divisão.

## Desafio: o jogo do Pim

Brincadeira antiga: conta-se em roda, e nos múltiplos de 4 se diz «pim». Escreva o algoritmo em português, com as três peças. Jogue com cinco pessoas até 30. Depois transforme em Python. Quem erra mais: a roda ou o programa?
