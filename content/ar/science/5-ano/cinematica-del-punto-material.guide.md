## El penal de afuera del área
Una pelota sale del botín a 25 m/s con 20° y la barrera está a 9,15 m. ¿Pasa por arriba? Para responder no hace falta seguir la curva entera: alcanza con mirar **dos movimientos simples a la vez** que no se enteran uno del otro.

## Separar en ejes
| Eje | Movimiento | Ecuaciones |
| x | uniforme | x = v₀ · cos α · t |
| y | acelerado | y = y₀ + v₀ · sen α · t − ½ · g · t² |

El tiempo **t** es el mismo en los dos: es el puente.

::: La barrera
? v₀ = 25 m/s, α = 20°, g = 9,8. Barrera a 9,15 m y 1,85 m de alto. (sen 20° = 0,342; cos 20° = 0,940)
vₓ = 23,5 m/s; v_y = 8,55 m/s.
t = 9,15 : 23,5 = 0,389 s.
y = 8,55 · 0,389 − 4,9 · 0,389² = 3,33 − 0,74 = 2,59 m.
= Pasa, con 74 cm de sobra. ¿Y baja antes del arco, a 20 m? Seguí la cuenta con x = 20.
:::

## Bala disparada, bala soltada
Una sale horizontal a 400 m/s; otra se deja caer desde la misma altura en ese instante. Tocan el suelo **juntas** (sin aire y en terreno plano). El movimiento horizontal no «sostiene».

## La parábola y sus números
!fn 0 45 0 22 10 5 x-0.0245*x^2@0:40.8 0.5774*x-0.01633*x^2@0:35.3 1.7321*x-0.0490*x^2@0:35.3 | Misma rapidez, 20 m/s. Verde, 45°; naranja, 30°; azul, 60°. Las dos últimas caen en el mismo lugar.

Alcance: v₀² · sen 2α : g. Ángulos **complementarios** (30 y 60) dan igual alcance, porque sen 60° = sen 120°.

45° es óptimo solo si sale y llega a la **misma altura** y sin aire. En bala, que sale desde 2 m, conviene cerca de 42°. En un tiro de tres, alrededor de 50° para que entre bien.

## Arriba no es «velocidad cero»
En el punto más alto v_y = 0, vₓ sigue igual y a = −g. La rapidez es **mínima**, no nula.

## Circular: ángulo primero
| Magnitud | Símbolo | Relación |
| velocidad angular | ω (rad/s) | 2π : T |
| rapidez | v | ω · r |
| aceleración centrípeta | aₙ | v² : r = ω² · r |
| aceleración tangencial | aₜ | cambio de rapidez : tiempo |

::: Un satélite argentino
? ARSAT-1 está a 42.200 km del centro de la Tierra y da una vuelta en 24 h. ¿Rapidez y aceleración?
T = 86400 s. ω = 6,283 : 86400 = 7,27 · 10⁻⁵ rad/s.
v = ω · r ≈ 3070 m/s.
= 3,07 km/s; aₙ = v² : r ≈ 0,22 m/s². Como gira junto con el planeta, la antena de tu casa no tiene que moverse.
:::

## Movimiento relativo
Un bote apunta derecho a la otra orilla del Paraná a 4 m/s; la corriente va a 3 m/s. Respecto de la costa: 5 m/s, en diagonal. El **tiempo** de cruce no depende de la corriente: 800 m : 4 = 200 s. La corriente lo corre 600 m.

¿Y si quiere llegar justo enfrente? Tiene que apuntar río arriba, y va a tardar más.

## Con derivadas (si ya las viste)
v = dx : dt, a = dv : dt. Si x = 2 + 3t − 4t², entonces v = 3 − 8t y a = −8. El signo de v dice el sentido; a y v de signos opuestos, frena.

## Chequeos
- ¿Las componentes con coseno y seno en su lugar? Coseno va con el eje que **forma** el ángulo.
- ¿Calculadora en grados?
- Al resolver la cuadrática salen dos t: descartá el negativo.

## Videoanálisis
Programa libre **Tracker**: filmá un tiro libre de básquet de costado, con una referencia de 1 m. Marcá la pelota cada cuadro. x(t) debería dar una recta; y(t), una parábola con a ≈ −9,8. ¿Cuánto da la tuya? ¿Se nota el aire?
