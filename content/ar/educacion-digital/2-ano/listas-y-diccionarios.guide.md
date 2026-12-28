## La planilla del torneo
Seis fechas del torneo barrial y los goles a favor de tu equipo: 2, 0, 3, 1, 1, 4. ¿Hacen falta seis variables? ¿Y si el torneo tiene 30 fechas? Una **lista** es una sola caja con casilleros numerados.

!cells 2 0 3* 1 1 4 | `goles[2]` es el gol de la **tercera** fecha: se cuenta desde cero.

```py
goles = [2, 0, 3, 1, 1, 4]
print(goles[2], goles[-1], len(goles), sum(goles))
---
3 4 6 11
```

El índice −1 es el último, sin importar el largo. Sirve para «la fecha más reciente».

## Recorrer: valores o posiciones
```py
goles = [2, 0, 3, 1, 1, 4]
for i in range(len(goles)):
    if goles[i] == 0:
        print("no convirtió en la fecha", i + 1)
---
no convirtió en la fecha 2
```

Si solo te importa el **valor**, `for g in goles`. Si necesitás saber **dónde** está, recorré los índices. El `+ 1` es para las personas, que cuentan desde uno.

## Buscar el máximo sin usar max
```py
goles = [2, 0, 3, 1, 1, 4]
mejor = goles[0]
for g in goles:
    if g > mejor:
        mejor = g
print(mejor)
---
4
```

¿Por qué empezar con `goles[0]` y no con 0? Probá con temperaturas de Ushuaia en julio: `[-3, -5, -1]`. Empezando en 0, el programa diría que el máximo fue 0, un valor que ni siquiera está en la lista.

## Cuando el número no alcanza
¿Quién hizo los goles? «El jugador 4» no dice nada. En un **diccionario** la etiqueta la elegís vos.

```py
goleadoras = {"Malena": 5, "Abril": 3, "Juana": 3}
goleadoras["Abril"] = goleadoras["Abril"] + 1
goleadoras["Sol"] = 1
for nombre in goleadoras:
    print(nombre, goleadoras[nombre])
---
Malena 5
Abril 4
Juana 3
Sol 1
```

La misma línea sirve para **agregar** y para **cambiar**: si la clave existe, reemplaza; si no, crea.

## ¿Cuál elijo?
| Pregunta | Estructura |
| ¿qué pasó tercero? | lista |
| ¿cuánto hizo Juana? | diccionario |
| ¿en qué orden llegaron? | lista |
| ¿qué capital tiene Formosa? | diccionario |

Y se combinan. Una lista de diccionarios es una tabla:

```py
partidos = [{"rival": "El Fortín", "gf": 2, "gc": 2}, {"rival": "La Loma", "gf": 0, "gc": 1}, {"rival": "Sur", "gf": 3, "gc": 1}]
puntos = 0
for p in partidos:
    if p["gf"] > p["gc"]:
        puntos = puntos + 3
    elif p["gf"] == p["gc"]:
        puntos = puntos + 1
print(puntos)
---
4
```

## Borrar mientras se recorre: mala idea
Si sacás elementos de una lista en la mitad de un `for`, los demás se corren y el bucle se saltea uno. Armá una lista **nueva** con lo que querés conservar.

## Mensajes que vas a ver
- `IndexError`: pediste el casillero 6 de una lista de 6. Los índices llegan a 5.
- `KeyError`: esa clave no está. Cuidado: `"juana"` y `"Juana"` son distintas.

## Tabla de posiciones
Elegí un torneo real o inventado con cuatro equipos y seis partidos. Guardá los partidos en una lista de diccionarios. Escribí en papel el algoritmo que arma otro diccionario `{equipo: puntos}`. ¿Cómo desempatarías? ¿Qué dato nuevo necesitás guardar?
