## Del ritmo al total
Si un grifo llena 8 litros por minuto durante 5 minutos, son 40 litros: un rectángulo. ¿Y si el caudal cambia? Entonces se suman rectángulos muy finos. Eso es la integral: **reconstruir un total a partir de su ritmo**.

| Integro… | y obtengo |
| ventas por mes | ventas totales |
| coste marginal | variación del coste |
| nacimientos por año | nacidos en el periodo |

## Primitivas sin sustos
- ∫ 6x² dx = 2x³ + C
- ∫ {5/x} dx = 5 ln|x| + C
- ∫ √x dx = ∫ x^(1/2) dx = {2/3}x^(3/2) + C
- ∫ (x + 2)² dx: desarrolla antes, x² + 4x + 4

{(x³ + 2)//x²} se **parte**: x + 2x^−2, y da {x²//2} − {2/x} + C.

La prueba del nueve: deriva el resultado. Son cinco segundos.

## Definida: signos y paréntesis
::: ∫₁⁴ (x² − 4x + 5) dx
? Primitiva: F(x) = {x³//3} − 2x² + 5x
F(4) = {64/3} − 32 + 20 = {28/3}
F(1) = {1/3} − 2 + 5 = {10/3}
Resto: {28/3} − {10/3}
= 6
:::

Escribe F(4) y F(1) por separado. Hacerlo todo en una línea es pedir un error de signos.

## Áreas bien dibujadas
Área entre y = x² − 6x + 8 y el eje X, de x = 0 a x = 4. Corta en 2 y 4.

!fn -1 5 -2 9 1 1 x**2-6*x+8@-0.1:5 .A,2,0 .B,4,0 | De 0 a 2, por encima. De 2 a 4, por debajo.

De 0 a 2: {20/3}. De 2 a 4: −{4/3}, que cuenta como {4/3}. Total, **8 u²**. Si integras de 0 a 4 sin partir, sale {16/3}: un error que el dibujo evita.

## Entre dos funciones
Una empresa ingresa a ritmo I(t) = 10 + 2t y gasta a ritmo G(t) = 4 + 3t (miles de € al año). Se igualan en t = 6. Hasta entonces gana ∫₀⁶ (6 − t) dt = 36 − 18 = **18 mil €**. El área entre las curvas es el beneficio acumulado. A partir del año 6, cada año pierde.

## Función con dato inicial
C′(x) = 6x + 20 y producir 10 unidades cuesta 900 €. C(x) = 3x² + 20x + k. 300 + 200 + k = 900 → k = **400 €**, los costes fijos. La constante de integración, esa C que parecía molesta, era el alquiler del local.

## A trozos
Si el ritmo es una función a trozos, la integral se hace a trozos y se suma. Comprueba que has usado cada fórmula **solo** en su intervalo.

## Excedente del consumidor
Alguien habría pagado 20 € por una entrada que costó 12 €. Se «ahorra» 8. Sumando a todos los compradores sale el área entre la curva de demanda y el precio. Con p = 20 − 0,1q y precio 12 €: q = 80, un triángulo de {80 · 8//2} = 320 €. Compruébalo con ∫₀⁸⁰ (8 − 0,1q) dq.

## La desigualdad en un dibujo
La **curva de Lorenz** L(x) dice qué parte de la renta tiene el x más pobre. Si todos ganaran lo mismo, L(x) = x. El índice de Gini es el doble del área entre y = x y la curva. Calcula el de L(x) = x² y el de L(x) = x³. ¿Cuál es más desigual? Busca en el INE o en Eurostat el Gini de España y el de dos países vecinos.
