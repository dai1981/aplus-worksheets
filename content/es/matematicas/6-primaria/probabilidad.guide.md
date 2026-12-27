## Medir lo que no se sabe
Laplace: casos favorables entre casos posibles, **si todos son igual de probables**. En una bolsa con 5 bolas verdes y 6 rojas, P(verde) = {5/11}.

Fíjate en el 11. El error más común es escribir {5/6}: verdes entre rojas. Abajo van **todas**, también las que quieres.

## De fracción a porcentaje
{3/10} = 0,3 = 30 %. {5/11} = 0,4545…, un 45 % aproximadamente.

¿Para qué cambiar? Para **comparar**. ¿Qué bolsa es mejor, {5/11} o {4/9}? 0,455 y 0,444: la primera, por muy poco.

## Contar con orden
Vega tiene 3 camisetas y 4 pantalones: 3 × 4 = 12 conjuntos. Si además elige entre 2 pares de zapatos, 24. Se **multiplica** porque cada elección se combina con todas las demás.

::: Contraseñas
? ¿Cuántos códigos de tres cifras hay, si se pueden repetir?
10 opciones para la primera, 10 para la segunda, 10 para la tercera.
10 × 10 × 10 = 1000
¿Y sin repetir? 10 × 9 × 8 = 720
= 1000 y 720
:::

Un ordenador prueba mil códigos en un instante. Con ocho letras y números hay billones. Ahora entiendes por qué piden contraseñas largas.

## Dos dados
Hay 6 × 6 = 36 resultados.

| Suma | 2 | 3 | 4 | 5 | 6 | 7 |
| Casos | 1 | 2 | 3 | 4 | 5 | 6 |

Después baja: 8 tiene 5, 9 tiene 4… hasta el 12, con 1. P(suma 7) = {6/36} = {1/6}. P(suma 12) = {1/36}. «Entre 2 y 12 hay 11 resultados, así que {1/11}» es **falso**: no son igual de probables.

## Sin devolver la bola
En la bolsa hay 3 rojas y 2 azules. Saco una roja y **no la devuelvo**. Ahora quedan 2 rojas de 4: la probabilidad de roja ha pasado de {3/5} a {1/2}. Lo que ocurre primero cambia lo segundo. Con monedas y dados eso no pasa.

## Teoría y experimento
Lanzas una chincheta 20 veces y cae de punta 11. La **frecuencia relativa** es {11/20} = 0,55. ¿Esa es la probabilidad? Es una primera estimación. Con 200 lanzamientos te fiarás más.

!trend 0.3 0.1 0.7 10:0.7 50:0.58 100:0.54 500:0.49 1000:0.505 | Frecuencia de caras según los lanzamientos (datos de ejemplo). Se va acercando a 0,5.

## ¿Es justo?
Dos amigos tiran dos dados. Ana gana si el **producto** es par y Leo si es impar. Parece igualado. Cuenta: el producto solo es impar si los dos dados lo son, 3 × 3 = 9 casos de 36. Leo gana {1/4} de las veces. ¿Cómo repartirías los puntos para que fuera justo?

## Simular
En una hoja de cálculo, la función `ALEATORIO.ENTRE(1;6)` tira un dado. Copia la fórmula en 1000 celdas y cuenta los seises. Pulsa recalcular varias veces. ¿Entre qué valores se mueve? Acabas de hacer en un segundo lo que a mano llevaría una tarde.
