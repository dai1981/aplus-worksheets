## La temperatura de un día
Mirá la temperatura de una ciudad a lo largo de 24 horas. En cada momento hay **una** sola temperatura. Pero una misma temperatura puede repetirse. La hora determina la temperatura, y no al revés. Eso es una función.

!trend 0 5 25 0:12 4:9 8:11 12:19 16:22 20:17 24:13 | Hora y temperatura en °C

## Todo lo que cuenta un gráfico
- **Dominio:** de 0 a 24. Las x que tienen sentido.
- **Imagen (recorrido):** de 9 a 22. Los valores que se alcanzan.
- **Crece** de las 4 a las 16. **Decrece** antes y después.
- **Mínimo** de 9 °C, a las 4. **Máximo** de 22 °C, a las 16.
- **Conjunto de positividad:** todo el día, porque nunca bajó de 0.

Los intervalos se dicen con las **x**: «crece entre las 4 y las 16», no «entre 9 y 22». <!--wrong-->

## La prueba de la recta vertical
Pasá una regla vertical por encima del gráfico. Si en algún lugar lo toca dos veces, no es función. Una circunferencia no lo es. Una parábola acostada, tampoco.

## Dominio desde la fórmula
| Fórmula | Hay que cuidar | Dominio |
| {1//x − 3} | no dividir por 0 | todos menos 3 |
| √(x + 2) | lo de adentro no es negativo | desde −2 |
| x² + 1 | nada | todos los reales |

Y el contexto puede recortarlo: el lado de un cuadrado no puede ser negativo aunque la fórmula lo acepte.

## Imagen y preimagen
::: f(x) = x² − 4
? ¿Cuánto vale f(−3)? ¿Para qué x vale 5?
f(−3) = 9 − 4 = 5
x² − 4 = 5, x² = 9
= f(−3) = 5; las preimágenes de 5 son 3 y −3
:::

f(−3) no es f por −3: es *la imagen de −3*.

## Raíces y ordenada
Cruce con el eje x: igualar la función a 0. Cruce con el eje y: calcular f(0). Hay a lo sumo **un** cruce con el eje y. ¿Por qué? Porque a x = 0 le corresponde una sola imagen.

## Simetrías
- Par: f(−x) = f(x). El eje y es un espejo. x², x⁴ + 1.
- Impar: f(−x) = −f(x). Media vuelta alrededor del origen. x³, 5x.
- Muchas no son ni una ni otra: x² + x.

## Velocidad de cambio
De las 4 a las 12, la temperatura subió 10 grados en 8 horas: 1,25 °C por hora en promedio. Es la **tasa de variación media**: (f(b) − f(a)) : (b − a). Que el promedio sea 1,25 no significa que haya subido parejo.

## Mover un gráfico
f(x) + 3 sube tres. f(x − 3) va **a la derecha**, aunque el signo sugiera lo contrario: para obtener la misma imagen, x tiene que ser 3 mayor.

## Tu día en una función
Elegí una magnitud que cambie durante el día: batería del celular, pasos, nivel de ruido del curso. Medila cada hora. Graficá y describila con todas las palabras de arriba: dominio, imagen, crecimiento, extremos, tasa media en el tramo más rápido. ¿Tiene sentido unir los puntos? Escribí después un gráfico «imposible» y explicá qué propiedad viola.
