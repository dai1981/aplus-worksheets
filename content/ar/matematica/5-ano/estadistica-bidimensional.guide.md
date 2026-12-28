## La recta que ganó una apuesta
En 1886 Galton midió la altura de padres e hijos. Los padres muy altos tenían hijos altos, pero *menos* que ellos. Los muy bajos, hijos bajos, pero menos bajos. Todos «regresaban» hacia la media. Por eso la recta se llama **de regresión**. Ese efecto explica muchas cosas que atribuimos a otras causas, como el «segundo disco» decepcionante de una banda que debutó con un éxito.

## Una cuenta completa
Horas de entrenamiento (x) y saltos seguidos con la soga (y):

| x | y | x · y | x² | y² |
| 1 | 12 | 12 | 1 | 144 |
| 2 | 20 | 40 | 4 | 400 |
| 3 | 25 | 75 | 9 | 625 |
| 4 | 36 | 144 | 16 | 1296 |
| 5 | 42 | 210 | 25 | 1764 |

Sumas: 15, 135, 481, 55, 4229.

::: Paso a paso
? n = 5
x̄ = 3, ȳ = 27
Covarianza: 481 : 5 − 3 · 27 = 15,2
Varianza de x: 11 − 9 = 2
Pendiente: 15,2 : 2 = 7,6
y − 27 = 7,6(x − 3)
= y = 7,6x + 4,2
:::

Varianza de y: 845,8 − 729 = 116,8. r = 15,2 : (√2 · √116,8) ≈ **0,994**.

## Interpretar cada número
- Pendiente: por cada hora más, unos 7,6 saltos más.
- Ordenada: con 0 horas, 4,2 saltos. A veces no tiene sentido real.
- Signo de la covarianza: relación directa. Su *tamaño* no dice mucho, porque depende de las unidades. Si medís en minutos, se multiplica por 60. <!--wrong-->
- r no tiene unidades: por eso permite comparar.

## r²: cuánto explica
0,994² ≈ 0,988. El 98,8 % de la variación de los saltos se describe con la recta. Con r = 0,5, solo un 25 %. Parece mucho menos fuerte que «0,5», ¿no?

## Dos rectas
La de y sobre x predice y. Para predecir x a partir de y hay **otra** recta. Las dos pasan por (x̄; ȳ). No se obtiene una despejando la otra, salvo que r = ± 1.

## Residuos
Valor real menos estimado. Para x = 4: 36 − 34,6 = 1,4. Si graficás los residuos y ves una curva, la relación no era lineal aunque r fuera alto.

## El cuarteto de Anscombe
Hay cuatro conjuntos de datos con las mismas medias, la misma recta y el mismo r = 0,82. Dibujados, uno es una nube normal, otro una parábola, otro una recta con un punto loco y otro una columna. **Dibujá siempre.**

## Correlaciones absurdas
En internet hay colecciones: consumo de queso contra títulos universitarios en ingeniería, con r > 0,9. Si comparás miles de series, algunas coinciden por azar. Antes de creer, pedí un mecanismo.

## Investigación propia
Elegí dos variables que se puedan medir en 20 personas (tiempo de reacción y horas de pantalla, por ejemplo). Escribí tu predicción de r **antes** de medir. Pedí permiso y no pongas nombres. Calculá todo con planilla y dos valores a mano. Discutí tres variables ocultas posibles. Concluí con una frase que empiece «Mis datos sugieren…» y otra que empiece «Mis datos no permiten decir…».
