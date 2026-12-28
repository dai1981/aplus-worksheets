## Un brazo impreso en 3D
Gino Tubaro era un adolescente de Buenos Aires cuando empezó a imprimir manos en 3D para chicos que habían nacido sin una. Cuestan una fracción de una prótesis comercial y, como el diseño es abierto, cualquiera puede mejorarlas. Un robot no es solo un muñeco de metal: es algo que **siente, decide y actúa**.

!pic ard-robot | Nombrá primero cuáles perciben y cuáles actúan.

## El ciclo que nunca termina
!chart Inicio ; /Leer_sensores ; ?distancia_<_15 => Frenar_y_girar => Avanzar ; Volver_a_leer | Sentir, decidir, actuar. Muchas veces por segundo.

Si el ciclo es lento, el robot reacciona tarde. A 40 cm/s y leyendo dos veces por segundo, entre lectura y lectura avanza 20 cm **a ciegas**.

## Medir con sonido
El sensor de ultrasonido grita y espera el eco. Sabe cuánto tardó; la distancia la calculás vos.

::: Del eco a la distancia
? El eco vuelve a los 0,006 s. El sonido va a 340 m/s. ¿A qué distancia está la pared?
340 · 0,006 = 2,04 m recorridos.
Fue **y volvió**: se divide por 2.
= 1,02 m. Olvidar la mitad hace que el robot crea que tiene el doble de lugar.
:::

Una cortina absorbe el sonido y una pared en diagonal lo desvía: el sensor dice «no hay nada». Ningún sensor dice la verdad completa.

## Decidir con umbrales
```py
def decidir(d):
    if d < 15:
        return "frenar y girar"
    elif d < 40:
        return "ir despacio"
    return "avanzar"

for d in [90, 32, 11]:
    print(d, "cm:", decidir(d))
---
90 cm: avanzar
32 cm: ir despacio
11 cm: frenar y girar
```

## El termostato nervioso
Un ventilador que se prende a los 28° y se apaga a los 28° va a prender y apagar sin parar. Solución: **dos** umbrales. Se prende a 29, se apaga a 26. Se llama **histéresis** y está en todas las heladeras.

## Seguir una línea
Dos sensores de luz, uno a cada lado de una cinta negra.

| Izquierdo | Derecho | Acción |
| blanco | blanco | seguir |
| negro | blanco | girar a la izquierda |
| blanco | negro | girar a la derecha |
| negro | negro | frenar: hay un cruce |

La tabla cubre las **cuatro** combinaciones. Si falta una, ahí se va a perder el robot.

!robot 6 4 1,4,U F2 TR F3 TL F1 goal=4,1 wall=2,3 | Dos para arriba, giro a la derecha, tres, giro a la izquierda, una.

## La placa
!pic ard-placa | Las patas digitales dicen sí o no; las analógicas leen valores intermedios.

Un LED lleva siempre una **resistencia**. Un motor no se conecta directo a una pata: pide más corriente de la que la placa puede dar y la quema. Va con un controlador de motor y su propia pila. Y nunca se trabaja con 220 V.

## Robots en serio
En los tambos argentinos hay robots que ordeñan. En la Puna, vehículos que miden suelos. En el quirófano, brazos que el médico guía. ¿Qué tienen en común? Alguien pensó qué hacer **cuando fallan**: un botón rojo de parada que no depende del programa.

## Probar por partes
Primero el sensor solo, mostrando números. Después el motor solo. Recién al final, todo junto. Muchísimos problemas son cables flojos: antes de culpar al código, tocá los contactos.

## Robot humano
Una persona es el robot y tres hacen de sensores: solo pueden decir un número. Otra lee la tabla de decisiones en voz alta. Crucen el aula esquivando mesas. ¿Qué situación no estaba en la tabla? Agréguenla. Discutan qué tendría que hacer si un sensor **deja de hablar**.
