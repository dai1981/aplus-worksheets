## La idea: bajar por una escalera
Un sistema **escalonado** se resuelve solo:

- x + 2y − z = 3
- y + z = 4
- 2z = 6

De abajo arriba: z = 3, y = 1, x = 4. El método de Gauss convierte cualquier sistema en uno así sin cambiar sus soluciones.

## Operaciones permitidas
| Puedo | No puedo |
| cambiar el orden de las ecuaciones | cambiar solo un miembro |
| multiplicar una por un número ≠ 0 | multiplicar por 0 |
| sumar a una un múltiplo de otra | modificar dos a la vez con datos viejos |

La última es un error clásico: si haces E₂ − E₁ y E₁ − E₂ al mismo tiempo, pierdes una ecuación.

## Un sistema entero
::: x − y + 2z = 5; 2x + y − z = 1; 3x − 2y + z = 4
? Uso la primera para borrar la x de las otras.
E₂ − 2E₁: 3y − 5z = −9
E₃ − 3E₁: y − 5z = −11
Intercambio para trabajar con y: y − 5z = −11
3y − 5z − 3(y − 5z) = −9 + 33, o sea, 10z = 24
z = 2,4; y = 12 − 11 = 1; x = 5 + 1 − 4,8 = 1,2
= (1,2; 1; 2,4)
:::

Comprueba en la segunda y la tercera: 2,4 + 1 − 2,4 = 1 y 3,6 − 2 + 2,4 = 4. Bien.

Consejo: si alguna ecuación empieza por **1x**, ponla la primera. Te ahorras fracciones.

## Solo los números
Puedes escribir solo los coeficientes en una tabla y separar los términos independientes. Es la **matriz ampliada**. Si falta una incógnita, pon un 0: es el error que más cuesta encontrar después.

## Cuando una fila se queda vacía
- 0 = 0: esa ecuación repetía información. Quedan dos para tres incógnitas: **infinitas** soluciones.
- «Cero igual a siete»: imposible. **Ninguna** solución.

Ejemplo con infinitas: x + y + z = 6 y y − z = 1. Llamo z = λ. Entonces y = 1 + λ y x = 5 − 2λ. Con λ = 0, (5, 1, 0); con λ = 2, (1, 3, 2). Todas valen. Dar solo una sería una respuesta incompleta.

## Qué significa en el espacio
Cada ecuación con tres incógnitas es un **plano**. Tres planos pueden cortarse en un punto (como el rincón de una habitación), en una recta (como las hojas de un libro abierto por el lomo) o no tener ningún punto común a los tres.

## Plantear
«Un cine vende 90 entradas: adultos a 9 €, jóvenes a 6 € y niños a 5 €. Recauda 610 €. Hay el doble de jóvenes que de niños.» a + j + n = 90; 9a + 6j + 5n = 610; j − 2n = 0.

Sustituyendo j = 2n: a = 90 − 3n y 810 − 27n + 17n = 610 → n = **20**, j = 40, a = 30. Sin definir con palabras qué es cada letra, el planteamiento no puntúa completo.

## Ajustar una parábola
Tres puntos determinan una parábola. Busca la que pasa por (1, 2), (2, 3) y (3, 8): cada punto da una ecuación en a, b y c. Resuelve por Gauss. Luego hazlo con la trayectoria de una pelota grabada en vídeo: toma tres fotogramas, mide y **predice** dónde caerá.
