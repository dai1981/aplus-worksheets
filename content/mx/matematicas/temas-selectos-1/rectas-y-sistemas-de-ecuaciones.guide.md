## ¿Qué fletera contratas?
Una mudanza: *Rápidos del Norte* cobra $1 400 fijos más $9 por km; *Transportes Luna*, $1 100 más $12 por km. ¿Cuál conviene?

y = 1 400 + 9x; y = 1 100 + 12x. Se igualan cuando 3x = 300: x = 100 km, $2 300. Antes de 100 km, Luna; después, Rápidos. La pendiente (costo por km) gana a la larga; la ordenada (cuota fija), en lo corto.

!fn 0 200 0 3600 50 600 1400+9*x 1100+12*x .P,100,2300 | El cruce responde “¿desde cuándo?”

## Tres trajes para una recta
| Tienes | Usa |
| pendiente y ordenada | y = mx + b |
| pendiente y un punto | y − y₁ = m(x − x₁) |
| dos puntos | primero m, luego la anterior |
| recta vertical | x = 4: no tiene pendiente |

La forma Ax + By + C = 0 las incluye a **todas**, también a la vertical. Su pendiente es −{A/B}.

## ¿Qué dibuja x = 4?
Depende de dónde vivas. En la recta numérica, un punto. En el plano, una recta vertical. En el espacio, un plano completo. Antes de resolver di cuál es tu **conjunto universal**.

## Por qué perpendiculares dan −1
Gira una recta de pendiente {3/2} un cuarto de vuelta: lo que avanzaba ahora sube y lo que subía ahora retrocede: −{2/3}. Producto: −1.

## Cramer: tres determinantes
3x − 2y = 4; 5x + y = 11
- Δ = 3 × 1 − (−2) × 5 = 13
- Δₓ = 4 × 1 − (−2) × 11 = 26
- Δᵧ = 3 × 11 − 4 × 5 = 13

x = 2, y = 1. Para Δₓ se tapa la columna de x con los resultados. |Δ| es el **área** del paralelogramo que forman los renglones: si es 0, los renglones están alineados y las rectas son paralelas.

## Gauss-Jordan: orden de limpieza
Escribe solo los números. Permitido: cambiar renglones de lugar, multiplicar uno por un número distinto de 0, sumarle un múltiplo de otro.

::: Tres incógnitas
? x + y + z = 6; 2x − y + z = 3; x + 2y − z = 2
R₂ − 2R₁: −3y − z = −9. R₃ − R₁: y − 2z = −4.
De la última, y = 2z − 4 → −6z + 12 − z = −9 → z = 3.
y = 2; x = 1.
= (1, 2, 3)
:::

Si un renglón queda 0 0 0 | 5, no hay solución. Si queda 0 0 0 | 0, hay infinitas.

## ¿Cuándo usar cuál?
Cramer es elegante en 2 × 2 y útil para fórmulas. En 10 × 10 exigiría una cantidad enorme de productos; Gauss lo resuelve con unos cientos de operaciones. Las computadoras usan variantes de Gauss para sistemas de miles de ecuaciones: pronósticos, estructuras, imágenes médicas.

## Señales de un buen modelo lineal
Velocidad constante, interés simple, costo fijo más variable. Si las diferencias entre datos seguidos no son constantes, la recta será solo una aproximación.

## Presupuesto de transporte
Consigan (o simulen con datos realistas) las tarifas de tres servicios: taxi, aplicación y renta. Escriban la recta de cada uno, dibujen las tres y hallen los cruces resolviendo sistemas con dos métodos distintos. Preparen un letrero para la terminal: “hasta __ km conviene…, de __ a __…”. ¿Hay alguna opción que **nunca** sea la mejor? Demuéstrenlo.
