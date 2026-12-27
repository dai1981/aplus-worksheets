## Hablar por turnos

Al llamar por teléfono dices «¿sí?», la otra persona dice quién es, habláis y os despedís. Nadie os lo ha escrito, pero los dos conocéis las reglas. Si uno contestara en morse, no habría conversación.

Entre ordenadores no hay sentido común. Las reglas se escriben hasta el último detalle, y cada conjunto de reglas es un **protocolo**. Gracias a ellos, un móvil coreano pide una página a un servidor finlandés y se entienden.

## Un edificio de cuatro plantas

Cada protocolo se ocupa de una parte y confía en los de abajo.

| Planta | Pregunta que resuelve | Ejemplo |
| aplicación | ¿qué quiero? | HTTP, DNS |
| transporte | ¿ha llegado todo? | TCP |
| internet | ¿a qué dirección? | IP |
| enlace | ¿por cable o por aire? | Ethernet, wifi |

La ventaja: si mañana cambias el cable por wifi, solo cambia la planta baja. La página web ni se entera.

## La dirección, en cuatro números

Una dirección IPv4 tiene cuatro números separados por puntos, cada uno entre **0 y 255**. ¿Por qué 255? Porque cada uno se guarda en 8 bits, y ocho unos valen eso.

!bits 11000000 | 128 + 64 = 192: el primer número de muchas redes de casa, como 192.168.1.20.

La **máscara** dice qué parte es la calle y qué parte, el portal. Con /24, los tres primeros números son la red.

::: ¿Vecinos o no?
? ¿Están en la misma red /24 los equipos 192.168.1.20, 192.168.1.77 y 192.168.2.20?
Se comparan los tres primeros números.
Los dos primeros coinciden: 192.168.1
El tercero es 192.168.2
= Los dos primeros sí; el tercero está en otra red y necesita un router
:::

Con tantos aparatos, las direcciones IPv4 se han quedado cortas. La versión nueva, **IPv6**, es mucho más larga y usa también letras.

## La agenda que nadie ve

Las personas recordamos nombres; las máquinas, números. El **DNS** hace de traductor. Si se cae, internet parece rota aunque los cables estén perfectos: tienes a quién llamar y has perdido la agenda.

## TCP, el cartero que pide firma

!net Tú=60,40 Servidor=300,40 Tú>Servidor:¿hablamos? 360x90 | Y contesta: «te oigo, ¿me oyes tú?». Con un tercer mensaje, «sí», empieza la conversación.

Después cada trozo recibido se confirma. Si pasa un tiempo sin confirmación, se vuelve a mandar. Es seguro y algo más lento. En una llamada de voz se prefiere otro protocolo, **UDP**, que no espera firmas: mejor un pequeño corte que un retraso.

## HTTP y su primo con candado

Un navegador pide con **GET** y el servidor contesta con un código de tres cifras:

- **200**: aquí lo tienes.
- **301**: se ha mudado a otra dirección.
- **404**: eso no existe.
- **500**: el fallo es mío, no tuyo.

La primera cifra ya cuenta lo principal. Los que empiezan por 4 son culpa de la petición; los que empiezan por 5, del servidor.

**HTTPS** hace lo mismo con los datos cifrados. Quien mire el wifi de la cafetería verá con qué sitio hablas, no lo que le dices. Pero el candado no juzga al dueño: una web falsa también puede tenerlo.

## Teatro de protocolos

Repartid papeles: un navegador, un DNS, un router y un servidor. El navegador solo sabe el nombre de la página. Representad la conversación completa con papelitos. Luego repetidla con averías: el DNS no contesta, el servidor no tiene la página, se pierde un paquete. ¿Qué ve el usuario en cada caso?
