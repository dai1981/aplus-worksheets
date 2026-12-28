## El mate adentro del mate
Dibujá a alguien tomando mate. En el mate hay grabado un dibujo: la misma persona tomando mate. Y en ese mate… Llega un punto en que el lápiz ya no puede: ahí se frena. Una función recursiva es eso: se usa **a sí misma** con algo más chico, hasta un punto donde se contesta directo.

## Dos ingredientes, ninguno opcional
```py
def cuenta(n):
    if n == 0:
        print("¡Despegue!")
        return
    print(n)
    cuenta(n - 1)

cuenta(3)
---
3
2
1
¡Despegue!
```

- **Caso base**: `n == 0`. Contesta sin llamarse.
- **Paso recursivo**: `cuenta(n - 1)`. Se llama con algo **más cerca** del caso base.

Si falta el primero o el segundo no se achica, aparece `RecursionError`: la computadora corta cerca de las 1000 llamadas pendientes.

## Bajar y volver
!cells f(4) f(3) f(2) f(1) f(0)* noidx | Cada llamada queda en pausa esperando a la siguiente. La última es la primera en contestar.

`f(n) = n + f(n − 1)`, `f(0) = 0`:

| Vuelve | Cuenta |
| f(0) | 0 |
| f(1) | 1 + 0 = 1 |
| f(2) | 2 + 1 = 3 |
| f(3) | 3 + 3 = 6 |
| f(4) | 4 + 6 = 10 |

Las sumas se hacen **a la vuelta**. ¿Qué cambia si el `print` va antes o después de la llamada?

```py
def antes(n):
    if n > 0:
        print(n, end=" ")
        antes(n - 1)

def despues(n):
    if n > 0:
        despues(n - 1)
        print(n, end=" ")

antes(4)
despues(4)
---
4 3 2 1 1 2 3 4 
```

## Pensar en confianza
El truco mental: **suponé** que la función ya funciona para el caso más chico. ¿Qué te falta agregar?

::: Contar las letras a
? ¿Cuántas «a» hay en una palabra, sin usar un bucle?
Palabra vacía: 0. Es el caso base.
Si no: miro la primera letra (1 o 0) y le sumo las del resto.
= `contar("asado")` → 1 + contar("sado") → … → 2.
:::

```py
def contar(p):
    if p == "":
        return 0
    primera = 1 if p[0] == "a" else 0
    return primera + contar(p[1:])

print(contar("asado"), contar("empanada"))
---
2 3
```

## Ramas: cuando se llama dos veces
Un árbol de caldén: un tronco que se divide en dos ramas, y cada rama es **un árbol más chico**.

!draw 340 160 ; - 170,150 170,100 N 7 ; - 170,100 120,66 N 5 ; - 170,100 220,66 N 5 ; - 120,66 92,46 N 4 ; - 120,66 132,38 N 4 ; - 220,66 208,38 N 4 ; - 220,66 248,46 N 4 ; - 92,46 78,34 G 3 ; - 92,46 94,26 G 3 ; - 132,38 124,18 G 3 ; - 132,38 144,20 G 3 ; - 208,38 196,20 G 3 ; - 208,38 216,18 G 3 ; - 248,46 246,26 G 3 ; - 248,46 262,34 G 3 | Nivel 1: una rama. Nivel 2: dos. Nivel 3: cuatro. Nivel 4: ocho. Total: 15.

El total cumple r(n) = 1 + 2 · r(n − 1). Con 20 niveles pasa del millón: la recursión doble **explota**.

## Recordar lo ya calculado
Fibonacci ingenuo calcula `f(3)` una y otra vez. Guardando resultados en un diccionario se arregla:

```py
visto = {}
def fib(n):
    if n < 2:
        return n
    if n not in visto:
        visto[n] = fib(n - 1) + fib(n - 2)
    return visto[n]

print(fib(50))
---
12586269025
```

Sin el diccionario, esa misma cuenta tardaría horas.

## ¿Recursión o bucle?
Para una fila de cosas, bucle: más simple y con menos memoria. Para cosas **anidadas** (carpetas, árboles, laberintos, comentarios que responden comentarios), recursión.

## Torres de Hanói con tapas
Tres platos y cuatro tapas de distinto tamaño. Se mueve una por vez y nunca una grande sobre una chica. Anotá los movimientos mínimos para 1, 2, 3 y 4 tapas. Escribí la regla que lleva de un número al siguiente. ¿Cuántos harían falta para 10?
