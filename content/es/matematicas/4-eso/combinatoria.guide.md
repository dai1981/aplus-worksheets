## Contar sin hacer la lista
Una matrícula española tiene 4 cifras y 3 letras, de 20 permitidas (sin vocales, ni Ñ, ni Q). 10⁴ · 20³ = 10 000 · 8000 = **80 millones**. Nadie las ha escrito todas para saberlo.

Multiplicar funciona cuando cada elección se combina con **todas** las siguientes. Si son caminos alternativos («o esto o lo otro»), se suma.

## Tres preguntas
!flow ¿Importa el orden? ; ¿Se repiten? ; ¿Entran todos? | Contéstalas antes de elegir fórmula.

| Situación | Orden | Nombre |
| podio de una carrera | sí | variaciones |
| colocar 5 libros en fila | sí, todos | permutaciones |
| elegir 3 pizzas de 8 | no | combinaciones |
| un PIN | sí, se repite | variaciones con repetición |

La prueba del orden: **intercambia** dos elementos. Ana-Leo como delegada y subdelegado no es Leo-Ana. Ana y Leo como pareja de limpieza, sí.

## De variaciones a combinaciones
::: 4 representantes de una clase de 12
? Elijo de uno en uno: 12 · 11 · 10 · 9 = 11 880.
Pero cada grupo de 4 lo he contado en todos sus órdenes: 4! = 24.
11 880 : 24 = 495
= 495 grupos
:::

Dividir entre lo que se ha contado de más: esa es **toda** la fórmula.

C(12, 4) = C(12, 8): elegir a los 4 que van es elegir a los 8 que se quedan.

## Letras repetidas
CASA: 4! = 24 ordenaciones, pero intercambiar las dos A no cambia nada. 24 : 2 = **12**. BANANA: 6! : (3! · 2!) = 60.

## El triángulo de Pascal
| 1 | | | | |
| 1 | 1 | | | |
| 1 | 2 | 1 | | |
| 1 | 3 | 3 | 1 | |
| 1 | 4 | 6 | 4 | 1 |

Cada número es la suma del de encima y el de su izquierda. En la última fila están C(4, 0), C(4, 1)… Suma cada fila: 1, 2, 4, 8, 16. Son los **subconjuntos** posibles.

Y también los coeficientes de (a + b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴.

## Mesa redonda
6 personas en fila: 720 formas. Alrededor de una mesa, girar todos a la vez no cambia los vecinos: 720 : 6 = **120**, que es 5!.

## Loterías
En la Primitiva se eligen 6 números de 49: C(49, 6) = 13 983 816. Si jugaras una apuesta cada día, tardarías de media más de **38 000 años** en acertar los seis. Es buen argumento para gastar ese dinero en otra cosa.

## Contraseñas
Una clave de 8 letras minúsculas: 26⁸ ≈ 2 · 10¹¹. Una de 12: 26¹² ≈ 9,5 · 10¹⁶. Si un programa prueba mil millones por segundo, ¿cuánto tarda en cada caso? Añade mayúsculas y cifras a la de 8 (62⁸). ¿Qué protege más, usar símbolos raros o una clave **más larga**? Haz los números y prepara un cartel para tu clase.
