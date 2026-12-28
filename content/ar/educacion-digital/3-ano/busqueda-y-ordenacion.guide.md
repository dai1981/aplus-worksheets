## Encontrar un nombre entre 35 millones
El padrón electoral argentino tiene unos 35 millones de personas. Buscando de a una, a mil por segundo, se tardaría casi diez horas. Buscando bien, alcanzan **26 miradas**. No es una computadora mejor: es una idea mejor.

## La idea: tirar la mitad
!cells 6 11 18 27! 40 52* 63 | Buscamos 52. Se mira el del medio (27): es menor, así que toda la mitad izquierda se descarta de una sola vez.

```py
def binaria(t, x):
    a, b, pasos = 0, len(t) - 1, 0
    while a <= b:
        m = (a + b) // 2
        pasos = pasos + 1
        if t[m] == x:
            return m, pasos
        if t[m] < x:
            a = m + 1
        else:
            b = m - 1
    return -1, pasos

print(binaria([6, 11, 18, 27, 40, 52, 63], 52))
print(binaria([6, 11, 18, 27, 40, 52, 63], 20))
---
(5, 2)
(-1, 3)
```

El `+ 1` y el `- 1` importan: sin ellos, el bucle puede quedarse mirando siempre el mismo lugar.

::: ¿Cuántas miradas?
? Lista ordenada de 1000 elementos.
1000 → 500 → 250 → 125 → 62 → 31 → 15 → 7 → 3 → 1.
2¹⁰ = 1024 supera a 1000.
= 10 como mucho. Con el doble de datos hace falta **una** más.
:::

Condición innegociable: la lista tiene que estar **ordenada**. Si no, descartás mitades donde quizá estaba.

## Ordenar cartas de truco
**Selección**: buscá la menor y llevala adelante. **Inserción**: lo que hacés al acomodar la mano, una carta por vez. **Burbuja**: compará vecinas y dalas vuelta si están al revés.

!cells inicio: 7 3 6 1 / 1: 1* 3 6 7 / 2: 1* 3* 6 7 / 3: 1* 3* 6* 7* noidx | Selección. En verde, lo que ya no se toca.

```py
def insercion(t):
    for i in range(1, len(t)):
        x = t[i]
        j = i - 1
        while j >= 0 and t[j] > x:
            t[j + 1] = t[j]
            j = j - 1
        t[j + 1] = x
        print(t)

insercion([7, 3, 6, 1])
---
[3, 7, 6, 1]
[3, 6, 7, 1]
[1, 3, 6, 7]
```

## ¿Cuál es mejor?
| | Ya ordenada | Al revés |
| selección | revisa igual | revisa igual |
| inserción | casi no trabaja | lo máximo |
| burbuja con aviso | una pasada | lo máximo |

Con n elementos, en el peor caso se hacen unas n · (n − 1) : 2 comparaciones.

!fn 0 10 0 50 1 10 x^2/2-x/2@1:10 x@0:10 | Verde: comparaciones para ordenar. Naranja: buscar de a uno. Al duplicar los datos, la verde se multiplica por cuatro.

Para un millón de datos se usan otros, como *merge sort*: parten la lista, ordenan las mitades y las unen. El `sorted()` de Python combina esa idea con la inserción.

## ¿Conviene ordenar primero?
Si vas a buscar **una** vez, no: ordenar cuesta más que mirar todo. Si vas a buscar mil veces, sí. Es la misma cuenta que hacés antes de ordenar tu pieza.

## Ordenar… ¿según qué?
«10» va antes que «9» si son textos. Los nombres con mayúscula van antes que los de minúscula, y la «ñ» queda después de la «z». Para el padrón hay que definir el criterio y escribirlo.

## Torneo de métodos
Doce cartas mezcladas, tres equipos, un método cada uno. Alguien cuenta **comparaciones**, no segundos. Repitan con las cartas casi ordenadas. ¿Cambió el ganador? Después, un truco: ¿cuántas preguntas de sí o no hacen falta para adivinar una carta de las 40?
