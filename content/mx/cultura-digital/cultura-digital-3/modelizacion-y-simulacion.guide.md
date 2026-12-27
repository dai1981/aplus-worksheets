## Terremotos de mentira
El CENAPRED tiene una mesa que sacude edificios a escala para ver cómo fallan. En la computadora se pueden sacudir mil edificios en una noche sin romper un ladrillo. Eso es simular: **ensayar el futuro barato**.

## Un modelo miente a propósito
Un mapa del tamaño del país no serviría de nada. Un buen modelo **quita** lo que no importa para la pregunta. ¿Quieres saber cuándo se vacía una cisterna? Olvida el color de los mosaicos.

!pic mxd-modelo | Parámetros fijos, estado que cambia y una regla que se repite.

## La cisterna del edificio
Tiene 10 000 L. Cada día entran 1 500 y se gastan 2 300.

```py
agua = 10000
dia = 0
while agua > 0:
    agua = agua + 1500 - 2300
    dia = dia + 1
print("Se vacía el día", dia)
---
Se vacía el día 13
```

::: Compruébalo a mano
? ¿Por qué el día 13?
Cada día se pierden 800 L.
10 000 ÷ 800 = 12.5.
= El día 12 quedan 400 L y el 13 ya no alcanza.
:::

Cambia un parámetro: si el consumo baja a 1 900, ¿dura el doble? Se pierden 400 al día: 25 días. Sí, el doble.

## Un rumor en el plantel
```py
total, saben = 200, 2
for dia in range(1, 9):
    nuevos = 0.9 * saben * (total - saben) / total
    saben = saben + nuevos
    print(dia, round(saben))
---
1 4
2 7
3 13
4 24
5 44
6 75
7 117
8 160
```

Empieza lento, se dispara y se frena, porque cada vez queda menos gente que no sepa. La misma forma tienen una epidemia y la venta de un juguete de moda.

!fn 0 14 0 220 2 50 200/(1+99*0.5^x)@0:14 | La curva en S. La línea sube más rápido cuando la mitad ya lo sabe.

## Cuando interviene el azar
```py norun
import random
exitos = 0
for i in range(10000):
    if random.randint(1, 6) + random.randint(1, 6) == 7:
        exitos = exitos + 1
print(exitos / 10000)
```

Cada vez da algo distinto, cerca de 0.167, porque la probabilidad exacta es {6/36}. Una sola corrida es una **anécdota**; miles, una estimación.

## ¿Se le puede creer?
!flow paper=pregunta ; key=simplificar ; snail=simular ; magnet=comparar_con_datos | Si no coincide con la realidad, se corrige el modelo, no los datos.

Un modelo del clima se prueba “prediciendo” el pasado: se le dan datos de 1950 a 1990 y se ve si acierta de 1991 a hoy.

::: ¿Hasta dónde vale?
? Un modelo dice que una planta crece 2 cm por semana. ¿Medirá 104 cm en un año? ¿Y 10 m en 10 años?
52 × 2 = 104: quizá.
Ninguna planta de frijol crece siempre igual.
= El modelo solo sirve cerca de los datos con que se hizo.
:::

## Cuidado con la magia
- “Lo dijo la computadora.” Dijo lo que resulta de **tus** supuestos.
- “Más complicado es mejor.” A veces solo tiene más lugares donde equivocarse.
- No escribir las unidades: litros con metros cúbicos.

## Simula tu fila
Midan 10 minutos de la fila de la cooperativa: cuántos llegan y cuánto tarda cada quien. Con dados, simulen el receso con **una** ventanilla y con **dos**. Comparen el tiempo de espera. ¿Qué dejaron fuera del modelo? Redacten una recomendación para la dirección con su dato y su duda.
