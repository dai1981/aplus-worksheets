## Veinte preguntas
«¿Es un animal?» Sí. «¿Vive en el agua?» No. «¿Vuela?» Sí. Con 20 preguntas bien elegidas se distinguen más de un millón de cosas (2²⁰ = 1048576). Cada respuesta tira la mitad de las opciones. El dibujo de esas preguntas es un **árbol**, y la forma en que lo guardamos es lo que hace rápida a una computadora.

## Vocabulario de familia
!tree Fotos(2025(Mar.jpg,Nieve.jpg),2026(Cumple(Torta.jpg))) | `Fotos` es la raíz. `Mar.jpg`, `Nieve.jpg` y `Torta.jpg` son hojas. `Cumple` es hijo de `2026`.

Un árbol es un grafo **conectado y sin ciclos**. De ahí salen dos hechos: entre dos nodos hay **un solo** camino, y con n nodos hay siempre **n − 1** aristas.

::: ¿Es un árbol?
? Ocho pueblos unidos por ocho rutas, todos comunicados.
Un árbol de 8 nodos tendría 7 aristas.
Sobra una.
= No. Hay un ciclo. Es una buena noticia: si se corta una ruta de ese ciclo, nadie queda aislado.
:::

## Árbol binario de búsqueda
Regla: menores a la izquierda, mayores a la derecha. En **todos** los nodos.

!tree 50(30(20,40),70(60,–)) | Para buscar 60: es mayor que 50, a la derecha; menor que 70, a la izquierda. Tres miradas.

::: Insertar en orden de llegada
? Llegan 50, 30, 70, 20, 40, 60. ¿Y si llegaran 20, 30, 40, 50, 60, 70?
Primer caso: sale el árbol del dibujo, con 3 niveles.
Segundo: cada uno es mayor que el anterior; todos van a la derecha.
= Un árbol de 6 niveles, que es una lista torcida. El orden de llegada decide la forma.
:::

Hay árboles que se reacomodan solos para no torcerse (AVL, rojo-negro). Los usan las bases de datos.

## Tres formas de recorrer
| Recorrido | Regla | Da |
| en orden | izq, nodo, der | 20 30 40 50 60 70 |
| preorden | nodo, izq, der | 50 30 20 40 70 60 |
| postorden | izq, der, nodo | 20 40 30 60 70 50 |

**En orden** devuelve los valores ordenados. **Postorden** sirve para calcular el tamaño de una carpeta: primero hay que saber el de las de adentro.

```py
arbol = (50, (30, (20, None, None), (40, None, None)), (70, (60, None, None), None))

def en_orden(n):
    if n is None:
        return []
    return en_orden(n[1]) + [n[0]] + en_orden(n[2])

print(en_orden(arbol))
---
[20, 30, 40, 50, 60, 70]
```

Tres líneas gracias a la recursión.

## Grafos: anchura y profundidad
**Anchura** (cola): capa por capa; encuentra el camino con **menos aristas**. **Profundidad** (pila): sigue hasta chocar y vuelve; sirve para salir de laberintos.

```py
from collections import deque
rutas = {"Salta": ["Jujuy", "Tucumán"], "Jujuy": ["Salta"], "Tucumán": ["Salta", "Santiago", "Catamarca"], "Santiago": ["Tucumán", "Córdoba"], "Catamarca": ["Tucumán", "Córdoba"], "Córdoba": ["Santiago", "Catamarca"]}
dist = {"Salta": 0}
cola = deque(["Salta"])
while cola:
    c = cola.popleft()
    for v in rutas[c]:
        if v not in dist:
            dist[v] = dist[c] + 1
            cola.append(v)
print(dist)
---
{'Salta': 0, 'Jujuy': 1, 'Tucumán': 1, 'Santiago': 2, 'Catamarca': 2, 'Córdoba': 3}
```

El `if v not in dist` evita dar vueltas para siempre en los ciclos.

## Con kilómetros, otra historia
Menos tramos no es menos distancia. Cuando las aristas tienen peso se usa **Dijkstra**: siempre se avanza desde el lugar más cercano al origen. Es lo que hace el navegador del auto.

## El árbol de tu familia, ¿es un árbol?
Dibujá tu árbol genealógico con abuelos, tíos y primos. ¿Cumple «n − 1 aristas»? ¿Cuántas flechas llegan a vos? Discutan por qué, en computación, un nodo tiene **un** solo padre y qué estructura describe mejor a una familia real.
