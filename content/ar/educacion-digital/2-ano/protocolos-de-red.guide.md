## Hablar por radio en la Antártida
En la Base Esperanza, por radio, nadie habla encima del otro. «Esperanza para Marambio, cambio.» «Adelante Esperanza, cambio.» Decir **cambio** no agrega información: es una **regla** para que la conversación funcione. Eso es un protocolo.

Cuando tu navegador pide una página, sigue reglas igual de estrictas: quién empieza, cómo se saluda, qué hacer si no contestan.

## Cuatro capas que se ayudan sin conocerse
!pic ard-capas | Cada capa usa a la de abajo y le sirve a la de arriba.

| Capa | Se ocupa de | En una encomienda sería |
| aplicación | el contenido | la carta |
| transporte | que llegue todo | contar las cajas |
| internet | la dirección | el código postal |
| enlace | el tramo físico | el camión |

La ventaja: podés pasar de cable a wifi y el navegador ni se entera. Cambió el camión, no la carta.

## TCP o UDP
**TCP** confirma cada pedazo: páginas, archivos, mensajes. **UDP** manda y no espera respuesta: juegos, llamadas, transmisiones en vivo.

¿Por qué alguien elegiría el que no avisa? En una videollamada, un pedazo de voz repetido dos segundos tarde es peor que un silencio.

TCP arranca con un saludo de tres pasos:

!flow bird=¿me_escuchás? ; owl=sí,_¿y_vos? ; bird=sí,_empiezo | SYN, SYN-ACK, ACK. Recién ahí viajan los datos.

## Nombres para personas, números para máquinas
Escribís `planetario.example`. Los routers solo entienden números como 203.0.113.20. El **DNS** es la agenda.

::: ¿Válida o no?
? ¿Cuáles son direcciones IPv4? 192.168.0.300 · 10.0.0.1 · 172.16.5 · 200.45.191.35
Cuatro números, cada uno de 0 a 255 (8 bits).
300 se pasa. A la tercera le falta uno.
= La segunda y la cuarta.
:::

IPv4 da unos 4300 millones de direcciones: menos que personas en el planeta. Por eso avanza **IPv6**, con 128 bits.

192.168.x.x y 10.x.x.x son **privadas**: se repiten en todas las casas y no salen a internet. Lo que se ve desde afuera es la de tu router.

## El candado, sin exagerar
**HTTPS** cifra la conversación y comprueba que hablás con ese dominio. No dice que el dueño sea honesto. Un estafador también puede conseguir un candado para `tubanko.example`.

Regla: candado **y** dominio bien leído, de derecha a izquierda. En `correo.tubanco.example.premios.test`, el que manda es **premios.test**.

## Seguir una visita
```text
1  DNS     ¿dónde está planetario.example?     -> 203.0.113.20
2  TCP     saludo de tres pasos
3  TLS     acuerdan una clave
4  HTTP    GET /horarios                        -> 200 OK
```

Los códigos de respuesta también son protocolo: 200 está bien, 301 se mudó, 404 no existe, 500 se rompió el servidor. El 404 **no** significa que tu internet ande mal: alguien te contestó.

## Dos mitos
«Sin DNS no hay internet.» Hay: con la IP a mano, algunas cosas andan.
«El modo incógnito oculta mi IP.» Solo evita guardar el historial **en tu equipo**.

## Inventá un protocolo
En parejas, espalda con espalda, transmitan un dibujo de 5 × 5 cuadraditos con golpes en la mesa. Antes, acuerden por escrito: cómo se empieza, qué es un 1 y qué un 0, cómo se termina una fila y qué hacer si el otro no entendió. Prueben. ¿Qué regla les faltó? Agréguenla y repitan.
