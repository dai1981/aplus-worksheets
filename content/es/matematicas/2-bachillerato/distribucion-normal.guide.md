## De barras a una curva
La altura no salta de centímetro en centímetro: es **continua**. La probabilidad de medir exactamente 170,000… cm es 0. Solo tienen probabilidad los *intervalos*, y es el **área** bajo la curva.

Por eso, en una normal, P(X ≤ 170) = P(X < 170). En una binomial, no.

!bell 170 6 176:- | N(170, 6). La zona desde 176 (una desviación por encima) es un 16 %.

## La regla 68-95-99,7
| Intervalo | Contiene |
| μ ± σ | 68,3 % |
| μ ± 2σ | 95,4 % |
| μ ± 3σ | 99,7 % |

Con N(170, 6): entre 158 y 182 están 95 de cada 100. Úsala para **comprobar** resultados de la tabla.

## Tipificar
z cuenta a cuántas desviaciones estás de la media. 182 en N(170, 6): z = 2. Un 8 en un examen N(6, 1) también: z = 2. Son igual de «raros».

La tabla da solo P(Z ≤ z) con z positivo. Todo lo demás se obtiene con el dibujo:

- P(Z ≥ 1,2) = 1 − 0,8849 = 0,1151
- P(Z ≤ −1,2) = 0,1151, por simetría
- P(−1 ≤ Z ≤ 2) = 0,9772 − 0,1587 = 0,8185

Pinta la zona antes de operar. Cuesta tres segundos.

::: Peso de unos paquetes: N(500, 4) gramos
? ¿Qué porcentaje pesa entre 495 y 508?
z₁ = −1,25 y z₂ = 2
P(Z ≤ 2) = 0,9772
P(Z ≤ −1,25) = 1 − 0,8944 = 0,1056
0,9772 − 0,1056 = 0,8716
= Un 87,2 %
:::

## Ir al revés
«¿A partir de qué nota está el 10 % mejor en N(6; 1,5)?» Busco **dentro** de la tabla 0,90: z ≈ 1,28. x = 6 + 1,28 · 1,5 = **7,92**.

Con datos sobre μ y σ desconocidas salen dos ecuaciones: cada porcentaje da una z, y x = μ + zσ.

## Aproximar una binomial
B(100; 0,4): μ = 40, σ = √24 ≈ 4,9. np = 40 y nq = 60, mayores que 5: se puede.

P(X ≥ 45) → P(Y ≥ **44,5**) con la normal: z = 4,5 : 4,9 ≈ 0,92 → 1 − 0,8212 = 0,1788. El medio punto es la *corrección de continuidad*: la barra del 45 empieza en 44,5.

| Binomial | Normal |
| X ≥ 45 | Y ≥ 44,5 |
| X > 45 | Y ≥ 45,5 |
| X = 45 | 44,5 ≤ Y ≤ 45,5 |

## No todo es normal
Los sueldos no lo son: hay una cola larga a la derecha. El tiempo de espera de un autobús, tampoco. La normal aparece cuando se **suman** muchas causas pequeñas: estaturas, errores de medida, medias de muestras.

## ¿Es normal tu clase?
Mide en 40 personas la envergadura (de dedo a dedo con los brazos abiertos). Calcula media y desviación. Cuenta cuántos hay a menos de una, dos y tres desviaciones y compara con el 68-95-99,7. Dibuja el histograma y encima la campana. ¿Qué ves si mezclas chicos y chicas? ¿Y si los separas?
