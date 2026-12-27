## ¿Alguna vez mediste exactamente 1.20 m?
Al nacer medías cerca de 50 cm. Hoy, más de 1.40. Entonces en algún instante mediste **exactamente** 1.20 m, aunque nadie lo haya anotado. No lo viste, pero puedes asegurarlo: la estatura cambia sin saltos. Eso es el teorema del valor intermedio.

¿Y con tu saldo? Pasó de $80 a $200. ¿Tuviste alguna vez $150? No forzosamente: el dinero **salta**.

## Tres condiciones, tres maneras de romperse
f es continua en a si f(a) existe, el límite existe y son iguales.

| Falla | Se ve | Ejemplo |
| límite sí, valor no o distinto | hoyo: evitable | {x² − 1//x − 1} en 1 |
| laterales distintos | escalón: salto | tarifa por hora |
| se dispara | pared: infinita | {1/x} en 0 |

El hoyo se repara definiendo **un** punto. El escalón y la pared, no.

## “Sin levantar el lápiz”: útil, con letra chica
Sirve en un intervalo. {1/x} se dibuja con dos trazos, y aun así es continua en cada punto **de su dominio**; el 0 no pertenece a él. Di siempre “continua en…”.

::: Pegar dos tramos
? f(x) = x² + 1 si x < 2; f(x) = kx − 3 si x ≥ 2. ¿Qué k la hace continua?
Por la izquierda: 4 + 1 = 5.
Por la derecha: 2k − 3.
2k − 3 = 5.
= k = 4
:::

## Cazar un cero por mitades
¿Dónde x³ + x − 1 = 0? No hay factorización bonita. f(0) = −1 y f(1) = 1: hay un cero entre los dos.

| Intervalo | Punto medio | Signo |
| 0 a 1 | f(0.5) = −0.375 | − |
| 0.5 a 1 | f(0.75) ≈ 0.17 | + |
| 0.5 a 0.75 | f(0.625) ≈ −0.13 | − |
| 0.625 a 0.75 | f(0.6875) ≈ 0.01 | + |

Ya sabemos: entre 0.625 y 0.6875. Cada paso parte el error a la mitad; con diez pasos se reduce unas mil veces. Es el método de **bisección**, que usan muchas computadoras.

## Lo que el teorema no dice
- No dice cuántos ceros: puede haber tres.
- Si los signos son **iguales**, no concluye nada: x² − 1 en −2 y 2 es positiva y tiene dos ceros.
- Sin continuidad no vale: {1/x} es −1 en −1 y 1 en 1, pero nunca 0.

## Existe un lugar más alto
En un intervalo cerrado, toda función continua alcanza su máximo y su mínimo. En optimización lo darás por hecho.

## La mesa que cojea
Una mesa cuadrada de cuatro patas iguales baila en un piso disparejo. Gírala poco a poco: antes de un cuarto de vuelta suele encontrar una posición firme. Razón: la diferencia entre pares de patas cambia de signo al girar; si cambia sin saltos, en algún momento vale 0.

## Dos puntos opuestos con la misma temperatura
En cualquier instante, sobre el ecuador hay dos puntos diametralmente opuestos con la misma temperatura. Considera D = temperatura aquí menos temperatura enfrente. Al dar media vuelta, D cambia de signo. ¡Tiene que pasar por cero!

## Detectives del salto
Clasifiquen veinte cantidades de la vida diaria en continuas o con saltos: nivel del tinaco, número de seguidores, precio de la gasolina, volumen del celular, temperatura… Discutan las dudosas. Luego programen la bisección en una hoja de cálculo (columnas: izquierda, derecha, medio, f(medio)) y hallen √2 como cero de x² − 2 con cinco decimales. ¿Cuántos pasos necesitaron?
