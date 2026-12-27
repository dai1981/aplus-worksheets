## Dominio: escribe condiciones, no intuiciones
::: f(x) = {√(x + 3)//(x² − 1)}
? Dos obstáculos a la vez.
Raíz: x + 3 ≥ 0, x ≥ −3
Denominador: x ≠ 1 y x ≠ −1
= [−3, −1) ∪ (−1, 1) ∪ (1, +∞)
:::

| Aparece | Exijo |
| denominador | distinto de 0 |
| raíz de índice par | radicando ≥ 0 |
| logaritmo | argumento **> 0** |
| raíz en el denominador | radicando > 0 |

∛x no tiene problema con los negativos.

## Una familia y sus disfraces
Partiendo de y = f(x):

- f(x) + 3 → arriba 3
- f(x + 3) → **izquierda** 3
- −f(x) → espejo horizontal
- f(−x) → espejo vertical
- 2f(x) → estira hacia arriba
- f(2x) → **encoge** hacia el eje Y
- |f(x)| → lo negativo se dobla hacia arriba

Lo que ocurre *dentro* del paréntesis va al revés de lo que parece.

## Funciones a trozos y valor absoluto
La función |x² − 4| es x² − 4 fuera de (−2, 2) y 4 − x² dentro.

!fn -4 4 -1 9 1 1 abs(x**2-4) .A,-2,0 .B,2,0 | La W redondeada: en −2 y en 2 hay picos.

Al evaluar una función a trozos, primero decide **en qué trozo** está la x y después sustituye.

## Componer: el orden importa
f(x) = x + 2, g(x) = x².

- (g ∘ f)(x) = g(x + 2) = (x + 2)²
- (f ∘ g)(x) = f(x²) = x² + 2

Ponerse los calcetines y luego los zapatos no es lo mismo que al revés. La que está **pegada** a la x actúa primero.

Reconocer composiciones será imprescindible para la regla de la cadena: √(3x − 1) es una raíz *aplicada a* 3x − 1.

## Inversa: deshacer
f(x) = {(2x + 1)//(x − 3)}. Escribo y, despejo x: xy − 3y = 2x + 1 → x(y − 2) = 3y + 1 → f⁻¹(x) = {(3x + 1)//(x − 2)}.

Comprueba con un número: f(4) = 9 y f⁻¹(9) = 28 : 7 = 4. Perfecto.

f⁻¹ no es {1/f}. Y x² solo tiene inversa si te quedas con **media** parábola: con las dos ramas, ¿√9 vendría de 3 o de −3?

## Elegir un modelo
| Situación | Familia |
| tarifa con fijo | lineal |
| altura de un salto | cuadrática |
| tiempo según el número de obreros | racional |
| epidemia al principio | exponencial |
| marea | seno |

## La marea, con datos
Busca la tabla de mareas de un puerto español para hoy. Tendrás cuatro horas y cuatro alturas. Ajusta y = A sen(b(x − c)) + D: D es la altura media, A la mitad de la diferencia entre pleamar y bajamar y el periodo ronda las **12,4 horas**. Representa y compara con la altura prevista a las 18:00. ¿Por qué en el Mediterráneo A es tan pequeña?
