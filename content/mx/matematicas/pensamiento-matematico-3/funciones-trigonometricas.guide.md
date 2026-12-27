## De la rueda a la onda
Súbete a una rueda de la fortuna y anota tu altura cada segundo. Al pasarla a una gráfica aparece una **onda**. Seno y coseno no nacieron de ondas sino de triángulos, pero al dar vueltas y vueltas se volvieron el lenguaje de todo lo que se repite.

!fn 0 2*pi -1.5 1.5 pi/2 0.5 sin(x) cos(x) | Seno (verde) y coseno (naranja): la misma onda corrida un cuarto de vuelta

En la circunferencia de radio 1, un punto que ha girado un ángulo x está en (cos x, sen x). Coseno: qué tan a la derecha. Seno: qué tan arriba.

## ¿Por qué radianes?
Un radián es el ángulo cuyo arco mide lo mismo que el radio. La vuelta completa: 2π ≈ 6.28 radios. 180° = π. Un radián es cerca de 57.3°. El grado es un invento (360 partes); el radián viene de la propia circunferencia, y solo con él la derivada de sen x es cos x.

| Grados | 30 | 45 | 60 | 90 | 180 |
| Radianes | {π//6} | {π//4} | {π//3} | {π//2} | π |

## Cuatro perillas
y = A sen(B(x − C)) + D

- **A** amplitud: del centro a la cima.
- **B**: cuántas ondas caben en 2π. Periodo {2π//B}: B grande, onda apretada.
- **C**: corrimiento a la derecha.
- **D**: la línea central.

Desde los datos: D = (máx + mín) ÷ 2; A = (máx − mín) ÷ 2; B = 2π ÷ periodo.

::: La rueda
? Diámetro 40 m, el centro a 22 m, una vuelta en 8 min, subes desde abajo. Altura h(t).
D = 22, A = 20, B = {2π//8} = {π//4}.
Empieza en el mínimo: usa −cos.
h(t) = 22 − 20 cos({π//4}t).
= A los 2 min: 22 m; a los 4 min: 42 m
:::

Escoge seno si empieza en el centro, coseno si empieza en un extremo. Te ahorras C.

## Horas de luz
En la Ciudad de México el día más largo dura alrededor de 13.3 h y el más corto, unas 11. D ≈ 12.15, A ≈ 1.15, periodo 365. En Tijuana, más al norte, la amplitud es mayor. En el ecuador, casi cero. La latitud se lee en **A**.

## Mareas, sonido, corazón
- La marea sube y baja aproximadamente cada 12.4 horas.
- La nota *la* que se usa para afinar: 440 ciclos por segundo; periodo {1/440} s.
- Frecuencia y periodo son recíprocos.
- La luz de casa en México alterna 60 veces por segundo.

## Los signos por cuadrante
Seno positivo arriba; coseno positivo a la derecha. No memorices tablas: imagina el punto en la rueda. sen 150° = sen 30°, porque están a la misma altura. cos 150° = −cos 30°.

Y como el punto está en el círculo de radio 1, siempre sen²x + cos²x = 1: Pitágoras otra vez.

## Tangente
{sen x//cos x}: la pendiente del radio. Cuando cos x = 0 se dispara: asíntotas en {π//2}, {3π//2}… Su periodo es π, no 2π.

## Alertas
- Modo de la calculadora: sen 30 da 0.5 en grados y −0.988 en radianes.
- sen(2x) no es 2 sen x.
- El periodo de sen(3x) no es 3.

## Péndulo con arena
Cuelguen una botella con un agujerito y arena; déjenla oscilar mientras jalan una cartulina a velocidad constante. Se dibuja una sinusoide. Midan amplitud y periodo en centímetros, conviertan a segundos y escriban la función. O usen datos de amanecer y ocaso de su ciudad, uno por mes: calculen horas de luz, ajusten A, B, C y D, y predigan el día de su cumpleaños. Verifiquen.
