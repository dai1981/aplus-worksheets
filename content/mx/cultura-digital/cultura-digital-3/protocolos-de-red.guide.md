## “¿Bueno?”
Contestas el teléfono: “¿Bueno?”. El otro dice “¿Está Laura?”. “Permítame”. Nadie inventó esas frases hoy: son un **protocolo**. Si alguien contestara recitando un poema, colgarías. Las computadoras también necesitan acordar quién habla primero, en qué orden y cómo se despiden.

## Cuatro capas, cuatro problemas
!pic mxd-capas | Cada capa le habla a su igual del otro lado y usa a la de abajo sin saber cómo trabaja.

| Capa | Resuelve | Protocolos |
| aplicación | qué se dice | HTTP, DNS, SMTP |
| transporte | que llegue completo | TCP, UDP |
| internet | por dónde va | IP |
| enlace | pasar bits al vecino | Ethernet, wifi |

Es como mandar una carta: tú escribes, el sobre lleva la dirección, la oficina decide la ruta y alguien maneja la camioneta. Si cambian la camioneta por un barco, tu carta no cambia.

## Un saludo de tres pasos
> A: “¿Me oyes?” (SYN) /
> B: “Te oigo, ¿y tú a mí?” (SYN-ACK) /
> A: “También.” (ACK)

Así empieza TCP. ¿Por qué no bastan dos? Porque B no sabría si su voz llega.

## Leer HTTP
```text
GET /museo/horario HTTP/1.1
Host: museo.example

HTTP/1.1 200 OK
Content-Type: text/html
```

| Código | Significa |
| 200 | aquí está |
| 301 | se mudó |
| 403 | no tienes permiso |
| 404 | no existe |
| 500 | el servidor falló |

::: ¿De quién es la culpa?
? Te sale 404 en una página y 500 en otra.
Los 4xx apuntan a la **petición**: quizá escribiste mal la dirección.
Los 5xx, al **servidor**.
= En la primera, revisa el enlace. En la segunda, espera; no puedes hacer nada.
:::

## La agenda de internet
Nadie memoriza 203.0.113.25. El DNS traduce el nombre. Si el DNS falla, parece que “no hay internet”, aunque la red funcione: tienes línea telefónica, pero perdiste la agenda.

## La S de HTTPS
Cifra lo que viaja y comprueba que el servidor es quien dice ser **en ese dominio**.

::: El candado del estafador
? `banco-segurito.example` tiene candado. ¿Puedes escribir tu clave?
El candado dice que la conversación va cifrada.
No dice que la otra persona sea honesta.
= No. Hablas en secreto… con el ladrón. Lee el dominio.
:::

## TCP y UDP
TCP confirma cada entrega. UDP manda y sigue. En un partido en vivo, prefieres perder un cuadro que ver el gol tres segundos tarde.

::: ¿Cuál usarías?
? a) Enviar tu título en PDF. b) Una llamada de voz. c) La posición de tu personaje en un juego.
a) Ni un bit puede faltar.
b) y c) Lo viejo ya no sirve.
= TCP, UDP, UDP.
:::

## Se acabaron los números
IPv4 usa 32 bits: 2³² son unos 4 300 millones de direcciones. Somos más de 8 000 millones de personas y tenemos varios aparatos. **IPv6** usa 128 bits: alcanza para darle miles de millones a cada grano de arena.

## Para no revolver
- Protocolo no es programa: Chrome y Firefox son distintos y hablan el mismo HTTP.
- “IP y TCP son lo mismo.” Uno lleva; el otro verifica.
- Un dominio y una página no son lo mismo: un dominio tiene muchas.

## Inventen un protocolo
Dos personas en extremos del patio, solo con linterna o banderas. Acuerden: cómo se empieza, cómo se manda cada letra, cómo se avisa “repite” y cómo se termina. Transmitan una palabra de seis letras. Luego otro equipo intenta usar **su** documento sin preguntarles. ¿Qué no estaba escrito?
