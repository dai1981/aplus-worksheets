## Platos, tortillería y directorio
El último plato lavado es el primero que tomas. En la tortillería, quien llegó primero sale primero. En el directorio del edificio buscas por nombre. Tres maneras de guardar, tres estructuras.

| Estructura | Regla | Úsala para |
| pila | último en entrar, primero en salir | deshacer |
| cola | primero en entrar, primero en salir | turnos |
| diccionario | por nombre | consultar |
| matriz | fila y columna | tableros, mapas |

!pic mxd-pilacola | Fíjate por dónde entra y por dónde sale cada quien.

## Pila: el botón deshacer
```py
acciones = []
acciones.append("escribir")
acciones.append("negritas")
acciones.append("borrar foto")
print("Deshacer:", acciones.pop())
print(acciones)
---
Deshacer: borrar foto
['escribir', 'negritas']
```

::: ¿Paréntesis bien cerrados?
? Usa una pila para revisar `( [ ] )` y `( [ ) ]`.
Primero: entra (, entra [; llega ] y arriba está [: sale. Llega ) y arriba está (: sale. Vacía.
Segundo: entra (, entra [; llega ) pero arriba está [.
= El primero está bien; el segundo, no. Así revisa tu editor los paréntesis.
:::

## Cola: turnos en el Centro de Salud
```py
from collections import deque
fila = deque(["Rosa", "Beto"])
fila.append("Lupita")
print("Pasa", fila.popleft())
fila.append("Don Chuy")
print(list(fila))
---
Pasa Rosa
['Beto', 'Lupita', 'Don Chuy']
```

¿Y una urgencia? Entonces no gana quien llegó antes, sino quien está más grave: es una **cola de prioridad**. Escoger la estructura es decidir qué se considera justo.

## Matriz: la tabla de lotería
```py
tabla = [["gallo", "dama", "sol"],
         ["mano", "luna", "nopal"]]
print(tabla[1][2])
for renglon in tabla:
    print(len(renglon))
---
nopal
3
3
```

Primero la **fila**, después la **columna**, las dos desde 0. Truco: primero **bajas** y luego caminas a la **derecha**.

!cells gallo dama sol / mano luna nopal* noidx | `tabla[1][2]`: segundo renglón, tercera columna.

## Combinar estructuras
Un catálogo real mezcla:

```py
pedidos = [{"cliente": "Ana", "tacos": 3}, {"cliente": "Leo", "tacos": 5}]
print(sum(p["tacos"] for p in pedidos))
---
8
```

Es una lista (el orden de llegada) de diccionarios (cada pedido con nombres claros).

## ¿Cuál escoges?
::: Tres problemas
? a) Las canciones que siguen. b) Las páginas para el botón Atrás. c) El precio de cada fruta.
a) Se tocan en el orden en que se agregaron.
b) Se regresa a la última visitada.
c) Se busca por nombre.
= Cola, pila, diccionario.
:::

## Diseñar un proyecto
!flow snail=definir ; tree=elegir_estructura ; paper=prototipo ; key=probar_y_mejorar | La estructura se escoge **antes** de programar, pero se puede cambiar después de probar.

Pregunta guía: ¿qué operación haré **más veces**? Esa manda.

## Cuidado
- `pop()` en una pila vacía truena. Pregunta antes si hay algo.
- `lista.pop(0)` funciona como cola, pero recorre a todos los demás: con miles de elementos es lenta.
- “Una lista sirve para todo.” Sirve; no siempre conviene.

## Fila virtual
Diseñen los turnos de la cooperativa del plantel para que nadie pierda el receso formado. Dibujen la estructura, simulen con papelitos diez llegadas y cinco atenciones, y decidan qué pasa si alguien se va o pide cambiar su orden. Escriban las tres operaciones que necesitaría el programa.
