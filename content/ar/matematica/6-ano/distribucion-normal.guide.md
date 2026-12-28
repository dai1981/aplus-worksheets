## ¿Por qué aparece en todos lados?
Alturas, errores de medición, tiempos de reacción, peso de las manzanas. Cuando algo resulta de **muchas** causas pequeñas que se suman (genética, clima, azar), los valores se amontonan en el centro y se hacen raros en las puntas. Queda una campana. No todo es normal, sin embargo: los ingresos de un país no lo son.

## La regla 68 – 95 – 99,7
| Intervalo | Contiene |
| μ ± σ | 68 % |
| μ ± 2σ | 95 % |
| μ ± 3σ | 99,7 % |

Si la altura de un grupo es N(165; 6), el 95 % mide entre 153 y 177. Alguien de 183 está a 3σ: aproximadamente 1 cada 740.

La probabilidad es un **área**. P(X = 165 exacto) es 0: una línea no tiene área.

## Tipificar: una regla común
z = (x − μ) : σ dice a cuántos desvíos de la media estás. Sirve para comparar cosas distintas: 8 en una prueba con media 6 y desvío 1 (z = 2) es mejor resultado relativo que 9 donde la media es 8 y el desvío 0,8 (z = 1,25).

::: Pilas
? La duración es N(40; 5) horas. ¿Qué porcentaje dura entre 38 y 50?
z₁ = −0,4 y z₂ = 2
P(Z ≤ 2) = 0,9772
P(Z ≤ −0,4) = 1 − 0,6554 = 0,3446
= 0,6326, un 63 %
:::

## Dibujar siempre
!fn -4 4 0 0.5 1 0.1 exp(-x*x/2)/2.5066 | La normal estándar: área total 1, simétrica respecto de 0

Sombreá lo que te piden y después elegí la cuenta:

- A la izquierda: lo da la tabla.
- A la derecha: 1 menos la tabla.
- Negativos: por simetría.
- En el medio: resta de dos.

Si buscás una zona a la derecha de un z positivo y obtenés 0,93, algo está mal: tiene que ser menos de la mitad. <!--wrong-->

## Al revés: de la probabilidad al valor
Una beca es para el 10 % mejor. Notas N(6,2; 1,5). Buscá en la tabla el z que deja 0,90 a la izquierda: 1,28. x = 6,2 + 1,28 · 1,5 = **8,12**.

## Hallar μ o σ
Una envasadora pone N(μ; 4) gramos. ¿Qué μ elegir para que solo el 2 % tenga menos de 500 g? z = −2,05: 500 = μ − 8,2. μ = 508,2 g. ¿Y si se compra una máquina con σ = 1? 502. En un millón de paquetes, se ahorran más de seis toneladas.

## De la binomial a la normal
Con n = 400 y p = 0,5: μ = 200, σ = 10. ¿P(X ≥ 215)? Con corrección, 214,5: z = 1,45, P ≈ 0,0735. El medio punto aparece porque pasamos de escalones a una curva continua.

## El promedio de una muestra
Las medias de muestras de tamaño n son casi normales con desvío σ : √n, **aunque los datos originales no lo sean**. Es el teorema central del límite. Cuadruplicar la muestra reduce el error a la mitad. De ahí el «margen de error» de las encuestas.

## Dados que se vuelven campana
Tirá un dado 60 veces y hacé el histograma: chato. Ahora 60 veces *dos* dados y anotá el promedio: triangular. Después cinco dados. ¿Qué forma aparece? Calculá media y desvío de cada caso y comprobá la raíz de n. Una planilla con ALEATORIO.ENTRE te ahorra los callos: hacelo con 1000 tiradas de 10 dados.
