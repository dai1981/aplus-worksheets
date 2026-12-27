## Ecuaciones que no se dejan
x² = 2 tiene solución escrita: √2. Pero x = cos x, o x⁵ − x − 1 = 0, no se despejan. Desde el siglo XIX se sabe que no hay una fórmula general con raíces para grado 5 o más. ¿Nos rendimos? No: **aproximamos**, diciendo siempre cuánto nos podemos equivocar.

## Adivina el número
Pienso un número del 1 al 1 000; tú preguntas “¿más alto o más bajo?”. Con diez preguntas lo encuentras, porque 2¹⁰ = 1 024. Eso es la **bisección**: cada paso parte la duda a la mitad.

Intervalo inicial de largo 1, error menor que 0.001: {1//2ⁿ} < 0.001 → n = 10. Sabes el número de pasos **antes** de empezar. Lenta, pero nunca falla si hay cambio de signo y continuidad.

## Newton-Raphson: deslízate por la tangente
Desde (x₀, f(x₀)) baja por la tangente hasta el eje. Ese corte es x₁.

!fn 0 3.5 -4 8 1 2 x^2-3 6*x-12@1.4:3.3 .P,3,6 .A,2,0 | f(x) = x² − 3: desde x₀ = 3 la tangente corta en x₁ = 2

La fórmula sale de la pendiente: f′(x₀) = {f(x₀)//x₀ − x₁}. Despeja x₁.

::: √3 en tres pasos
? f(x) = x² − 3, x₀ = 2
x₁ = 2 − {1/4} = 1.75.
x₂ = 1.75 − 0.0625 ÷ 3.5 ≈ 1.732143.
x₃ ≈ 1.7320508.
= Las cifras correctas casi se duplican en cada paso
:::

Para raíces cuadradas queda x → {1/2}(x + {N/x}): promedia tu estimación con N entre tu estimación. En Mesopotamia ya usaban algo equivalente.

## Aproximaciones sucesivas
Escribe la ecuación como x = g(x) y repite. x² − x − 3 = 0:
- x = √(x + 3): desde 2: 2.236, 2.288, 2.300, 2.302… converge a 2.3028.
- x = x² − 3: desde 2.4: 2.76, 4.62, 18.3… se escapa.

Misma ecuación, distinto destino. Regla: converge si |g′| < 1 cerca de la solución.

## ¿Cuál escojo?
| | Bisección | Sucesivas | Newton |
| Necesita | cambio de signo | buena g | derivada |
| Velocidad | constante, lenta | variable | muy rápida |
| Riesgo | ninguno | divergir | tangente casi horizontal, mal inicio |

En la práctica: unos pasos de bisección para acercarse y Newton para rematar.

## Cuando Newton se pierde
x³ − 2x + 2 desde x₀ = 0: 1, 0, 1, 0… nunca llega. Si f′(x₀) = 0, la tangente no corta. Pinta cada punto de partida según a qué raíz lo lleva y obtendrás… un **fractal**.

## ¿Cuándo parar?
Cuando |xₙ₊₁ − xₙ| sea menor que tu tolerancia, y f(xₙ) casi 0. Y pon un máximo de iteraciones, por si acaso. Reporta 1.7321 ± 0.0001, no diez decimales que no puedes respaldar.

## El redondeo también cuenta
Las máquinas guardan un número finito de cifras. En muchas, 0.1 + 0.2 no da exactamente 0.3, porque 0.1 en binario es periódico. Normalmente no importa. En sistemas caóticos sí: itera x → 4x(1 − x) redondeando a 3 y a 6 decimales, y a los quince pasos no se parecen. Resta de números casi iguales: otro lugar donde se pierden cifras.

## El péndulo doble
Cuelga un péndulo de otro. Suéltalo dos veces “desde el mismo lugar”: trayectorias distintas. No hay fórmula para su posición; se simula con métodos numéricos, confiables a corto plazo. Saber **hasta cuándo** creerle a la computadora es parte del trabajo.

## Carrera de algoritmos
Resuelvan x³ + 2x − 7 = 0 con los tres métodos, cada integrante uno, en hoja de cálculo o Python, hasta seis decimales. Anoten pasos y cambien el punto inicial. Hagan una gráfica del número de cifras correctas contra el paso: una recta para bisección, una curva que despega para Newton. Después calculen la tasa mensual de un crédito real: precio de contado $4 000, 12 pagos de $400. ¿Qué método prefieren y por qué?
