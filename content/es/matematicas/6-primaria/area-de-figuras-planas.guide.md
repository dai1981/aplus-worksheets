## Tres figuras nuevas, ninguna fórmula nueva
Sabes el área del rectángulo y del triángulo. El resto se deduce.

**Rombo.** Enciérralo en un rectángulo con sus dos diagonales como lados. El rombo ocupa justo la mitad: D × d : 2.

!draw 300 150 ; r 60 20 180 110 #ffffff ; ~ 60,20 240,20 G 2 ; ~ 240,20 240,130 G 2 ; ~ 240,130 60,130 G 2 ; ~ 60,130 60,20 G 2 ; c #2f7fc4 4 "M150 20L240 75L150 130L60 75Z" ; ~ 60,75 240,75 R 2 ; ~ 150,20 150,130 R 2 ; t 195 68 "D" 16 R ; t 162 110 "d" 16 R | El rectángulo mide D por d. Las cuatro esquinas de fuera, juntas, son otro rombo.

**Trapecio.** Pon otro igual al revés, pegado. Sale un romboide de base B + b. Así que (B + b) × h : 2.

**Polígono regular.** Córtalo en triángulos desde el centro. Todos tienen la misma altura, el apotema. Las bases juntas son el perímetro: P × a : 2.

## Calcular
::: Un hexágono regular
? Lado de 6 cm y apotema de 5,2 cm.
Perímetro: 6 × 6 = 36
36 × 5,2 = 187,2
187,2 : 2 = 93,6
= 93,6 cm²
:::

Compruébalo de otra forma: seis triángulos de 6 × 5,2 : 2 = 15,6. Y 15,6 × 6 = 93,6. ¡Cuadra!

## Medias que ayudan
En el trapecio, (B + b) : 2 es la **media** de las dos bases. Área = base media × altura. Con B = 12, b = 8 y h = 5: 10 × 5 = 50. De cabeza.

## Descomponer sin repetir
Cualquier terreno raro se puede partir en triángulos. Es lo que hacían los topógrafos: medían tres lados o una base y una altura, y sumaban.

- Suma si las piezas **no se pisan**.
- Resta si hay un hueco.

Un marco de 30 × 20 con una foto de 24 × 14: 600 − 336 = 264 cm² de marco.

## ¿Qué pasa si…?
| Cambio en un triángulo | El área… |
| base doble | se dobla |
| base doble y altura mitad | no cambia |
| base y altura dobles | se multiplica por 4 |

Contesta antes de hacer cuentas. Después inventa un ejemplo con números para convencer a alguien.

## Errores con diploma
- Olvidar el «: 2» en triángulo, rombo y trapecio. Haz el dibujo: ¿ves la mitad?
- Usar el lado del rombo en lugar de las diagonales.
- Confundir **apotema** y radio.
- Mezclar cm y m en la misma cuenta.

## Pick: contar puntos
En papel punteado, dibuja un polígono con los vértices en los puntos. Cuenta los puntos de dentro (I) y los del borde (B). El área es I + B : 2 − 1. Un cuadrado de 2 × 2 tiene 1 dentro y 8 en el borde: 1 + 4 − 1 = 4. ¡Correcto! Pruébalo con una figura con pico.
