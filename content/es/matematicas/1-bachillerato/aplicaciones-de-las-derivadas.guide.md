## f′ es el parte meteorológico de f
| f′ | f |
| positiva | crece |
| negativa | decrece |
| pasa de + a − | máximo relativo |
| pasa de − a + | mínimo relativo |
| se anula sin cambiar | ni uno ni otro |

y = x³ tiene f′(0) = 0 y no hay extremo: solo un descanso en la subida. Por eso igualar a cero **no basta**.

## Estudio completo
::: f(x) = x³ − 3x² − 9x + 5
? Derivo, igualo a cero y miro signos.
f′(x) = 3x² − 6x − 9 = 3(x + 1)(x − 3)
Se anula en −1 y en 3.
f′(−2) = 15, f′(0) = −9, f′(4) = 15: +, −, +
f(−1) = 10 y f(3) = −22
= Máximo (−1, 10) y mínimo (3, −22)
:::

!fn -4 6 -30 20 2 10 x**3-3*x**2-9*x+5@-3.6:5.4 .A,-1,10 .B,3,-22 | Sube, baja y vuelve a subir.

El máximo es un **punto**: (−1, 10). Para hallar la segunda coordenada se sustituye en f, no en f′. (En f′ siempre saldría 0.)

## Si hay denominador
f(x) = {x²//(x − 1)}: f′(x) = {(x² − 2x)//(x − 1)²}. Se anula en 0 y 2. En la tabla de signos hay que incluir **también el 1**, que no está en el dominio: el crecimiento puede cambiar ahí.

## Leer la gráfica de f′
Si te dan la gráfica de la **derivada**, no busques máximos con los ojos: mira dónde corta el eje X. Donde f′ va de arriba abajo, f tiene un máximo. Y donde f′ tiene su propio máximo, f crece lo más deprisa posible.

## Optimizar en cinco pasos
1. Dibujo y letras.
2. ¿Qué quiero hacer grande o pequeño? Escribo su fórmula.
3. ¿Qué relación hay entre las letras? Dejo **una sola** variable.
4. Derivo e igualo a 0.
5. Compruebo que es lo que busco y miro los extremos del intervalo.

«De una cartulina de 24 × 24 cm recorto cuatro cuadrados de lado x y formo una caja.» V = x(24 − 2x)² = 4x³ − 96x² + 576x. V′ = 12x² − 192x + 576 = 12(x − 4)(x − 12). Con x = 12 no queda cartulina. **x = 4 cm**: V = 4 · 16² = 1024 cm³.

El valor de x tiene que tener sentido: aquí, entre 0 y 12.

## Hallar parámetros
f(x) = x³ + ax² + bx tiene un extremo en (1, −4). Dos informaciones: f(1) = −4 y f′(1) = 0. 1 + a + b = −4; 3 + 2a + b = 0. a = **2**, b = **−7**. «Extremo en un punto» siempre da dos ecuaciones.

## Economía y física
- Si C(x) es el coste, C′(x) es aproximadamente lo que cuesta fabricar **una unidad más**.
- Si s(t) es la posición, s′ es la velocidad y s″ la aceleración. El punto más alto de una pelota: s′ = 0.

## La lata perfecta
Un bote cilíndrico de 330 cm³ con el mínimo metal: S = 2πr² + {660/r}. Deriva y encuentra r. Demuestra que la altura óptima es igual al **diámetro**. Mide después tres latas del supermercado y calcula cuánto metal «de más» usan. Escribe qué factores olvida el modelo. Es un proyecto corto y completo de modelización.
