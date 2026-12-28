## La receta de la salsa blanca
En el cuaderno de una abuela, la lasaña dice: «hacé una salsa blanca (pág. 12)». Los canelones, lo mismo. Y el pastel de acelga. La salsa está escrita **una sola vez**. Si un día descubre que con manteca sale mejor, corrige la página 12 y mejoran las tres recetas.

## Definir y llamar son dos momentos
!pic ard-funcion | Arriba, la receta. Abajo, alguien la cocina con ingredientes de verdad.

```py
def salsa(porciones):
    leche = porciones * 100
    return leche

print("lasaña:", salsa(8), "ml")
print("canelones:", salsa(5), "ml")
---
lasaña: 800 ml
canelones: 500 ml
```

`porciones` es el **parámetro**, un hueco. 8 y 5 son los **argumentos**, lo que se pone en el hueco.

## Devolver no es mostrar
La confusión número uno del año.

```py
def con_print(x):
    print(x * 2)

def con_return(x):
    return x * 2

a = con_print(4)
b = con_return(4)
print(a, b)
---
8
None 8
```

`print` muestra algo en la pantalla y **se olvida**. `return` te lo entrega para que sigas trabajando. Con el primero no se puede hacer `con_print(4) + 1`.

Además, `return` termina la función: lo que esté escrito abajo no se ejecuta.

## Funciones adentro de funciones
::: De adentro hacia afuera
? `f(x) = x + 3` y `g(x) = 2x`. ¿Cuánto dan `f(g(5))` y `g(f(5))`?
g(5) = 10, y f(10) = 13.
f(5) = 8, y g(8) = 16.
= 13 y 16. El orden cambia el resultado, como ponerse las medias y las zapatillas.
:::

## Lo que pasa adentro queda adentro
```py
total = 100

def cobrar(precio):
    total = precio * 3
    return total

print(cobrar(20), total)
---
60 100
```

El `total` de adentro es **otra** variable, con el mismo nombre. Es una ventaja: podés usar la función de otra persona sin miedo a que pise tus variables.

## Bibliotecas: recetas ajenas ya probadas
```py
import math
print(math.sqrt(144), math.ceil(7.1), math.floor(7.9))
---
12.0 8 7
```

| Biblioteca | Trae |
| `math` | raíces, π, redondeos |
| `random` | azar |
| `datetime` | fechas |

Antes de programar algo común, fijate si ya existe. Miles de personas ya encontraron los errores por vos.

## Una función, una tarea
Buena señal: se explica con **un verbo**. `leer_notas`, `promediar`, `mostrar_boletin`. Mala señal: `leer_y_promediar_y_mostrar`. Si tiene una «y», son dos.

Y un nombre honesto: `promediar(notas)` se entiende en seis meses; `f2(a)`, no.

## Cuándo no vale la pena
Una línea que se usa una sola vez y se lee clara no necesita función. Se crean por **repetición** o por **claridad**, no por costumbre.

## Cuaderno de recetas del curso
Entre todos armen una biblioteca `segundo.py`. Cada grupo aporta una función con: nombre con verbo, qué recibe, qué devuelve, y **tres casos de prueba** con su resultado. Otro grupo la prueba sin mirar el código. ¿Se entendió solo con el nombre y los ejemplos? Si no, corregí el nombre antes que el código.
