## La rampa reglamentaria
Una rampa para silla de ruedas sube 40 cm. Si su pendiente máxima es del 8 %, tiene que medir al menos 5 m en horizontal. ¿Qué ángulo forma con el piso? tg α = 0,08, α ≈ **4,6°**. La trigonometría une dos lenguajes: el de las longitudes y el de los ángulos.

## Por qué funcionan las razones
Todos los triángulos rectángulos con un ángulo de 35° son *semejantes*. Entonces, opuesto sobre hipotenusa da lo mismo en todos, sea el triángulo de un cuaderno o el de una montaña. A ese número fijo le decimos sen 35°.

!draw 320 160 ; p L 50,130 270,130 270,30 ; r 256 116 14 14 W ; c R 3 "M95 130A45 45 0 0 0 91 111" ; t 112 120 "α" 16 R ; t 160 150 "adyacente" 13 K ; t 292 84 "op." 13 K ; t 124 66 "hipotenusa" 13 K | Los nombres dependen del ángulo elegido

| Razón | Cociente |
| sen α | opuesto : hipotenusa |
| cos α | adyacente : hipotenusa |
| tg α | opuesto : adyacente |

Si cambiás de ángulo, opuesto y adyacente **se intercambian**. La hipotenusa, no.

## Resolver un problema
::: El barrilete
? Con 60 m de hilo tirante, el barrilete se ve a 52° del suelo. ¿Altura?
Tengo la hipotenusa, busco el opuesto: seno.
h = 60 · sen 52° ≈ 60 · 0,788
= 47,3 m
:::

Elegí la razón por *lo que tenés y lo que buscás*. Si después de todo la altura te da mayor que el hilo, algo se invirtió.

¿Buscás el ángulo? Usá la inversa: tg⁻¹, que no es 1 : tg. <!--wrong--> Y asegurate de que la calculadora esté en **DEG**.

## Valores exactos
| | 30° | 45° | 60° |
| sen | {1/2} | {√2//2} | {√3//2} |
| cos | {√3//2} | {√2//2} | {1/2} |
| tg | {√3//3} | 1 | √3 |

Salen de medio triángulo equilátero y de medio cuadrado. Dibujalos y deducilos: es más seguro que memorizar.

## Relaciones que no fallan
sen²α + cos²α = 1 es Pitágoras con hipotenusa 1. Si sen α = 0,6 en el primer cuadrante, cos α = √(1 − 0,36) = 0,8 y tg α = 0,75.

En el segundo cuadrante, el mismo seno daría cos α = −0,8. **El signo lo decide el cuadrante.**

## La vuelta completa
En la circunferencia de radio 1, un punto tiene coordenadas (cos α; sen α). Así tienen sentido sen 150° = {1/2} y cos 180° = −1.

**Radianes:** 180° = π rad. 60° = {π//3}. Un radián, unos 57,3°.

## Triángulos no rectángulos
Seno: {a//sen A} = {b//sen B}. Coseno: a² = b² + c² − 2bc · cos A. La segunda es Pitágoras con una corrección: si A = 90°, el coseno vale 0 y la corrección desaparece.

## Clinómetro
Pegá un transportador a un sorbete y colgá del centro un hilo con una tuerca. Mirá por el sorbete la punta de un árbol. El hilo marca el complemento del ángulo de elevación. Medí la distancia al tronco, sumá la altura de tus ojos y calculá. Repetí desde dos distancias. Un error de 1°, ¿cuántos centímetros cambia a 10 m? ¿Y a 50?
