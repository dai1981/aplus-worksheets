## A boneca dentro da boneca

Abra uma boneca russa: há outra dentro. Abra essa: há outra. Até que aparece uma pequenina, inteira, que **não abre**. Essa última é o segredo de toda recursão. Sem ela, você passaria a vida abrindo bonecas.

- Bonecas que abrem: **passo recursivo**.
- A que não abre: **caso base**.

## Confie na função

Quem começa tenta imaginar todas as chamadas de uma vez e se perde. Troque de estratégia. Suponha que a função **já funciona** para um tamanho menor e pergunte só: o que falta para o meu tamanho?

Contar pessoas em uma fila: «quantas há depois de você? Some um». Cada pessoa sabe fazer só isso. A última responde «nenhuma».

```py
def fila(pessoas):
    if pessoas == []:
        return 0
    return 1 + fila(pessoas[1:])

print(fila(["Jô", "Lu", "Téo"]))
---
3
```

## Desce empilhando, sobe calculando

!steps fila de 0 ; fila de 1 ; fila de 2 ; fila de 3 | Desce-se da maior à menor; as contas são feitas na volta: 0, 1, 2, 3.

Cada chamada fica **esperando** a de dentro. As que esperam ocupam memória, em uma pilha. O Python permite perto de mil chamadas empilhadas; depois interrompe o programa.

## Observe a ida e a volta

```py
def eco(n):
    if n == 0:
        print("fundo")
        return
    print("desce", n)
    eco(n - 1)
    print("sobe", n)

eco(2)
---
desce 2
desce 1
fundo
sobe 1
sobe 2
```

O que está **antes** da chamada acontece na descida. O que está **depois** acontece na subida, em ordem inversa.

## Dois defeitos fatais

::: Ache o defeito
? def g(n): if n == 0: return 0; senão return n + g(n − 2). O que acontece com g(5)?
5, 3, 1, −1, −3…
Ela pula o zero e continua para sempre.
= falta um caso base para os ímpares: use n <= 0
:::

O primeiro defeito é não ter caso base. O segundo, mais discreto, é ter e **nunca chegar** a ele.

## Laço ou recursão?

| Problema | Fica mais natural com |
| somar de 1 a 100 | laço |
| percorrer pastas dentro de pastas | recursão |
| desenhar uma samambaia | recursão |

Tudo o que se faz com uma se faz com a outra. A recursão brilha quando o problema **contém uma cópia menor de si mesmo**.

## Nem sempre é esperta

A sequência de Fibonacci, cada número somando os dois anteriores, tem uma versão recursiva lindíssima e lentíssima: ela calcula os mesmos valores milhares de vezes. Beleza não é velocidade.

## A torre que muda de pino

Monte a torre de Hanói com três moedas de tamanhos diferentes e três pires. Regra: nunca uma maior sobre uma menor. Conte os movimentos para 1, 2 e 3 moedas: 1, 3, 7. Descubra a regra e preveja para 4. Depois explique em uma frase recursiva: «para mover n moedas, primeiro movo… depois… e por fim…».
