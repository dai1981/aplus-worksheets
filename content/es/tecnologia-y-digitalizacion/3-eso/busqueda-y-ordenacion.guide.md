## Adivina el número

Pienso un número del 1 al 100 y solo contesto «más» o «menos». Si pruebas 1, 2, 3…, puedes necesitar cien intentos. Si dices **50**, descartas la mitad de golpe. Después 25 o 75, y así. En siete preguntas, como mucho, lo tienes.

La primera estrategia es la búsqueda secuencial. La segunda, la binaria.

## Siete, y no por casualidad

Cada pregunta deja la mitad de los candidatos:

!cells 100 50 25 12 6 3 1 noidx | Lo que queda, como mucho, después de cada intento.

| Elementos | Secuencial | Binaria |
| 100 | 100 | 7 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

Multiplicar la lista por mil solo añade diez preguntas. Pero hay un precio: la lista tiene que estar **ordenada**. En una baraja mezclada, mirar la carta del centro no te dice nada sobre las demás.

## El código, con sus tres variables

```py
def binaria(t, x):
    ini = 0
    fin = len(t) - 1
    while ini <= fin:
        c = (ini + fin) // 2
        if t[c] == x:
            return c
        if t[c] < x:
            ini = c + 1
        else:
            fin = c - 1
    return -1

t = [3, 8, 15, 21, 34, 40, 57, 63]
print(binaria(t, 40), binaria(t, 16))
---
5 -1
```

Dos detalles que se escapan: el centro ya comprobado se deja fuera con + 1 o − 1 (si no, el bucle puede no acabar), y el signo es <=, porque puede quedar un único elemento por mirar.

## Ordenar: tres maneras de colocar un mazo

Pon seis cartas en la mesa y prueba.

- **Burbuja**: recorres por parejas; si están al revés, las cambias. Tras una pasada, la mayor ha «flotado» hasta el final.
- **Selección**: buscas la menor de todas y la pones la primera. Luego, la menor del resto.
- **Inserción**: coges la siguiente y la metes en su sitio entre las que ya tienes ordenadas. Es lo que hace casi todo el mundo al jugar a las cartas.

::: Dos pasos de selección
? Aplica dos pasos de la ordenación por selección a [7, 4, 9, 2, 5].
La menor es 2: se cambia con el 7. Queda [2, 4, 9, 7, 5].
La menor del resto es 4 y ya está en su sitio.
= [2, 4, 9, 7, 5]
:::

## ¿Cuál es la mejor?

Con 10 datos, ninguna se nota. Con muchos, las tres se parecen: para una lista el doble de larga, hacen unas **cuatro veces** más comparaciones. Hay una diferencia curiosa: si la lista ya está casi ordenada, la inserción termina enseguida, y la selección trabaja lo mismo que siempre porque no se da cuenta.

En la vida real se llama a sorted(), que usa un método bastante más rápido.

```py
notas = [6.5, 9, 4, 7.25]
print(sorted(notas))
print(sorted(notas, reverse=True))
---
[4, 6.5, 7.25, 9]
[9, 7.25, 6.5, 4]
```

Entonces, ¿para qué aprenderlas? Porque enseñan a **contar pasos**, que es como se comparan los algoritmos.

## ¿Compensa ordenar antes de buscar?

Si vas a buscar **una** vez en una lista desordenada, no: ordénala y habrás gastado más de lo que ahorras. Si vas a buscar mil veces, sí. Un buscador de internet dedica días a preparar sus índices para contestarte en un instante.

## Torneo de cronómetros

Por parejas, con veinte fichas numeradas: uno ordena por selección y otro por inserción. Un tercero cuenta comparaciones, no segundos. Repetid empezando con las fichas casi ordenadas y al revés. Apuntad los seis resultados en una tabla y escribid una recomendación: «si los datos vienen…, usa…».
