## ¿Una, ninguna o infinitas?
En Bachillerato, antes de resolver, se **discute**. El teorema de Rouché-Frobenius compara dos rangos: el de la matriz A y el de la ampliada A*.

| rango A | rango A* | Con 3 incógnitas |
| 3 | 3 | una solución (SCD) |
| 2 | 2 | infinitas, 1 parámetro (SCI) |
| 1 | 1 | infinitas, 2 parámetros (SCI) |
| 2 | 3 | ninguna (SI) |

Si los rangos son distintos, los términos independientes piden algo que los coeficientes no pueden dar.

## Discutir con un parámetro
::: x + y + z = 1; x + ay + z = 1; x + y + az = a
? 1.º: ¿cuándo se anula |A|?
|A| = (a − 1)²
Caso a ≠ 1: rangos 3 y 3. SCD.
Caso a = 1: las tres ecuaciones son x + y + z = 1.
Rangos 1 y 1. SCI con dos parámetros.
= Para a ≠ 1, una solución; para a = 1, infinitas
:::

En la prueba se exige: valores críticos, **cada caso por separado** con sus rangos y la conclusión escrita. No basta con «a = 1».

## Cramer
Sirve si |A| ≠ 0. Para hallar solo una incógnita, por ejemplo z, es imbatible: cambias la tercera columna y listo.

Con SCI también se puede: pasa la incógnita libre al otro lado y aplica Cramer al sistema 2 × 2 que queda.

## Gauss con parámetro: un peligro
Si divides o multiplicas una fila por (a − 2), estás suponiendo que **no es cero**. Evítalo o estudia ese caso aparte. Por eso muchos prefieren empezar por el determinante.

## Dar las infinitas soluciones
x + y + z = 6, x − y + z = 2. Resto: 2y = 4, y = 2. Llamo z = λ: x = 4 − λ. Solución (4 − λ, 2, λ), con λ ∈ ℝ. Si después piden «una solución con x = 0», λ = 4.

## Homogéneos
Todos los términos independientes son 0. Siempre tienen solución: la trivial (0, 0, 0). La pregunta interesante es si tienen **más**: solo si |A| = 0.

## Interpretación
- SCD: tres planos en un punto.
- SCI con 1 parámetro: una recta común.
- SI: planos paralelos, o dos a dos que se cortan formando un prisma.

## Enunciados largos
«Tres amigos tienen en total 65 €. Si el primero da 5 € al segundo, tienen lo mismo. El tercero tiene el doble que el primero.» x + y + z = 65; x − 5 = y + 5; z = 2x. x = y + 10. Sustituyo: x + x − 10 + 2x = 65 → x = **18,75**. ¿Raro? Sí, pero posible con céntimos. Si fueran personas, el problema **no** tendría solución. Interpreta siempre.

## Equilibrar una reacción química
a C₃H₈ + b O₂ → c CO₂ + d H₂O. Cada elemento da una ecuación: 3a = c; 8a = 2d; 2b = 2c + d. Tres ecuaciones y cuatro incógnitas: infinitas soluciones. Elige la menor con números enteros. Prueba luego con una reacción más fea de tu libro de Química: el sistema no se cansa.
