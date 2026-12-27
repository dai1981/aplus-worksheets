## Árboles que crecen hacia abajo

En informática, los árboles tienen la raíz arriba y las hojas abajo. Seguramente ya los conoces: las carpetas de un ordenador, el cuadro de una eliminatoria de copa, el índice de este curso.

!tree 3.º_ESO(Lengua(poema.odt),Tecnología(robot.py,placa.png)) | Raíz: 3.º ESO. Hojas: los tres archivos.

- **Padre e hijo**: Tecnología es hija de 3.º ESO y madre de robot.py.
- **Hoja**: nodo sin hijos.
- **Altura**: cuántos niveles tiene. Aquí, tres.

## ¿Árbol o grafo?

Todo árbol es un grafo, pero especial. Entre dos nodos cualesquiera hay **un único camino**, y nunca se cierra un ciclo. De ahí sale una regla fácil de comprobar: un árbol con n nodos tiene siempre **n − 1 aristas**. En el dibujo hay 6 nodos y 5 líneas.

El plano del metro no es un árbol: puedes ir a un sitio de varias formas.

## El árbol que ordena solo

En un **árbol binario de búsqueda** cada nodo tiene, como mucho, dos hijos. Lo menor va a la izquierda; lo mayor, a la derecha. Metamos 45, 20, 60, 30, 70 y 50, uno a uno.

!tree 45(20(libre,30),60(50,70)) | El 30 baja a la izquierda de 45 y luego a la derecha de 20.

Para buscar el 50 solo se miran 45, 60 y 50. En cada paso se descarta una rama entera, igual que en la búsqueda binaria.

::: ¿Dónde va el 35?
? Inserta el 35 en ese árbol.
35 < 45: izquierda. Llego al 20.
35 > 20: derecha. Llego al 30.
35 > 30: derecha. Está libre.
= Hijo derecho del 30
:::

## Tres maneras de pasear

- **En orden**: izquierda, nodo, derecha. Da 20, 30, 45, 50, 60, 70. ¡Ordenados!
- **Preorden**: nodo, izquierda, derecha. Da 45, 20, 30, 60, 50, 70. Si insertas los valores en ese orden, reconstruyes el mismo árbol.
- **Postorden**: izquierda, derecha, nodo. Da 30, 20, 50, 70, 60, 45. Sirve para calcular el tamaño de una carpeta: primero el de cada subcarpeta.

Truco: rodea el árbol con un lápiz por la izquierda, sin levantarlo. Apunta el nodo al pasar por su izquierda (preorden), por debajo (en orden) o por su derecha (postorden).

## El orden de llegada importa

¿Y si llegan 10, 20, 30, 40, 50? Cada uno es mayor que el anterior y todos cuelgan a la derecha. El árbol se convierte en una lista y buscar vuelve a ser lento. Con los mismos cinco valores en otro orden, 30, 10, 40, 20, 50, la altura baja de 5 a 3.

## Explorar un grafo

En un grafo puede haber ciclos, así que hay que **marcar** lo visitado para no dar vueltas.

```py
g = {"A": ["B", "C"], "B": ["A", "D"],
     "C": ["A", "D"], "D": ["B", "C", "E"],
     "E": ["D"]}
cola = ["A"]
visto = ["A"]
while len(cola) > 0:
    v = cola.pop(0)
    for w in g[v]:
        if w not in visto:
            visto.append(w)
            cola.append(w)
print(visto)
---
['A', 'B', 'C', 'D', 'E']
```

Es el recorrido en anchura: usa una **cola** y avanza por capas. Si en lugar de una cola pones una pila, avanza en profundidad, como quien recorre un laberinto pegado a una pared.

| Quiero… | Recorrido |
| el camino con menos aristas | anchura |
| salir de un laberinto | profundidad |
| saber si todo está conectado | cualquiera |

## El árbol de tu casa y el de tu ordenador

Dibuja el árbol de carpetas de tus documentos hasta el tercer nivel. Calcula su altura y cuenta nodos y aristas: ¿se cumple la regla de n − 1? Busca la rama más profunda. Si para llegar a un archivo hay que abrir más de cuatro carpetas, reorganiza y vuelve a dibujar. Compara los dos árboles: ¿en cuál encontrarías antes un trabajo de hace un año?
