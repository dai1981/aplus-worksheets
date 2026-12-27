## Un piso sin cortar mosaicos
Un salón mide 7.20 m por 5.40 m. Quieres losetas cuadradas, enteras y lo más grandes posible. En centímetros: 720 y 540. El lado debe dividir a los dos: MCD = 180 cm. Losetas de 1.80 m no se venden. ¿Qué otras sirven? **Cualquier divisor de 180**: 60, 45, 30, 20… Con 60 cm: 12 × 9 = 108 losetas.

Esa es la utilidad completa del MCD: no solo el mayor, sino *todos* los divisores comunes, que son los divisores de él.

## Euclides y las tijeras
Dibuja un rectángulo de 48 por 18. Recorta el cuadrado más grande posible, y repite con lo que sobra.

!draw 330 140 ; r 20 20 108 108 G ; r 128 20 108 108 G ; r 236 20 72 72 O ; r 236 92 36 36 Y ; r 272 92 36 36 Y ; t 74 80 "18" 16 W ; t 182 80 "18" 16 W ; t 272 62 "12" 16 W ; t 254 115 "6" 13 K ; t 290 115 "6" 13 K | 48 × 18: dos cuadrados de 18, uno de 12 y dos de 6

El último cuadrado mide 6: es el MCD. Con números:
- 48 = 18 × 2 + 12
- 18 = 12 × 1 + 6
- 12 = 6 × 2 + 0

El último residuo distinto de 0. Funciona porque todo divisor común de 48 y 18 divide también a lo que sobra.

## ¿Por qué usarlo si ya sé factorizar?
Con 3 551 y 2 613, factorizar es una pesadilla. Euclides termina en pocos renglones. Es uno de los algoritmos más antiguos que siguen trabajando, ahora dentro de las computadoras.

::: Volver a coincidir
? Tres semáforos cambian cada 40, 60 y 90 segundos. Cambiaron juntos a las 8:00:00. ¿Cuándo otra vez?
40 = 2³ × 5; 60 = 2² × 3 × 5; 90 = 2 × 3² × 5.
mcm = 2³ × 3² × 5 = 360 segundos.
= A las 8:06:00
:::

## Pistas para distinguir
| El enunciado… | Busca |
| corta, reparte, agrupa; quiere el mayor tamaño | MCD |
| repite, coincide, completa; quiere el menor total | mcm |

Comprobación rápida: el MCD nunca supera al **menor** de los datos; el mcm nunca es menor que el **mayor**.

## La igualdad y su límite
MCD × mcm = a × b vale para **dos** números. Con tres falla: 2, 4 y 6 → MCD 2, mcm 12, producto 24; pero 2 × 4 × 6 = 48.

## Con residuo
“En filas de 6, sobra 1; en filas de 8, sobra 1; son más de 30 y menos de 60”. Quita el que sobra: múltiplo de 24. 24 o 48. Con el 1: 49.

## Engranes y calendarios
Una rueda de 12 dientes mueve a otra de 18. Vuelven a la posición inicial tras mcm = 36 dientes: 3 vueltas de la chica y 2 de la grande. En Mesoamérica convivían una cuenta de 260 días y otra de 365. MCD 5; mcm = 260 × 365 ÷ 5 = 18 980 días: **52 años**. Por eso cada 52 años se celebraba el cierre de un ciclo.

## El piso de tu salón
Midan en centímetros un salón, patio o pasillo. Redondeen a múltiplos de 5. Calculen el MCD con Euclides, hagan la lista de losetas posibles, elijan tamaños que existan en tiendas y presupuesten dos opciones (número de piezas y costo). Añadan 5 % por roturas. ¿Cambia la decisión? Dibujen el algoritmo de los cuadrados para su rectángulo.
