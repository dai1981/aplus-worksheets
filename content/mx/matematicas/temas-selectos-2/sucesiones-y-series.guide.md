## La pelota que rebota infinitas veces
Cae de 3 m y cada rebote alcanza 60 % de la altura anterior. ¿Cuánto recorre en total? Baja 3; luego sube y baja 1.8; luego sube y baja 1.08…

3 + 2(1.8 + 1.08 + 0.648 + …) = 3 + 2 × {1.8//1 − 0.6} = 3 + 9 = **12 m**. Infinitos rebotes, distancia finita, y también tiempo finito: por eso la pelota se detiene.

## Sucesión y serie: lista y suma
| | Sucesión | Serie |
| Es | una lista ordenada | la suma de la lista |
| Pregunta | ¿a qué se acercan los términos? | ¿a qué se acercan las sumas parciales? |
| {1//2ⁿ} | tiende a 0 | {1/2} + {1/4} + … tiende a 1 |

Mira S₁, S₂, S₃…: las **sumas parciales** forman otra sucesión. La serie converge si esa sucesión converge.

## La fórmula, en tres renglones
S = a + ar + ar² + … ; rS = ar + ar² + … Resta: S − rS = a. S = {a//1 − r}. Válido si |r| < 1, para que el resto se vaya a 0. Con r = 2 darías S = −a: absurdo para una suma de positivos. La fórmula no falla; falló la condición.

## Gauss niño
1 + 2 + … + 100. Escríbela al derecho y al revés: cien parejas de 101. (100 × 101) ÷ 2 = 5 050. Toda serie aritmética: *número de términos por promedio del primero y el último*.

::: ¿Aritmética o geométrica?
? Un foro tiene 18 butacas en la primera fila y cada fila tiene 4 más. ¿Butacas en 12 filas?
Última: 18 + 11 × 4 = 62.
Suma: 12 × (18 + 62) ÷ 2.
= 480
:::

Son 11 saltos para 12 filas. Contar 12 es el error de los postes y las cercas.

## La armónica: el gran engaño
1 + {1/2} + {1/3} + {1/4} + … Los términos van a 0, ¿converge? Agrupa: ({1/3} + {1/4}) es más de {1/2}; ({1/5} + … + {1/8}), más de {1/2}; los siguientes ocho, más de {1/2}… Sumas medios sin fin: **diverge**. Muy lento: para pasar de 10 necesitas 12 367 términos.

Moraleja: si los términos no van a 0, la serie diverge seguro. Si van a 0, todavía **no sabes**.

## Fibonacci
1, 1, 2, 3, 5, 8, 13, 21, 34… Cada uno, la suma de los dos anteriores. Los cocientes: 1.5, 1.667, 1.6, 1.625, 1.615… tienden a φ ≈ 1.618. Si el límite es L, entonces L = 1 + {1/L}, L² = L + 1. Cuenta espirales en una piña o un girasol: suelen salir números de esta lista. No todo lo que se dice del número áureo en internet es cierto; mide antes de creer.

## Sierpiński: una sube y otra baja
Triángulo de área 1 y perímetro 3. En cada paso quedan {3/4} del área y el perímetro total se multiplica por {3/2}.

| Paso | 0 | 1 | 2 | 3 |
| Área | 1 | 0.75 | 0.5625 | 0.4219 |
| Perímetro | 3 | 4.5 | 6.75 | 10.125 |

Dos geométricas: r = 0.75 tiende a 0; r = 1.5 crece sin límite.

## Límite de una sucesión
{3n + 5//n} = 3 + {5/n} → 3. ¿A partir de qué n queda a menos de 0.01? {5/n} < 0.01 → n > 500. Convergir es poder responder esa pregunta para **cualquier** tolerancia. (−1)ⁿ no converge: brinca.

## Torre que se inclina
Apilen reglas o libros iguales en el borde de una mesa, cada uno sobresaliendo lo más posible. La saliente máxima, desde arriba, es {1/2}, {1/4}, {1/6}, {1/8}… de su largo. ¿Con cuántos el de arriba queda totalmente fuera de la mesa? Suma: {1/2} + {1/4} + {1/6} + {1/8} ≈ 1.04: cuatro en teoría. Inténtenlo. Como es media armónica, en teoría podrían llegar tan lejos como quisieran. Expliquen qué lo impide en la práctica.
