## El laboratorio de cómputo por dentro
Treinta computadoras, una impresora, un solo enlace a internet. ¿Cómo sabe la impresora que el trabajo es de la máquina 14? ¿Por qué se puede imprimir aunque se caiga internet?

!pic mxd-redinstituto | Sigue con el dedo el camino de una impresión y el de una búsqueda: solo la segunda cruza el router.

## Cada aparato, su oficio
| Aparato | Une | Mira |
| switch | equipos de la misma red | dirección MAC |
| router | redes distintas | dirección IP |
| punto de acceso | lo inalámbrico con el cable | radio |

El “módem” de casa es en realidad **varios en uno**: módem, router, switch y punto de acceso.

## Direcciones
La **MAC** viene de fábrica, como el número de serie. La **IP** depende de dónde estés, como un domicilio. El **DHCP** la presta automáticamente.

::: ¿Misma red?
? La máscara 255.255.255.0 dice que cuentan los tres primeros números. ¿Están en la misma red 192.168.1.20 y 192.168.1.200? ¿Y 192.168.2.20?
192.168.1 en los dos primeros.
192.168.2 en el tercero.
= Los dos primeros sí. Para hablar con el tercero hace falta un router.
:::

!bits 11000000 | 192 en binario. Cada número de la IP son 8 bits; por eso ninguno pasa de 255.

::: ¿Cuántos caben?
? En una red /26 quedan 6 bits para los equipos.
2⁶ = 64.
Se apartan dos: la de la red y la de difusión.
= 62 equipos. Suficiente para un laboratorio de 30, justo para dos.
:::

## Ancho de banda y latencia
Un tráiler lleno de discos de Tijuana a Cancún mueve muchísimos datos, pero tarda cuatro días: gran ancho de banda, pésima **latencia**.

| Actividad | Le importa más |
| bajar una película | ancho de banda |
| jugar en línea | latencia |
| videollamada | las dos |

::: Descarga
? 1.5 GB a 60 Mbit/s.
1.5 GB = 12 000 Mbit.
12 000 ÷ 60 = 200 s.
= 3 min 20 s, si nadie más usa la red.
:::

## Formas de conectar
!net S=90,80,Switch A=30,30 B=30,130 C=150,30 D=150,130 P=230,40 Q=330,40 R=230,130 T=330,130 S-A S-B S-C S-D P-Q Q-T T-R R-P P-T 360x170 | Estrella: si falla el switch, caen todos. Malla: si se corta un cable, hay otra ruta.

Más cables cuestan más y resisten más. A tener caminos de sobra se le llama **redundancia**. Un hospital la paga; una casa, no.

## Diagnóstico en tres preguntas
1. ¿Solo yo o todos? Si solo tú, es tu equipo.
2. ¿Abre la impresora o una carpeta de la red? Si sí, la red local vive.
3. ¿Otra página? Si ninguna, el problema está del router hacia afuera.

## Wifi con buen lugar
Las paredes gruesas, los espejos y el agua debilitan la señal. Pon el router alto, al centro de la casa y lejos del microondas. La banda de 2.4 GHz llega más lejos; la de 5 GHz es más rápida de cerca.

## Falsas pistas
- “Contraté 200 megas, entonces descargo 200 MB por segundo.” Son megabits: 25 MB.
- “Reiniciar es un truco.” Pide una IP nueva y limpia la memoria: tiene razón de ser.
- “El wifi público con contraseña es seguro.” Todos tienen la misma clave.

## Plano de red
Dibujen a escala la red ideal de su plantel: laboratorio, dirección, biblioteca. Indiquen aparatos, cables y puntos de acceso. Asignen rangos de IP a cada área. Después, otro equipo “rompe” un elemento con una X roja y dicen quién se queda sin servicio.
