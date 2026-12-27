## Cajones numerados y cajones con nombre
En una **lista** pides “el tercero”. En un **diccionario** pides “el de Yucatán”. Las dos guardan muchos valores; se distinguen por **cómo los encuentras**.

!cells maíz frijol* chile cal | Lista del mandado. El índice empieza en 0, así que `mandado[1]` es “frijol”.

```py
mandado = ["maíz", "frijol", "chile", "cal"]
print(mandado[1], mandado[-1], len(mandado))
---
frijol cal 4
```

¿Por qué cero? El índice dice **cuántos pasos** caminas desde el principio. Para el primero, ninguno.

## Cambiar la lista
```py
mandado = ["maíz", "frijol"]
mandado.append("queso")
mandado[0] = "masa"
mandado.remove("frijol")
print(mandado)
---
['masa', 'queso']
```

| Quiero | Escribo |
| agregar al final | `append(x)` |
| meter en un lugar | `insert(i, x)` |
| quitar el último | `pop()` |
| ¿está? | `x in lista` |

## Recorrer con un acumulador
::: Lluvia de la semana en Tuxtla
? `mm = [0, 12, 30, 8, 0, 25, 5]`. ¿Cuánto llovió y cuántos días hubo lluvia?
Total: 0 + 12 + 30 + 8 + 0 + 25 + 5 = 80.
Días con más de 0: cinco.
= 80 mm en 5 días.
:::

```py
mm = [0, 12, 30, 8, 0, 25, 5]
total = 0
dias = 0
for x in mm:
    total = total + x
    if x > 0:
        dias = dias + 1
print(total, dias)
---
80 5
```

## Rebanadas
`mm[1:4]` toma desde el 1 **hasta antes** del 4: tres elementos. Restar los números da cuántos.

## Diccionarios
```py
lengua = {"Yucatán": "maya", "Oaxaca": "zapoteco", "Jalisco": "wixárika"}
print(lengua["Yucatán"])
lengua["Hidalgo"] = "otomí"
for estado in lengua:
    print(estado, "-", lengua[estado])
---
maya
Yucatán - maya
Oaxaca - zapoteco
Jalisco - wixárika
Hidalgo - otomí
```

Cada estado tiene en realidad **varias** lenguas. ¿Cómo lo guardarías? Con una lista como valor: `{"Oaxaca": ["zapoteco", "mixteco", "mazateco"]}`.

## Contar con un diccionario
```py
votos = ["taco", "torta", "taco", "elote", "taco", "torta"]
cuenta = {}
for v in votos:
    cuenta[v] = cuenta.get(v, 0) + 1
print(cuenta)
---
{'taco': 3, 'torta': 2, 'elote': 1}
```

`get(v, 0)` significa: “dame lo que haya; si no hay nada, cero”.

## Errores con nombre
| Mensaje | Qué pasó |
| IndexError | pediste un lugar que no existe |
| KeyError | esa clave no está |
| TypeError | mezclaste tipos |

Con 4 elementos, el último índice es 3. El error más común del mundo es pedir el 4.

## La trampa de la copia
`b = a` no copia la lista: son **dos nombres** para la misma. Si cambias `b`, cambia `a`. Para copiar: `b = a[:]`.

## Agenda del barrio
Crea un diccionario con cinco puestos o talleres cercanos. Cada uno, con otro diccionario: `"vende"`, `"horario"`, `"precio"`. Escribe tres preguntas que tu programa pueda contestar (“¿quién abre en domingo?”) y resuélvelas primero en papel. ¿Cuál habría sido más difícil con pura lista?
