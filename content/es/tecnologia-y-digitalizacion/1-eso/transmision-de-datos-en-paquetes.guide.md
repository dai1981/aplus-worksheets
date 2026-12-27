## Un armario por correo

Quieres mandar un armario de Cádiz a Gijón. Entero no cabe en ninguna furgoneta. Solución: lo desmontas, numeras las cajas y pones la dirección en todas. Unas van por Salamanca y otras por Madrid. En Gijón se ordenan por número y se monta.

Internet hace justo eso con cada mensaje, cada foto y cada vídeo.

## Lo que lleva escrito cada caja

!cells de para 3/8 datos noidx | Origen, destino, número de paquete y un trocito del mensaje.

| Dato | Para qué sirve |
| dirección de destino | los routers saben hacia dónde ir |
| dirección de origen | se puede contestar |
| número de secuencia | se puede ordenar y ver si falta alguno |

Los números hacen dos trabajos. El evidente es ordenar. El otro es **notar los huecos**: si llegan 1, 2, 4 y 5, falta el 3. Se vuelve a pedir ese, no todo el mensaje.

## ¿Cuántos paquetes salen?

Se divide el tamaño entre lo que cabe en cada uno. Si sobra algo, hace falta un paquete más, aunque vaya casi vacío.

::: Una redacción
? Un texto de 7300 bytes viaja en paquetes de 1500 bytes de datos. ¿Cuántos se envían? ¿Cuánto lleva el último?
1500 × 4 = 6000, y aún quedan 1300 bytes.
El quinto paquete lleva esos 1300.
= 5 paquetes; el último, con 1300 bytes
:::

En Python, el truco es sumar uno solo si hay resto:

```py
t = 7300
p = t // 1500
if t % 1500 > 0:
    p = p + 1
print(p)
---
5
```

## Bits por segundo, bytes por archivo

Las compañías anuncian la velocidad en **megabits** por segundo (Mbit/s). Los archivos se miden en **megabytes** (MB). Un byte son 8 bits, así que hay que multiplicar por 8 antes de dividir.

::: Descargar un juego
? El juego ocupa 600 MB. La conexión es de 100 Mbit/s. ¿Cuánto tarda como mínimo?
600 × 8 = 4800 Mbit
4800 : 100 = 48
= 48 segundos
:::

Olvidar el 8 daría 6 segundos: demasiado bonito. En la realidad suele tardar algo más, porque otros usan la misma red y cada paquete lleva también sus etiquetas.

## ¿Y por qué no todo de golpe?

Imagina una carretera de un solo carril. Si un vídeo enorme la ocupara entera, tu mensaje de «ya llego» esperaría media hora. Con paquetes, los trozos de unos y otros se van intercalando.

!cells A A B A C B A C noidx | Tres conversaciones comparten el mismo cable por turnos.

Hay otra ventaja. Si una excavadora corta un cable, los paquetes siguientes toman otro camino. El mensaje llega igual.

## Cuando perder un paquete da igual

En un correo no puede faltar ni una letra: se espera a que lleguen todos. En una **videollamada** es distinto. Si se pierde un trozo de sonido de hace dos segundos, pedirlo otra vez no sirve de nada. Se sigue adelante, y tú notas un pequeño corte.

## Juego para el patio

Escribid una frase secreta y partidla en papelitos de cuatro letras, numerados. Tres compañeros hacen de routers y los entregan en el orden que quieran. Uno de ellos «pierde» un papel. Quien recibe debe pedir solo el que falta y leer la frase. Repetidlo sin números. Veréis enseguida cuál era la información más valiosa.
