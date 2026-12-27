## Preguntar por el vecindario
Una función puede no tener valor en un punto y, aun así, comportarse de maravilla alrededor. El límite pregunta: **¿a qué altura llegarías si caminas hacia allá?**, no “¿hay piso exactamente ahí?”.

f(x) = {x² − 9//x − 3} en x = 3 no existe. Pero:

| x | 2.9 | 2.99 | 3.01 | 3.1 |
| f(x) | 5.9 | 5.99 | 6.01 | 6.1 |

Por los dos lados, 6. Es la recta x + 3 con un hoyito en (3, 6).

## ¿Se vale cancelar?
(x − 3)(x + 3) ÷ (x − 3): cancelar divide entre x − 3, prohibido si x = 3. Pero en el límite x **se acerca** a 3 y nunca es 3. Por eso se vale. Sigue escribiendo “lím” hasta el renglón donde sustituyes.

## El límite como desafío
Alguien dice: “Quiero que f(x) quede a menos de 0.01 de 6”. Tú contestas: “Toma x a menos de 0.01 de 3”. “¿Y a menos de una millonésima?” También puedes. Si ganas **siempre**, sin importar la exigencia, el límite es 6. Esa es la definición formal contada como juego.

## Qué hacer según lo que salga
| Al sustituir | Significa | Haz |
| un número | listo | es el límite |
| {0/0} | falta información | factoriza, racionaliza |
| número ÷ 0 | se dispara | revisa signos por cada lado |
| ∞ ÷ ∞ | compite el crecimiento | divide entre la mayor potencia |

::: Con raíz
? lím x→0 {√(x + 4) − 2//x}
Multiplica arriba y abajo por √(x + 4) + 2.
Arriba: x + 4 − 4 = x. Se cancela con la x de abajo.
Queda {1//√(x + 4) + 2}.
= {1/4}
:::

## Por la izquierda y por la derecha
Una tarifa: $15 hasta 5 km y $20 más allá. Al acercarte a 5 por la izquierda, 15; por la derecha, 20. No coinciden: **no hay límite** en 5. Para funciones por tramos calcula siempre los dos.

## Límites que no existen, tres maneras
1. Saltan (la tarifa).
2. Se disparan: {1//x²} en 0. Se escribe ∞, que describe *cómo* no existe.
3. Oscilan sin decidirse: sen({1/x}) cerca de 0.

## Al infinito
{3x² + 5x//2x² − 7}: con x = 1 000, los términos 5x y −7 son migajas junto a los cuadrados. Límite {3/2}. Regla: grado menor arriba → 0; iguales → cociente de coeficientes; mayor arriba → sin límite finito.

Aplicación: el costo por pieza {800 + 15q//q} tiende a 15 cuando se produce muchísimo.

## Un límite famoso
{sen x//x} cuando x → 0, en radianes. Con x = 0.1: 0.99833. Con 0.01: 0.99998. Tiende a **1**. De él sale la derivada del seno. En grados daría otro número: pon la calculadora en radianes.

## Cuidado con las tablas
Una tabla sugiere; no demuestra. Elige valores mal y te engaña: sen({π//x}) en x = 0.1, 0.01, 0.001 da siempre 0, y sin embargo el límite no existe.

## Persecución de un número
Cada equipo escribe en secreto una función con hoyo, usando (x − a) arriba y abajo. Otro equipo puede pedir valores: “¿cuánto vale en 1.9?”, hasta **cuatro** preguntas, y debe adivinar el límite. Después lo comprueba factorizando. Agreguen una ronda con funciones por tramos que tengan salto. ¿Qué preguntas convienen para descubrirlo pronto?
