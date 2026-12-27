## Dos preguntas, dos herramientas
*Tengo 24 naranjas y 36 mandarinas; quiero bolsas idénticas sin que sobre nada. ¿Cuál es el mayor número de bolsas?* → **MCD**.

*Un camión pasa cada 24 minutos y otro cada 36. Acaban de coincidir. ¿Cuándo vuelven a hacerlo?* → **mcm**.

En la primera **partes**; en la segunda **esperas**.

## Los ladrillos primos
| 24 | 2 | | 36 | 2 |
| 12 | 2 | | 18 | 2 |
| 6 | 2 | | 9 | 3 |
| 3 | 3 | | 3 | 3 |
| 1 | | | 1 | |

24 = 2³ × 3 y 36 = 2² × 3². Los ladrillos que **comparten**: 2² × 3 = 12, el MCD. Los necesarios para construir **cualquiera** de los dos: 2³ × 3² = 72, el mcm.

12 bolsas (2 naranjas y 3 mandarinas cada una); 72 minutos de espera.

## Una comprobación preciosa
MCD × mcm = producto de los dos números. 12 × 72 = 864 y 24 × 36 = 864. Así, con uno encuentras el otro.

## Reconocer divisores sin dividir
| Entre | Señal | 7 260 |
| 4 | las dos últimas cifras | 60: sí |
| 6 | par y múltiplo de 3 | suma 15: sí |
| 8 | las tres últimas | 260: no |
| 9 | suma múltiplo de 9 | 15: no |
| 11 | alternar + y − | 7 − 2 + 6 − 0 = 11: sí |

¿Por qué funciona el del 3? Porque 10, 100 y 1 000 siempre dejan residuo 1 al dividir entre 3; cada cifra aporta solo su propio valor.

## ¿Es primo 97?
No pruebes hasta 96. Prueba primos hasta que su cuadrado se pase: 2, 3, 5, 7. Como 11² = 121 ya es mayor que 97 y ninguno lo dividió, es primo.

::: Tres ciclos
? Tres semáforos se ponen en verde cada 40, 50 y 60 segundos. Coinciden ahora. ¿Cuándo otra vez?
40 = 2³ × 5; 50 = 2 × 5²; 60 = 2² × 3 × 5.
mcm = 2³ × 3 × 5² = 600.
= A los 600 segundos: 10 minutos
:::

## El método de Euclides
Para números grandes hay un atajo de hace más de 2 000 años: divide, y sigue con el divisor y el residuo. MCD(252, 198): residuo 54; 198 y 54, residuo 36; 54 y 36, residuo 18; 36 y 18, residuo 0. El último residuo distinto de cero, **18**, es la respuesta. Ni un solo factor primo.

## Coprimos
8 y 15 no son primos, pero no comparten ladrillos: MCD = 1. Se llaman *primos entre sí* y su mcm es el producto, 120.

## Cigarras y números primos
En algunas partes de América del Norte hay cigarras que salen cada 13 o cada 17 años. Si un depredador tiene ciclo de 4 años, ¿cada cuánto coincide con las de 13? ¿Y con unas imaginarias de 12? Hagan una tabla con depredadores de 2, 3, 4, 5 y 6 años. Una hipótesis dice que un ciclo primo reduce los encuentros. ¿Su tabla la apoya? Escriban qué más habría que investigar para estar seguros.
