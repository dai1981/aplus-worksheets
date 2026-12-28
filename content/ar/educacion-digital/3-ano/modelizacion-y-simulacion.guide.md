## Embotellamiento sin choque
Domingo a la tarde, todos vuelven de la costa por la Ruta 2. De pronto se frena. Media hora después, el tránsito se libera y… no había nada. Ni choque ni obra. Se puede entender con un modelo que entra en una hoja cuadriculada: cada auto avanza si tiene lugar y, a veces, **alguien frena sin motivo**.

## Un modelo miente a propósito
Deja afuera casi todo: colores, música, marcas. Se queda con lo que importa para **una pregunta**. Un mapa que mostrara todo tendría el tamaño del país.

!pic ard-modelo | Parámetros fijos, un estado que cambia, una regla que se repite y una comparación con la realidad.

| | Ruta | Dengue |
| estado | posición de los autos | cuántos enfermos |
| parámetros | velocidad máxima | contagio por día |
| paso | un segundo | un día |

## Escribir la regla
Un dique tiene 60 hm³. Por semana entran 3 y salen 5.

```py
agua = 60
semana = 0
while agua > 45:
    agua = agua + 3 - 5
    semana = semana + 1
print("alerta en la semana", semana, "con", agua)
---
alerta en la semana 8 con 44
```

¿Y si llueve menos? Se cambia **un número** y se vuelve a correr. Eso es más barato que secar un dique de verdad.

## Crecer por proporción
::: Peces en una laguna
? Hay 200 pejerreyes. Cada año la población crece 30 % y se pescan 50. ¿Cuántos hay a los dos años?
Año 1: 200 · 1,3 − 50 = 210.
Año 2: 210 · 1,3 − 50 = 223.
= 223. Con 70 pescados por año, en cambio: 190 y 177. Entre 60 y 70 está la diferencia entre pescar siempre y quedarse sin peces.
:::

¿Cuál es el límite justo? El 30 % de 200 es 60. Con 60, la población queda quieta.

## Cuando interviene el azar
Un modelo **estocástico** tira dados. Una sola corrida no dice nada; mil corridas dibujan un patrón.

```py
import random
random.seed(7)
def dias_hasta_seis():
    n = 1
    while random.randint(1, 6) != 6:
        n = n + 1
    return n

total = sum(dias_hasta_seis() for i in range(20000))
print(round(total / 20000))
---
6
```

En promedio hacen falta 6 tiradas para sacar un seis. La `seed` hace que el azar se pueda **repetir**: sin eso, nadie puede revisar tu resultado.

## Validar, no enamorarse
Probá el modelo con el pasado: si con los datos de 2019 no llega a algo parecido a lo de 2020, no lo uses para 2030.

El pronóstico del tiempo corre el modelo muchas veces con pequeños cambios. Si casi todas dan lluvia, dice 90 %. Más allá de unos diez días, las corridas se abren como un abanico: no es que el servicio sea malo, es que la atmósfera **es así**.

## Preguntas que un modelo no contesta
¿Qué hacer? Un modelo puede decir que cerrar escuelas baja los contagios en tanto. Si vale la pena, lo decide la sociedad.

## Errores que no parecen errores
- Un paso de tiempo demasiado grande: el auto «atraviesa» al de adelante.
- Olvidar un límite: la población de peces no crece hasta el infinito.
- Ajustar los parámetros hasta que dé lo que uno quería.

## La ruta de papel
Tira cuadriculada de 30 lugares en círculo, 10 fichas. En cada turno, cada ficha avanza hasta 3 lugares sin pisar a la de adelante; con un dado, si sale 1, avanza uno menos. Jueguen 20 turnos y anoten dónde está el grupo apretado. ¿Hacia dónde se mueve el embotellamiento: igual que los autos o **al revés**?
