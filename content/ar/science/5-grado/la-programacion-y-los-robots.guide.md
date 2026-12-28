## Instrucciones para un amigo robot
Thiago juega a ser robot. Abril le dice: «Hacé un sándwich». Thiago pone el paquete de pan entero arriba del queso.

—¡Eso no!
—Hice lo que dijiste —contesta el robot.

Una máquina no adivina. Necesita un **algoritmo**: pasos ordenados, claros y que terminan.

## Un algoritmo bueno
| Tiene que ser | Mal ejemplo | Mejor |
| preciso | «poné un poco de queso» | «poné 1 feta» |
| ordenado | cerrar y después poner el queso | queso, y recién ahí cerrar |
| con final | «revolvé» | «revolvé 20 veces» |

## Repetir sin aburrirse: el bucle
Para dibujar un cuadrado hay que avanzar y girar, avanzar y girar… cuatro veces. En vez de ocho órdenes:

- repetir 4 veces: avanzar 50 pasos; girar 90° a la derecha.

!robot 6 4 1,4,R F3 TL F2 goal=4,2 | Avanza 3, gira a la izquierda, avanza 2. ¿Llega a la meta?

::: ¿Cuánto gira en un hexágono?
? Para volver al punto de partida mirando igual, el robot gira en total 360°. ¿Cuánto gira en cada esquina de un hexágono?
Seis esquinas iguales.
360 : 6 = 60.
= Repetir 6 veces: avanzar, girar 60°.
:::

Regla: el giro es 360 dividido por la cantidad de lados. Comprobalo con el triángulo: da 120, no 60. El ángulo del giro es el de **afuera**.

## Decidir: el condicional
**Si** pasa algo, **entonces** hacé una cosa; **si no**, hacé otra.

- Si está lloviendo, entonces llevar paraguas; si no, llevar gorra.

En una pileta climatizada: si el agua está a menos de 27 °C, prender la caldera; si no, apagarla. Y eso se repite siempre: un condicional **adentro** de un bucle.

## Sentir, pensar, actuar
!flow flashlight=sensor:_mide ; bulb=programa:_decide ; ball=actuador:_se_mueve | Sin alguno de los tres, no es un robot.

| Robot | Sensor | Actuador |
| puerta del súper | detector de movimiento | motor que la abre |
| aspiradora | choque y distancia | ruedas y cepillo |
| riego automático | humedad de la tierra | válvula de agua |

Un autito a control remoto no es un robot: las decisiones las toma la persona.

## Robots que trabajan acá
En los tambos de Santa Fe hay ordeñadoras automáticas: la vaca entra sola, un sensor lee su caravana y un brazo coloca las pezoneras. En el campo, los drones sacan fotos para encontrar malezas. El satélite SAOCOM, hecho en la Argentina, mide la humedad del suelo desde el espacio.

## Encontrar el error
Los programas casi nunca salen a la primera. Buscar y arreglar errores se llama **depurar**:

1. Leé qué hizo y qué tenía que hacer.
2. Seguí los pasos uno por uno, con el dedo.
3. Cambiá **una** cosa.
4. Probá de nuevo.

Este programa quiere dibujar un cuadrado y dibuja una L: «repetir 2 veces: avanzar 50, girar 90°». ¿Qué cambiarías?

## Preguntas para conversar
Si una aplicación te recomienda videos, también sigue un algoritmo, hecho por personas. ¿Qué quiere lograr? ¿Te conviene a vos o a la empresa? Pensarlo es parte de aprender a programar.

## Tu turno: sin pantalla
En un piso de baldosas marcá salida, llegada y dos obstáculos. Escribí el algoritmo con las órdenes *avanzar*, *izquierda*, *derecha*. Otra persona lo sigue con los ojos tapados y alguien al lado para cuidarla. ¿Podés acortarlo con un bucle?
