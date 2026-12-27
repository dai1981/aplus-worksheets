## La liguilla crece al revés
Ocho equipos, cuatro partidos, dos semifinales, una final. Dibújala de cabeza y tendrás un **árbol**: la campeona es la raíz y los ocho equipos son las hojas.

::: ¿Cuántos partidos?
? En una eliminatoria a un solo juego con 32 equipos, ¿cuántos partidos se juegan?
Cada partido elimina a uno.
Hay que eliminar a 31.
= 31. No hace falta sumar 16 + 8 + 4 + 2 + 1, aunque da lo mismo.
:::

## Vocabulario de familia
!tree Documentos(Escuela(Historia,Digital(robot.py)),Fotos(Playa)) | `Documentos` es la raíz; `Historia`, `robot.py` y `Playa` son hojas.

| Palabra | Significa |
| raíz | la única sin padre |
| hoja | la que no tiene hijos |
| nivel | qué tan lejos está de la raíz |

Un árbol es un grafo **conexo y sin ciclos**. Con n nodos tiene siempre n − 1 aristas. Quita una y se parte; agrega una y aparece un ciclo.

## Árbol binario de búsqueda
Regla: menores a la izquierda, mayores a la derecha. En **cada** nodo.

Insertemos 50, 30, 70, 40, 60, 80.

!tree 50(30(–,40),70(60,80)) | El 40: es menor que 50, va a la izquierda; mayor que 30, a la derecha.

::: Inserta el 65
? ¿Dónde queda?
65 > 50: derecha.
65 < 70: izquierda.
65 > 60: derecha de 60.
= Es hijo derecho del 60. Tres comparaciones.
:::

## Recorrerlo en orden
Izquierda, nodo, derecha: 30, 40, 50, 60, 70, 80. **Sale ordenado.**

```py
arbol = (50, (30, None, (40, None, None)), (70, (60, None, None), (80, None, None)))
def en_orden(a):
    if a is None:
        return []
    return en_orden(a[1]) + [a[0]] + en_orden(a[2])
print(en_orden(arbol))
---
[30, 40, 50, 60, 70, 80]
```

La función es recursiva porque el árbol también lo es: cada rama es un árbol.

## Un árbol que se volvió fila
Inserta 10, 20, 30, 40, 50 en ese orden. Todos caen a la derecha: queda una hilera. Buscar ahí es tan lento como en una lista. Por eso existen árboles que se **equilibran** solos.

::: ¿Cuántos caben?
? ¿Cuántos nodos tiene, como máximo, un árbol de 5 niveles? ¿Cuántas comparaciones hacen falta para encontrar uno?
1 + 2 + 4 + 8 + 16 = 31.
A lo más, una por nivel.
= 31 nodos y 5 comparaciones.
:::

## De árbol a grafo
La genealogía parece árbol… hasta que se casan dos primos: aparece un ciclo. Las rutas de una ciudad casi nunca son árbol, y qué bueno: si se cierra una calle, hay otra.

!net T=60,40,Tepic G=170,40,Guadalajara C=60,130,Colima M=290,40,Morelia U=290,130,Uruapan T-G G-C G-M M-U C-U 360x170 | ¿Es un árbol? Hay 5 ciudades y 5 tramos: sobra uno, así que hay un ciclo.

El **recorrido en anchura** desde Tepic: Guadalajara; luego Colima y Morelia; al final, Uruapan. Encuentra el camino con menos tramos.

## Árboles que deciden
¿Es fruta? ¿Tiene hueso? ¿Es amarilla? Con preguntas de sí o no se llega a “mango”. Muchos programas de inteligencia artificial construyen árboles así, eligiendo primero la pregunta que **mejor separa**.

## Para afinar
- La raíz se dibuja arriba, aunque los árboles de verdad no.
- El orden en que insertas cambia la forma.
- Un grafo sin ciclos, pero en dos pedazos, no es un árbol: es un bosque.

## Adivina qué es
Junten 16 tarjetas de animales de México: quetzal, vaquita, tlacuache, cacomixtle… Construyan un árbol de preguntas de sí o no que llegue a cualquiera en **cuatro** preguntas. Pruébenlo con otro equipo. Si algún animal quedó a siete, ¿qué pregunta lo arregla?
