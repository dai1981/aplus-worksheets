## Fazer mil contas com cinco linhas
A calculadora faz uma conta por vez. Um programa repete, decide e guarda. Usaremos Python, gratuito e com comandos em inglês simples. O objetivo aqui é **pensar matemática** com ele.

```py
capital = 1000
taxa = 0.02
montante = capital * (1 + taxa) ** 12
print(round(montante, 2))
---
1268.24
```

Repare: o decimal usa **ponto**; `**` é potência; `round` arredonda.

## Guardar não é igualar
`x = x + 1` é absurdo em álgebra e rotina em programação. Leia da direita para a esquerda: «calcule x + 1 e guarde em x». Para **perguntar** se são iguais, use `==`.

| Símbolo | Faz | 17 e 5 |
| `/` | divide | 3.4 |
| `//` | quociente inteiro | 3 |
| `%` | resto | 2 |

O resto decide se um número é par, múltiplo, bissexto.

## Decidir
```py
n = 84
if n % 2 == 0:
    print("par")
else:
    print("ímpar")
---
par
```

O recuo (4 espaços) diz o que está **dentro** do if. Dois-pontos no fim da linha: esquecê-los é o erro número um.

## Repetir
`range(1, 6)` produz 1, 2, 3, 4, 5. O 6 fica de fora.

```py
soma = 0
for i in range(1, 101):
    if i % 3 == 0:
        soma = soma + i
print(soma)
---
1683
```

É a soma dos múltiplos de 3 até 100. Confira com uma PA: 33 termos, (3 + 99) × 33 ÷ 2 = 1.683.

Se `soma = 0` estivesse dentro do laço, seria zerada a cada volta.

## Enquanto
Quando não se sabe o número de voltas:

```py
saldo = 1000
meses = 0
while saldo < 2000:
    saldo = saldo * 1.015
    meses = meses + 1
print(meses)
---
47
```

Dobrar a 1,5% ao mês leva 47 meses. Sem logaritmo! Compare: log 2 ÷ log 1,015 ≈ 46,6.

## Criar suas funções
```py
def delta(a, b, c):
    return b ** 2 - 4 * a * c

print(delta(1, -5, 6))
print(delta(1, 2, 5))
---
1
-16
```

Igual à matemática: entram valores, sai um valor. `return` devolve; `print` só mostra.

## Simular
```py norun
from random import randint
vezes = 0
for i in range(10000):
    if randint(1, 6) + randint(1, 6) == 7:
        vezes = vezes + 1
print(vezes / 10000)
```

O resultado muda a cada execução, sempre perto de 0,167. É a frequência relativa em ação.

## Ler o erro
A última linha da mensagem diz o tipo: *SyntaxError*, escrita; *NameError*, nome que não existe; *ZeroDivisionError*. E o pior erro é o que não avisa: programa roda, resposta errada. **Teste com um caso que você sabe resolver.**

## Detetives de números
Escrevam programas para: (a) listar os primos até 100; (b) encontrar todos os ternos pitagóricos com lados até 30; (c) descobrir em quantos passos a sequência de Collatz de cada número até 50 chega a 1. Façam antes, à mão, um caso pequeno. Que número até 50 demora mais? Formulem uma pergunta nova que só o computador responderia em tempo razoável.
