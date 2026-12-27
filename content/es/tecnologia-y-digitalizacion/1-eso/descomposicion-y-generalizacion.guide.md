## ¿Por dónde empiezo?

«Organiza el mercadillo solidario del instituto.» Dicho así, asusta. Pero nadie organiza un mercadillo: se reservan mesas, se piden objetos, se ponen precios, se hace el cartel, se cuenta la recaudación. Eso sí sabes hacerlo.

**Descomponer** es convertir una pregunta que da miedo en varias que no lo dan.

!tree Mercadillo(Puestos(Mesas,Turnos),Objetos(Pedir,Precios),Dinero(Cambio,Total)) | Las hojas del árbol son tareas pequeñas: cada una cabe en la cabeza de una persona.

¿Cuándo se deja de dividir? Cuando ya sabrías explicar la tarea en dos frases.

## Ver el molde

Una clase escribió tres programas para sus carteles:

- área del cartel de 60 por 40
- área del cartel de 70 por 50
- área del cartel de 30 por 21

Son el **mismo** programa con números distintos. **Generalizar** es quedarse con lo que se repite y dejar un hueco donde algo cambia. Ese hueco se llama parámetro.

```py
def area(base, altura):
    return base * altura

print(area(60, 40))
print(area(30, 21))
---
2400
630
```

Con los tres programas, corregir un error costaba tres arreglos. Con la función, uno.

## Subraya con dos colores

Truco para encontrar los parámetros: escribe dos casos resueltos, uno debajo del otro. Con un color marca lo que es igual; con otro, lo que cambia.

> Bus a Teruel: 420 € entre 35 alumnos /
> Bus a Cuenca: 360 € entre 30 alumnos

Cambian el precio y los alumnos. No cambia que se divide. Así que la función necesita dos parámetros y una división.

::: Precio por persona
? Escribe una función que valga para cualquier excursión y calcula las dos.
def precio(total, alumnos): devuelve total / alumnos
precio(420, 35) da 12 y precio(360, 30) también da 12.
= 12 € por persona en los dos casos
:::

## Descomponer un programa

Queremos saber si un número de cuatro cifras es capicúa, como 2552. ¿Muy difícil? Partámoslo.

!flow separar las cifras ; comparar la 1.ª con la 4.ª ; comparar la 2.ª con la 3.ª | Tres problemas de un minuto.

```py
n = 2552
a = n // 1000
b = n // 100 % 10
c = n // 10 % 10
d = n % 10
print(a, b, c, d)
print(a == d and b == c)
---
2 5 5 2
True
```

El programa muestra las cifras antes de compararlas. Así se comprueba cada parte por separado: si la primera línea sale mal, no hace falta mirar la segunda.

## Quitar lo que sobra

Para calcular el precio del autobús no importa su color ni la música que lleva. Dejar fuera los detalles se llama **abstracción**. El plano del metro de Madrid no enseña las calles ni las distancias reales, y por eso se entiende tan bien.

## Dos errores de principiante

- **Dividir por dividir.** Si una parte necesita saberlo todo de las demás, el corte está mal hecho.
- **Generalizar demasiado pronto.** Resuelve primero un caso concreto a mano. El molde se ve mejor cuando ya tienes una pieza.

## Reto de una semana

Elige algo que hagas a menudo y te cueste empezar: ordenar la habitación, preparar un examen, montar un vídeo. Dibuja su árbol. Después busca una tarea que se repita en dos árboles distintos, el tuyo y el de un compañero. Esa tarea común merece su propia «función»: escribid sus pasos una sola vez y compartidla.
