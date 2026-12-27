## Dos maneras de definir una lista
- **Término general:** aₙ = n² − 3. Pides el que quieras: a₁₀ = 97.
- **Recurrente:** cada uno sale de los anteriores. Fibonacci: 1, 1, 2, 3, 5, 8… Para saber el 100.º hay que pasar por todos.

El *n* es el **lugar**; aₙ, el **valor**. En 3, 7, 11, el 7 es a₂.

## ¿Qué clase de lista es?
| Sucesión | Miro | Es |
| 5, 9, 13, 17 | suma siempre 4 | aritmética |
| 5, 10, 20, 40 | multiplica por 2 | geométrica |
| 2, 5, 10, 17 | suma 3, 5, 7 | ninguna: n² + 1 |

Comprueba **varios** pasos. 1, 2, 4 puede seguir con 8, con 7 o con 11.

## Por qué n − 1
Para ir del primero al vigésimo se dan **19** saltos, no 20. Como los postes de una valla: 20 postes, 19 huecos. De ahí a₂₀ = a₁ + 19d y a₂₀ = a₁ · r¹⁹.

Si conoces a₃ = 14 y a₈ = 34, entre ellos hay 5 saltos: d = 20 : 5 = 4 y a₁ = 14 − 8 = 6.

## La suma del niño Gauss
Cuentan que un maestro mandó sumar del 1 al 100. Gauss, con unos ocho años, emparejó: 1 + 100, 2 + 99… 50 parejas de 101: **5050**.

::: 0 + 4 + 8 + … (28 términos)
? Falta el último.
a₂₈ = 0 + 27 · 4 = 108
S = (0 + 108) · 28 : 2
= 1512
:::

!draw 340 130 ; r 40 90 30 20 #cfe3f5 ; r 70 70 30 40 #cfe3f5 ; r 100 50 30 60 #cfe3f5 ; r 130 30 30 80 #cfe3f5 ; r 40 10 30 80 #fbe6c2 ; r 70 10 30 60 #fbe6c2 ; r 100 10 30 40 #fbe6c2 ; r 130 10 30 20 #fbe6c2 ; t 245 55 "dos escaleras" 14 K ; t 245 78 "un rectángulo" 14 K | De ahí viene el «: 2».

## Geométricas: despegar o desvanecerse
Con r > 1, crece cada vez más deprisa. Con 0 < r < 1, se acerca a 0. Con r negativa, los signos se alternan.

Una pelota cae desde 2 m y rebota hasta el 80 % de la altura. Tras 5 botes: 2 · 0,8⁵ ≈ 0,66 m.

El **interés compuesto** es una progresión geométrica: 500 € al 3 % son 500 · 1,03ⁿ. Y los rumores, los virus, las bacterias.

## Sumar infinitos números
{1/2} + {1/4} + {1/8} + … no llega nunca a pasar de **1**. Coge un folio, tapa la mitad; tapa la mitad de lo que queda; y sigue. Siempre falta un poco, cada vez menos.

Zenón de Elea usó esta idea para «demostrar» que Aquiles no alcanza a una tortuga. ¿Dónde está el fallo?

## Tu decisión
Un trabajo de 30 días. Opción A: 100 € cada día. Opción B: 1 céntimo el primer día, 2 el segundo, 4 el tercero… ¿Cuál eliges? Calcula cuánto cobras **el día 15** en cada una, y luego el total con las fórmulas. Representa las dos en una hoja de cálculo.
