## Cuatro condiciones
Una binomial B(n, p) aparece cuando:

1. Se repite **n** veces lo mismo.
2. Solo hay dos resultados: éxito o fracaso.
3. La probabilidad p **no cambia**.
4. Las pruebas son independientes.

Sacar 5 cartas sin devolver no lo es: p cambia. Lanzar hasta que salga cara tampoco: n no está fijado. «Éxito» es lo que cuentas, aunque sea algo malo, como una pieza rota.

## La fórmula, mirada por dentro
P(X = 2) en B(5; 0,2). Una secuencia concreta, ÉÉFFF, tiene probabilidad 0,2² · 0,8³. Pero hay **C(5, 2) = 10** maneras de colocar los dos éxitos. Multiplico.

Olvidar el número combinatorio es calcular solo una de las diez.

::: Un examen tipo test
? 10 preguntas con 4 opciones, contestadas al azar. ¿Probabilidad de acertar 5 o más?
B(10; 0,25)
P(5) ≈ 0,0584; P(6) ≈ 0,0162; P(7) ≈ 0,0031
P(8), P(9) y P(10) suman ≈ 0,0004
= Un 7,8 %, más o menos
:::

## Más, menos, al menos
| Dice | Escribo |
| al menos 3 | X ≥ 3 |
| más de 3 | X ≥ **4** |
| como mucho 2 | X ≤ 2 |
| menos de 2 | X ≤ **1** |
| alguno | 1 − P(X = 0) |

Elige el lado con menos sumandos. P(X ≥ 2) en B(8; 0,1) = 1 − P(0) − P(1) = 1 − 0,4305 − 0,3826 = 0,1869.

## Media y desviación
B(200; 0,3): media 60, σ = √42 ≈ 6,48. Lo normal es que salgan entre 47 y 73 (dos desviaciones). Si salen 85, sospecha de que p no era 0,3.

La media no tiene por qué ser un valor posible: en B(5; 0,3) es 1,5.

## ¿Cuántas veces hay que probar?
Un jugador mete el 30 % de los triples. ¿Cuántos debe tirar para tener al menos un 95 % de meter alguno? 1 − 0,7ⁿ ≥ 0,95 → 0,7ⁿ ≤ 0,05 → n ≥ log 0,05 : log 0,7 = 8,4. **9 tiros**. Al dividir entre log 0,7, que es negativo, la desigualdad se gira.

## La forma
Con p = 0,5 es simétrica. Con p pequeña, está pegada a la izquierda. Al crecer n, se va pareciendo a una **campana**. De ahí nace la siguiente unidad.

## Variables discretas en general
Una rifa: 200 papeletas a 3 €, un premio de 250 €. Ganancia X: 247 con probabilidad {1/200} y −3 con {199/200}. Esperanza: 1,235 − 2,985 = **−1,75 €**. Justo sería 0.

## El tablero de Galton
Una bola cae por un triángulo de clavos y en cada uno va a izquierda o derecha. Con 8 filas, la casilla final sigue una B(8; 0,5). Simúlalo: lanza 8 monedas, cuenta las caras, repite 60 veces (o hazlo con una hoja de cálculo) y dibuja el diagrama de barras. Compara con las probabilidades teóricas. ¿Qué ocurriría si inclinaras el tablero?
