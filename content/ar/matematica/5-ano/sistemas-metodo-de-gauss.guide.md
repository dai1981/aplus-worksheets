## Tres combos
En un bar, 2 cafés, 1 medialuna y 1 jugo cuestan $9.500. 1 café, 3 medialunas y 1 jugo, $9.000. 1 café, 1 medialuna y 2 jugos, $11.000. ¿Precio de cada cosa? Tres incógnitas, tres ecuaciones. Sustituir a mano se vuelve un lío. Gauss propuso **ordenar el trabajo**.

## Escalonar
La meta es una escalera: la primera ecuación con tres letras, la segunda con dos, la tercera con una.

1. c + 3m + j = 9000
2. c + m + 2j = 11.000
3. 2c + m + j = 9500

E2 − E1: −2m + j = 2000. E3 − 2E1: −5m − j = −8500. Sumo las dos: −7m = −6500… m ≈ 929. ¿Un precio así? Es posible, aunque raro. Verificá: j ≈ 3857, c ≈ 2357. Primera: 2357 + 2786 + 3857 = 9000. Correcto.

## Lo que está permitido
- Cambiar de lugar dos ecuaciones.
- Multiplicar una por un número distinto de cero.
- Sumarle a una un múltiplo de otra.

Ninguna cambia las soluciones. Restar «casi toda» la ecuación y olvidar el término independiente sí las cambia. <!--wrong-->

::: Un sistema amable
? x + y + z = 6; 2x + 3y − z = 5; x − y + 2z = 5
E2 − 2E1: y − 3z = −7
E3 − E1: −2y + z = −1
+ 2 veces la nueva E2: −5z = −15
z = 3, y = 2, x = 1
= (1; 2; 3)
:::

De abajo hacia arriba, cada paso aprovecha el anterior.

## Con matrices, sin letras
| x | y | z | = |
| 1 | 1 | 1 | 6 |
| 0 | 1 | −3 | −7 |
| 0 | 0 | −5 | −15 |

Las letras solo ocupan lugar. Las columnas dicen de quién es cada número. Si falta una incógnita, poné **0**.

## Tres finales
| Última fila | Quiere decir |
| 0 0 5 : 15 | una solución |
| 0 0 0 : 0 | infinitas |
| 0 0 0 : 7 | ninguna |

En el espacio, cada ecuación es un plano. Tres planos se pueden cortar en un punto, como las paredes de un rincón; en una recta, como las hojas de un libro; o en ninguno.

## Escribir infinitas soluciones
Si queda x + y + z = 4 e y − z = 1, elegí z = λ. Entonces y = 1 + λ, x = 3 − 2λ. Cada λ da una: con λ = 0, (3; 1; 0). Decir solo «infinitas» no alcanza; hay que mostrarlas.

## Con un parámetro
x + y = 3 y 2x + ky = 6. E2 − 2E1: (k − 2)y = 0. Si k no es 2, y = 0 y x = 3. Si k = 2, son la misma recta: infinitas. Un valor de k cambia por completo la naturaleza del problema.

## Dieta para una mascota
Con tres alimentos y tres nutrientes (proteína, grasa, calcio) se arma un sistema para obtener una ración exacta. Buscá los valores en tres etiquetas, planteá la meta que indica un veterinario y resolvé por Gauss. ¿Te da alguna cantidad negativa? Eso significa que **no** se puede lograr con esos tres. ¿Cuál cambiarías? Programá los pasos en una planilla para probar rápido otras combinaciones.
