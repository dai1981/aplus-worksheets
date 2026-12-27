## Taquillas o buzones

En un pasillo hay taquillas numeradas: la 0, la 1, la 2… Para encontrar algo necesitas el **número**. En el portal de tu casa hay buzones con nombre: para encontrar una carta necesitas el **apellido**.

Una lista es el pasillo. Un diccionario es el portal.

## La lista: importa el orden

!cells pan leche huevos arroz | compra = ["pan", "leche", "huevos", "arroz"]

- compra[0] es "pan". Se empieza a contar en cero.
- compra[-1] es "arroz". El signo menos cuenta desde el final.
- compra[4] da error: hay cuatro elementos y el último índice es 3.

Regla que nunca falla: el último índice es la **longitud menos 1**.

## Lo que se le puede hacer a una lista

```py
compra = ["pan", "leche"]
compra.append("arroz")
compra.insert(1, "miel")
compra.remove("leche")
print(compra, len(compra))
---
['pan', 'miel', 'arroz'] 3
```

Sigue los cambios con el dedo. append añade al final. insert coloca en un sitio y empuja a los que hay detrás. remove quita el primero que encuentra con ese valor.

## Recorrerla sin contar

Para pasar por todos los elementos no hace falta saber cuántos hay.

```py
minutos = [35, 50, 20, 45]
total = 0
for m in minutos:
    total = total + m
print(total, total / len(minutos))
---
150 37.5
```

La variable m se convierte por turnos en 35, 50, 20 y 45. La suma parte de 0 y va creciendo. Este esquema, un **acumulador**, sirve para casi todo: sumar, contar, buscar el mayor.

## El diccionario: importa el nombre

```py
precio = {"bocadillo": 2.5, "zumo": 1.2}
precio["fruta"] = 0.8
precio["zumo"] = 1.4
print(precio["zumo"], len(precio))
print("tarta" in precio)
---
1.4 3
False
```

La misma instrucción hace dos cosas distintas. Si la clave no existe, la **crea**; si ya existe, la **cambia**. Por eso no puede haber dos claves iguales: el segundo "zumo" borra el precio del primero.

Pedir precio["tarta"] pararía el programa. Pregunta antes con in.

## Contar votos: el diccionario luce

```py
votos = ["mar", "monte", "mar", "museo", "mar"]
cuenta = {}
for v in votos:
    if v in cuenta:
        cuenta[v] = cuenta[v] + 1
    else:
        cuenta[v] = 1
print(cuenta)
---
{'mar': 3, 'monte': 1, 'museo': 1}
```

La primera vez que aparece un destino se estrena con 1. Las siguientes, suma. Nadie ha tenido que decir de antemano qué opciones había.

::: Una ficha por alumno
? Una clase tiene 28 alumnos y de cada uno se guarda nombre, edad y curso. ¿Qué estructura conviene?
Cada alumno es una ficha con campos: un diccionario.
Los 28 van uno detrás de otro: una lista.
= Una lista de 28 diccionarios
:::

## Cómo elegir en cinco segundos

| Si preguntas… | Usa |
| ¿cuál va primero?, ¿cuántos hay? | lista |
| ¿cuánto cuesta el zumo? | diccionario |
| ¿quién tiene más de 13 años? | lista de diccionarios |

## Proyecto: el álbum de cromos

Haz un diccionario con los cromos que tienes repetidos y cuántos de cada uno. Escribe un programa que recorra el álbum y diga cuáles puedes cambiar. Después intercambia tu diccionario con el de un compañero y busca, con in, los cromos que te interesan. ¿Quién sale ganando?
