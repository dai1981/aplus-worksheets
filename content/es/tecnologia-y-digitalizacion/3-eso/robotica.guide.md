## Percibir, decidir, actuar

Una puerta de supermercado te ve llegar, decide que estás cerca y se abre. Una batidora no: gira mientras pulsas, haya o no fruta. La primera se parece a un robot; la segunda es solo una máquina.

!cycle leer sensores ; decidir ; mover actuadores ; el mundo cambia | El ciclo se repite muchas veces por segundo.

La clave es la última casilla: lo que hace el robot **cambia lo que medirá después**. Se llama realimentación.

## Sentidos y músculos

| Sensor | Mide |
| ultrasonidos | distancia, con el eco |
| fotorresistencia (LDR) | cantidad de luz |
| infrarrojo | línea negra o blanca |
| pulsador | contacto: sí o no |

Los actuadores más usados en clase son el LED, el zumbador, el motor de corriente continua (gira sin parar) y el **servomotor**, que se coloca en un ángulo exacto, normalmente entre 0° y 180°.

## Analógico y digital

Un pulsador solo dice 0 o 1. La luz, en cambio, tiene infinitos matices. En una placa tipo Arduino UNO, una entrada analógica convierte de 0 a 5 V en un número **entre 0 y 1023**.

::: Leer un voltaje
? En esa placa la lectura es 341. ¿Cuántos voltios son, más o menos?
341 es la tercera parte de 1023.
La tercera parte de 5 V son unos 1,67 V.
= Alrededor de 1,67 V
:::

## Cómo oye las distancias

El sensor de ultrasonidos emite un chillido que no oímos y espera el eco. El sonido recorre unos 343 metros por segundo, o sea, 0,0343 cm por microsegundo. Pero va **y vuelve**, así que hay que dividir entre dos.

```py
tiempo = 1000
distancia = tiempo * 0.0343 / 2
print(round(distancia, 1), "cm")
---
17.1 cm
```

Los murciélagos y los delfines usan el mismo truco. Falla con cojines, que se tragan el sonido, y con paredes inclinadas, que lo mandan a otro sitio.

## Un siguelíneas sin misterio

Dos sensores miran el suelo, uno a cada lado de la línea negra.

!cells izq der acción / blanco blanco recto / negro blanco izquierda / blanco negro derecha / negro negro parar noidx | Cuatro combinaciones, cuatro decisiones. No queda ningún caso sin respuesta.

Escribir la tabla antes que el código evita el fallo típico: que el robot se encuentre en una situación en la que nadie pensó.

```blocks
repetir siempre
  si izq = negro entonces
    girar a la izquierda
  si no
    si der = negro entonces
      girar a la derecha
    si no
      avanzar
```

¿Qué hace este programa si los **dos** ven negro? Gira a la izquierda. La tabla pedía parar: falta comprobar ese caso el primero.

## Dibujar con giros

Para trazar un polígono regular, el robot gira en cada vértice 360° entre el número de lados. Un cuadrado, 90°. Un hexágono, 60°. Un triángulo, **120°** y no 60°: gira lo que se desvía, no el ángulo de dentro.

## Cuando no se mueve

Antes de culpar al código, revisa en este orden: pilas, cables, pines y, por último, programa. Dos costumbres ahorran tardes enteras: probar **cada pieza por separado** con un programa de tres líneas y simular el circuito antes de montarlo. Y una norma de seguridad: se desconecta la alimentación antes de cambiar un cable, y el LED lleva siempre su resistencia.

## Robot humano

Uno de vosotros se venda los ojos y hace de robot. Dos compañeros son sus sensores y solo pueden decir «cerca» o «lejos». Otro ha escrito el programa en una hoja y lo lee sin improvisar. Cruzad el aula con tres obstáculos. Si choca, no se cambia al robot: se cambia el **programa**. Contad cuántas versiones han hecho falta.
