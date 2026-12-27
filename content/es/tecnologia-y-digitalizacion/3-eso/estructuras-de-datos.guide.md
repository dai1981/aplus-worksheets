## Un mismo dato, cuatro muebles

Tienes veinte platos. Puedes apilarlos, ponerlos en fila sobre la encimera, colgarles una etiqueta o colocarlos en una rejilla de cuatro por cinco. Los platos no cambian; cambia **qué es fácil hacer con ellos**. Elegir una estructura de datos es elegir el mueble.

## La pila: solo se toca lo de arriba

LIFO, *last in, first out*: el último que entra es el primero que sale.

```py
historial = []
historial.append("portada")
historial.append("deportes")
historial.append("partido")
print(historial.pop())
print(historial)
---
partido
['portada', 'deportes']
```

Así funciona el botón Atrás. También Deshacer: lo último que hiciste es lo primero que se deshace.

## La cola: respeta el turno

FIFO, *first in, first out*: quien llega primero sale primero. En una impresora compartida, en el panel de la pescadería, en los mensajes que esperan a que vuelva la cobertura.

```py
cola = ["Irene", "Marc"]
cola.append("Aitana")
print(cola.pop(0))
print(cola)
---
Irene
['Marc', 'Aitana']
```

La única diferencia con la pila es ese 0: se quita por delante y no por detrás.

::: Sigue las operaciones
? Con los valores 5, 8 y 3 metidos en ese orden, se saca uno, se mete el 6 y se saca otro. ¿Qué dos valores salen en una pila? ¿Y en una cola?
Pila: sale el 3; se mete el 6 encima; sale el 6.
Cola: sale el 5; el 6 se pone al final; sale el 8.
= Pila: 3 y 6 · Cola: 5 y 8
:::

## La pila que corrige paréntesis

¿Cómo sabe el editor que falta un paréntesis? Apila cada «(» y desapila uno con cada «)». Si al final la pila está vacía, todo cuadra. Si quiere desapilar y no hay nada, sobra un cierre.

```py
def cuadra(texto):
    pila = []
    for c in texto:
        if c == "(":
            pila.append(c)
        elif c == ")":
            if len(pila) == 0:
                return False
            pila.pop()
    return len(pila) == 0

print(cuadra("(2 + (3 * 4))"))
print(cuadra("(2 + 3))"))
---
True
False
```

## La matriz: filas y columnas

Una lista de listas. El primer índice es la fila; el segundo, la columna; los dos empiezan en 0.

!cells X O . / . X . / . . O noidx | t[1][1] es la X del centro; t[2][2] es la O de la esquina.

En el cine, fila 7 butaca 12; en una foto, el píxel de la fila 300 y la columna 80; en una hoja de cálculo, la celda. Si te equivocas de orden, no siempre salta un error: a veces lees otra casilla y no te enteras.

## La decisión

| Lo que más vas a hacer | Mueble |
| volver al último paso | pila |
| atender por orden | cola |
| buscar por un nombre | diccionario |
| moverte por un tablero | matriz |

Fíjate en la primera columna: no pregunta **qué** guardas, sino **qué harás** con ello.

## Del papel al prototipo

Un proyecto de clase no empieza por el código.

!flow problema en una frase ; estructura elegida ; prototipo feo ; prueba y mejora | El prototipo feo es la fase que casi todos se saltan.

*Problema:* en la biblioteca se forman líos con los préstamos. *Estructuras:* un diccionario de libro a lector y, para cada libro muy pedido, una cola de espera. *Prototipo:* tres libros y cuatro lectores, sin menús ni colores. Si con eso funciona, crecer es fácil.

## Diseña sin programar

Elige uno: el triaje de un centro de salud, el garaje de un edificio, una lista de reproducción con botón de «anterior». Escribe qué se guarda, qué operaciones se harán más a menudo y qué estructura propones para cada parte. Defiéndelo ante un compañero que intente encontrar un caso en el que tu elección sea incómoda.
