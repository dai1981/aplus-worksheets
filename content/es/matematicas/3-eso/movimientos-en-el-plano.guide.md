## Vectores: ir de un sitio a otro
De A(8, −3) a B(11, −2): 3 a la derecha y 1 arriba. AB = (3, 1). Siempre **final menos inicial**. BA = (−3, −1), la vuelta.

Un vector tiene módulo (longitud), dirección y sentido. Módulo de (3, 1): √(9 + 1) = √10. Es Pitágoras otra vez.

Dos flechas dibujadas en sitios distintos pueden ser el **mismo** vector.

## Tres isometrías
| Movimiento | Datos | Puntos que no se mueven |
| traslación | un vector | ninguno |
| giro | centro y ángulo | el centro |
| simetría axial | un eje | todos los del eje |

La última cambia el **sentido**: tu mano derecha se convierte en izquierda. Traslaciones y giros, no.

!draw 340 170 ; - 170,10 170,160 R 3 ; c #2f7fc4 4 "M60 130L60 50L110 50" ; c #2f7fc4 4 "M60 90L95 90" ; c #2f8f57 4 "M280 130L280 50L230 50" ; c #2f8f57 4 "M280 90L245 90" ; t 185 25 "eje" 15 R ; t 60 152 "F" 15 B ; t 280 152 "F′" 15 G | En una simetría la F queda al revés. Ningún giro la devuelve a su sitio.

## Con coordenadas
::: Un triángulo
? A(1, 2), B(4, 2), C(1, 6). Giro de 90° antihorario alrededor del origen.
(x, y) → (−y, x)
A′(−2, 1), B′(−2, 4), C′(−6, 1)
AB medía 3; A′B′ mide 3.
= Un triángulo igual, girado
:::

Si dudas de la regla, gira solo (1, 0). Tiene que ir a (0, 1). Y (0, 1) va a (−1, 0).

## Uno detrás de otro
- Dos traslaciones: se suman los vectores.
- Dos giros con el mismo centro: se suman los ángulos.
- Dos simetrías de ejes **paralelos** separados d: una traslación de 2d.
- Dos simetrías de ejes que se **cortan** con ángulo α: un giro de 2α.

Ponte entre dos espejos y mira tus imágenes: las que están del derecho y las que están del revés se alternan.

## La Alhambra
En la Alhambra de Granada, los artesanos nazaríes cubrieron paredes con mosaicos que se repiten sin fin. En matemáticas hay exactamente **17** maneras de combinar traslaciones, giros, simetrías y deslizamientos para llenar un plano. Se estudia cuántas de ellas aparecen allí: se han señalado prácticamente todas. El dibujante Escher la visitó y volvió transformado.

!pic es_azulejos | Las piezas básicas de un mosaico.

## Reconocer un movimiento
Te dan una figura y su imagen. Sigue este orden:

1. ¿Está del revés? → hay una simetría.
2. ¿Conserva la orientación y las flechas son paralelas? → traslación.
3. ¿Conserva la orientación, pero ha girado? → giro. El centro está donde se cortan las **mediatrices** de AA′ y BB′.

## El hueso nazarí
Parte de un cuadrado. Recorta dos trapecios de los lados izquierdo y derecho y pégalos en los de arriba y abajo. Sale el famoso «hueso». Calca veinte, píntalos y rellena una página. Localiza en tu mosaico un centro de giro de 90° y dos ejes de simetría.
