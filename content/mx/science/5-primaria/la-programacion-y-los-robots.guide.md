## Pedro es un robot
En el patio, Pedro cierra los ojos y obedece al pie de la letra. “Camina”, le dicen... y no para nunca, porque nadie dijo cuántos pasos. Programar es eso: dar instrucciones **claras, completas y en orden**.

## Un algoritmo para hacer un licuado
1. Pon una taza de leche en la licuadora.
2. Agrega un plátano pelado.
3. Pon la tapa.
4. Licúa 30 segundos.
5. Sirve.

Cambia el paso 3 por el 4 y tendrás leche en el techo. El orden importa.

## Las tres piezas de cualquier programa
| Pieza | Significa | Ejemplo |
| secuencia | una cosa tras otra | avanza, gira, avanza |
| ciclo o bucle | repetir | repetir 4 veces |
| condicional | decidir | si hay pared, gira |

!robot 5 4 1,4,U F2 TR F2 goal=3,2 | Avanza dos, gira a la derecha y avanza dos más.

::: Un hexágono
? Un hexágono tiene 6 lados iguales. Una vuelta completa son 360°. ¿Qué programa lo dibuja?
Se repite 6 veces.
Cada giro: 360 ÷ 6 = 60.
= Repetir 6 veces: avanzar 10 y girar 60°.
:::

La misma cuenta sirve para otros: triángulo, 360 ÷ 3 = 120°; cuadrado, 360 ÷ 4 = 90°.

## Sentir, decidir, actuar
!pic mx-robot | Los sensores reciben información; los actuadores hacen algo.

!flow bulb=sensor ; paper=programa ; car=motor | Un robot repite este camino muchas veces por segundo.

El semáforo inteligente, la lavadora y el elevador también lo hacen. No todos los robots tienen forma de persona.

## Un riego que se piensa solo
En un invernadero de Sinaloa, el programa podría decir:

- medir la humedad;
- **si** es menor de 30, abrir la llave 5 minutos;
- **si no**, esperar una hora;
- volver a empezar.

::: ¿Se abre la llave?
? A las 8 la humedad es 42. A las 9 es 33. A las 10 es 28. ¿Cuándo riega?
42 no es menor que 30.
33 tampoco.
28 sí.
= A las 10.
:::

## Buscar el error: depurar
Un **bug** es un error. Nadie programa perfecto a la primera. Para encontrarlo:
1. lee el programa paso a paso, como Pedro;
2. di qué esperabas y qué pasó;
3. cambia una sola cosa;
4. prueba otra vez.

## Los robots no lo saben todo
Una máquina sigue lo que alguien escribió o los datos con que la entrenaron. Si los datos son malos, se equivoca. Las decisiones importantes las revisan personas. Y tus datos (nombre, dirección, fotos) no se dan a cualquier aplicación.

## Quién hace estas cosas
En México hay equipos de niñas, niños y jóvenes que compiten en torneos de robótica. También se usan robots para revisar tuberías, ayudar en cirugías o explorar bajo el agua.

## Sin computadora
Dibujen una cuadrícula de 6 × 6 en el piso. Pongan un “tesoro” y tres obstáculos. Un equipo escribe el programa con flechas; otro lo ejecuta sin preguntar nada. ¿Llegó? Si no, depuren. Después, acórtenlo usando un “repetir”.
