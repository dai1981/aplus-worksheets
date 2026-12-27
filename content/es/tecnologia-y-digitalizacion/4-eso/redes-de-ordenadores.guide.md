## El plano del instituto

Imagina que te encargan la red de un centro nuevo: tres aulas de informática, secretaría y wifi para todos. Antes de comprar nada, hay que saber qué hace cada caja.

!net Internet=40,40 Router=130,40 Switch=220,40 Aula=320,20 Secretaría=315,70 Wifi=220,130 Internet-Router Router-Switch Switch-Aula Switch-Secretaría Switch-Wifi 370x165 | Una red en estrella: todo pasa por el switch.

- **Switch**: reparte dentro de casa. Aprende qué equipo está en cada boca y entrega los datos solo a quien los espera.
- **Router**: abre la puerta a otras redes. Decide por dónde sale cada paquete.
- **Punto de acceso**: convierte el cable en ondas.

En tu casa las tres cosas vienen dentro de la misma caja, y por eso solemos llamarla «el router».

## Dos direcciones por aparato

La dirección **MAC** viene grabada de fábrica, como el número de bastidor de un coche. La **IP** depende de la red en la que estés, como el número de habitación de un hotel. El switch se fija en la primera; el router, en la segunda.

¿Y quién asigna las habitaciones? El recepcionista: el servicio **DHCP**. Sin él habría que escribir la dirección a mano en cada móvil y, si dos coincidieran, ninguno funcionaría bien.

## Cuántos caben

La máscara reparte los 32 bits de una dirección entre la red y el equipo. En una /24, 24 bits son de la red y quedan 8.

::: Dividir una red
? Queremos separar profesores y alumnos partiendo una /24 en dos /25. ¿Cuántos equipos caben en cada mitad?
Quedan 32 − 25 = 7 bits para equipos: 2⁷ = 128 direcciones.
Se restan 2: la de la red y la de difusión.
= 126 equipos en cada mitad
:::

Compruébalo para otros tamaños:

```py
for p in [24, 25, 26, 30]:
    print("/" + str(p), 2 ** (32 - p) - 2)
---
/24 254
/25 126
/26 62
/30 2
```

Separar redes no es un capricho: si un portátil de alumnos se infecta, el problema no salta a los expedientes de secretaría.

## Ancho de banda y latencia no son lo mismo

Un camión cargado de discos duros cruza España con muchísima información: enorme ancho de banda y una latencia de nueve horas. Una bombilla que se enciende y se apaga manda poquísimo, pero al instante.

| Actividad | Lo que más importa |
| descargar una película | ancho de banda |
| jugar en línea | latencia baja |
| videollamada | las dos cosas |

Contratar más megas no arregla un juego que va a tirones si el problema es el retraso del wifi.

## Cable o wifi

El wifi de **2,4 GHz** llega lejos y atraviesa mejor las paredes, pero es más lento y lo usan también los vecinos. El de **5 GHz** corre más y se apaga antes. El cable gana en estabilidad. Regla práctica: lo que no se mueve, por cable; lo que se mueve, por aire.

## Que falle algo y no pase nada

Una red **redundante** tiene caminos de repuesto. En la estrella del dibujo hay un punto débil evidente: si muere el switch, se apaga todo. Añadir un segundo cuesta dinero. ¿Merece la pena? En un instituto, quizá no; en un hospital, sin duda. **Escalable** significa que mañana se pueden añadir dos aulas sin empezar de cero.

## Diagnóstico en cuatro órdenes

1. ¿Tengo dirección IP? (*ipconfig* o *ip a*)
2. ¿Contesta el router? (*ping* a su dirección)
3. ¿Contesta algo de fuera?
4. ¿Contesta por su **nombre**?

Si falla solo la cuarta, el sospechoso es el DNS. Se avanza de dentro afuera y así nunca se busca a ciegas.

## Proyecto: presupuesto de una red

Dibuja el plano de tu casa o de un local de tu barrio. Marca dónde pondrías el router, qué iría por cable y dónde harían falta más puntos de acceso. Calcula cuántas direcciones necesitas contando móviles, tele, consola y aparatos que aún no tienes. Busca precios y justifica cada compra en una frase. Intercambiad los proyectos y buscad el **punto único de fallo** del otro.
