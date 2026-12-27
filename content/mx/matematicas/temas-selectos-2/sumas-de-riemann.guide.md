## ¿Qué superficie tiene el lago?
En una foto de satélite, tapiza el lago con cuadritos. Los que caben completos dan una estimación **por defecto**; los que tocan la orilla, **por exceso**. Con cuadritos más chicos, las dos se acercan. Bernhard Riemann hizo de esta idea casera una definición precisa en el siglo XIX.

*Superficie* es la región; *área*, el número que la mide.

## Las piezas de la fórmula
Σ f(xᵢ)Δx: ancho Δx, altura f(xᵢ), y Σ ordena sumar. Para f(x) = 6 − x en [0, 4] con n = 4: Δx = 1.

| Altura tomada | Suma |
| izquierda: x = 0, 1, 2, 3 | 6 + 5 + 4 + 3 = 18 |
| derecha: x = 1, 2, 3, 4 | 5 + 4 + 3 + 2 = 14 |
| punto medio | 5.5 + 4.5 + 3.5 + 2.5 = 16 |

Exacto: trapecio, (6 + 2) × 4 ÷ 2 = 16. En una recta el punto medio acierta: lo que sobra de un lado falta del otro. Como f **decrece**, la izquierda da exceso. Si creciera, sería al revés.

## Pasar al límite de verdad
f(x) = x en [0, 1], extremo derecho. Σ {i/n} · {1/n} = {1//n²} × {n(n + 1)//2} = {1/2} + {1//2n}. Cuando n → ∞: **{1/2}**. El término {1//2n} es el error, y sabes exactamente cómo se encoge.

Para x² se usa 1² + 2² + … + n² = {n(n + 1)(2n + 1)//6} y sale {1/3}.

::: Con datos y sin fórmula
? Caudal de un arroyo (m³/min) a los 0, 10, 20 y 30 min: 4, 7, 9, 6. ¿Volumen aproximado?
Trapecios: 10 × [(4 + 7)/2 + (7 + 9)/2 + (9 + 6)/2].
10 × (5.5 + 8 + 7.5).
= 210 m³
:::

En la vida real casi nunca hay fórmula: hay tablas. Las sumas de Riemann **sí** funcionan con tablas.

## Rectángulos con signo
f(x) = x en [−1, 1]: a la izquierda, alturas negativas; a la derecha, positivas. Integral: 0. ¿Área de la región? {1/2} + {1/2} = 1. La integral responde “¿cuál es el balance?”; el área, “¿cuánto espacio?”.

## ¿Y con saltos?
Una función con un escalón se puede integrar: el escalón cabe en un rectángulo finísimo que no pesa. En cambio, {1//x²} desde 0 se dispara y el área no termina. Tener un salto no es lo mismo que tener una pared infinita.

## Propiedades que se ven
- Partir: de a a c más de c a b, el total.
- Escalar: el doble de altura, el doble de área.
- Comparar: si f ≤ g, su integral también. Así acotas sin calcular: 1 ≤ f ≤ 3 en [0, 5] → entre 5 y 15.
- De b a a cambia el signo.

## Una hoja de cálculo es suficiente
Columna x: 0, 0.01, 0.02… Columna f(x). Suma por 0.01. Para la campana e^(−x²/2) entre −1 y 1, dividida entre 2.5066, obtendrás 0.683: el famoso 68 %.

## Mide un espacio curvo
Elijan un estanque, jardín o parque en un mapa satelital con escala. Tracen un eje a lo largo y midan anchos cada 5 mm. Calculen con izquierda, derecha y trapecios. Repitan con la mitad del paso. ¿Cuánto cambió cada estimación? Usen la herramienta de medición de un mapa en línea como referencia, calculen el error porcentual y estimen cuántos litros de lluvia recoge ese espacio con 10 mm de precipitación.
