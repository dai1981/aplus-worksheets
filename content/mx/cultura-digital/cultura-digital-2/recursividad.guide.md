## Una muñeca dentro de otra
En los tianguis hay muñecas que se abren y traen otra adentro, y otra, hasta una que ya no se abre. Para contarlas: “las que hay en esta son **1 más** las que haya adentro”. Y la última, la maciza, responde “aquí termina”.

Eso es recursión: resolver algo usando una versión **más chica** de lo mismo.

## Los dos ingredientes
| Pieza | Pregunta |
| caso base | ¿cuál es tan fácil que se contesta sin pensar? |
| paso recursivo | ¿cómo reduzco el problema? |

```py
def cuenta(n):
    if n == 1:
        return 1
    return 1 + cuenta(n - 1)
print(cuenta(5))
---
5
```

## Bajar y luego subir
El factorial: 4! = 4 × 3 × 2 × 1.

```py
def fact(n):
    if n == 0:
        return 1
    return n * fact(n - 1)
print(fact(4))
---
24
```

!cells fact(4) fact(3) fact(2) fact(1) fact(0)* noidx | De bajada, cada llamada **espera**. La última contesta 1.

De regreso: 1, luego 1 × 1 = 1, 2 × 1 = 2, 3 × 2 = 6, 4 × 6 = 24. Las multiplicaciones ocurren **al volver**.

::: Hazlo a mano
? `f(n) = 3 + f(n − 1)`, con `f(0) = 2`. ¿Cuánto vale f(4)?
f(0) = 2.
f(1) = 5, f(2) = 8, f(3) = 11.
= f(4) = 14. Empezar desde el caso base es más fácil que desde arriba.
:::

## Pirámides y conejos
En la pirámide de números, cada piso suma los de abajo. `suma(n) = n + suma(n − 1)`.

La serie de Fibonacci pide **dos** llamadas:

```py
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
print([fib(i) for i in range(10)])
---
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

Es corta, pero repite trabajo: para fib(30) hace más de un millón de llamadas. Un `for` lo hace en 30 vueltas.

## Dónde de verdad conviene
Las carpetas tienen carpetas. Los comentarios tienen respuestas con respuestas. No sabes cuántos niveles hay, y la recursión no lo necesita saber.

```py
def total(x):
    if isinstance(x, int):
        return x
    return sum(total(y) for y in x)
print(total([4, [1, 2], [3, [5]]]))
---
15
```

## Dibujos que se repiten
!draw 340 160 ; - 170,150 170,100 N 6 ; - 170,100 125,65 N 5 ; - 170,100 215,65 N 5 ; - 125,65 95,45 G 4 ; - 125,65 140,35 G 4 ; - 215,65 200,35 G 4 ; - 215,65 245,45 G 4 ; - 95,45 75,38 G 3 ; - 95,45 92,22 G 3 ; - 140,35 128,15 G 3 ; - 140,35 155,17 G 3 ; - 200,35 185,17 G 3 ; - 200,35 212,15 G 3 ; - 245,45 248,22 G 3 ; - 245,45 265,38 G 3 | “Para dibujar un árbol: dibuja una rama y, en la punta, dos árboles más chicos.”

::: ¿Cuántas puntas?
? El árbol de la figura se dividió 3 veces. ¿Y si se divide 10?
Cada división duplica.
2³ = 8 y 2¹⁰ = 1 024.
= 8 puntas y 1 024.
:::

## Cuando no se detiene
Python corta más o menos a las mil llamadas: `RecursionError`. Las causas: olvidaste el caso base o tu problema no se achica. Con `fact(-1)` el caso base queda atrás y nunca se alcanza.

## Ideas por ajustar
- “La función se vuelve a empezar.” No: se abre **otra** copia, con sus propias variables.
- “Es más rápida.” Suele ser más clara, no más veloz.

## Teatro de llamadas
Seis estudiantes en fila. Al primero le piden 5!. Solo sabe multiplicar por 5 y preguntarle al de atrás por 4!. Así hasta quien contesta “1”. Después, las respuestas regresan. Repitan **sin** caso base y vean cuánto tarda alguien en decir “¿y ahora a quién le pregunto?”.
