## La robot que hizo un bocadillo
Hoy, la profe es un robot. Leo le dice: «Pon el queso en el pan». Ella pone el queso encima... de la bolsa de pan cerrada. ¡Toda la clase ríe! Un robot hace **exactamente** lo que le dices, no lo que querías decir.

Un **algoritmo** es una lista de pasos **ordenados, claros y con final**.

## Ordenar los pasos
1. Abrir la bolsa del pan.
2. Sacar dos rebanadas y ponerlas en el plato.
3. Colocar una loncha de queso sobre una rebanada.
4. Tapar con la otra rebanada.

Cambia el 3 y el 4 de sitio y el queso se queda fuera.

## Tres piezas para construir cualquier programa
| Pieza | Qué hace | Ejemplo |
| secuencia | un paso detrás de otro | avanza, gira, para |
| bucle | repite | repite 4 veces: palmada |
| condicional | elige | si llueve, coge el paraguas; si no, la gorra |

## Dibujar con bucles
Un robot con un rotulador debajo sigue estas órdenes:

```
repetir 4 veces
   avanzar 10 cm
   girar 90° a la derecha
```

Sale un cuadrado. Para una figura de lados iguales, los giros suman **una vuelta completa**: 360°.

::: ¿Y un hexágono?
? Queremos seis lados de 5 cm. ¿Qué escribimos?
Seis lados: repetir 6 veces.
El giro es 360 : 6 = 60 grados.
= repetir 6 veces: avanzar 5, girar 60°.
:::

Sin bucle serían doce órdenes. Con bucle, tres líneas. Y si quieres lados más largos, cambias **un solo** número.

## ¿Qué lleva un robot?
!pic es-robot | Un explorador con cámara, antena y brazo.

- **Sensores**: notan cosas. Luz, distancia, temperatura, contacto.
- **Procesador**: sigue el programa y decide.
- **Actuadores**: hacen cosas. Motores, luces, altavoces.

Un aspirador robot choca con una silla: el sensor avisa, el programa decide girar y los motores giran.

## Cazar el error
A un fallo del programa se le llama *bug*, «bicho» en inglés. **Depurar** es buscarlo. El método:
- ejecuta paso a paso;
- mira en qué línea pasa algo raro;
- cambia **una cosa**;
- vuelve a probar.

El fallo más corriente es repetir una vez de más o de menos.

## Pantallas con cabeza
Un programa hace lo que alguien ha decidido. Los juegos que no acaban nunca están pensados así a propósito. Tú también puedes poner una condición: «si suena la alarma, cierro». Y no des tu nombre completo, tu dirección ni fotos a desconocidos.

## Falsas alarmas
«Un ordenador piensa». Sigue instrucciones, muy deprisa. «Un robot tiene forma de persona». La mayoría son brazos en fábricas. «Un algoritmo es cosa de ordenadores». La receta de las croquetas es uno.

## Programa a tu familia
Dibuja en el suelo una cuadrícula con cinta. Coloca dos obstáculos y un tesoro. Escribe el programa con flechas: ↑ avanza, → gira a la derecha, ← gira a la izquierda. Otra persona lo ejecuta **sin ayudar**. ¿Ha llegado? Si no, depura.
