## La red de la feria de ciencias
Hay que conectar doce computadoras, una impresora y el proyector en el gimnasio, para el sábado. Hay un solo cable que llega con internet. ¿Qué se compra? ¿Qué se configura? Con esta unidad podés armar el plan completo.

!pic ard-redinstituto | Seguí el camino de una impresión y el de una búsqueda. Solo la segunda cruza el router.

## Quién hace qué
| Aparato | Trabajo |
| switch | une equipos de la **misma** red |
| router | une redes **distintas** |
| punto de acceso | convierte cable en wifi |
| módem | habla con el proveedor |

En casa, una sola cajita hace los cuatro trabajos. Por eso cuesta distinguirlos.

## La IP y su máscara
Una dirección tiene dos partes, como un teléfono: el código de área y el número. La **máscara** dice dónde se corta.

::: ¿Están en la misma red?
? 192.168.10.25 /24 y 192.168.11.40 /24.
/24: los primeros 24 bits (tres números) son la red.
192.168.10 y 192.168.11 son distintas.
= No. Para hablarse necesitan un router, aunque estén en la misma mesa y enchufadas al mismo switch.
:::

!bits 11000000 | 192 en binario. Cada número de la IP ocupa 8 bits; por eso ninguno pasa de 255.

```py
for bits in [24, 26, 28, 30]:
    print("/%d:" % bits, 2 ** (32 - bits) - 2, "equipos")
---
/24: 254 equipos
/26: 62 equipos
/28: 14 equipos
/30: 2 equipos
```

Se restan dos: la primera dirección nombra a la red y la última es para hablarles a todos (**difusión**).

Para la feria hacen falta 14 equipos. ¿Alcanza /28? Justo, y sin lugar para el router. Conviene /27, con 30.

## Que las reparta otro
Cargar catorce direcciones a mano es la receta para repetir una. **DHCP** las presta automáticamente. La impresora, en cambio, conviene que tenga una **fija**: si cambia, nadie la encuentra.

## Formas de conectar
!net S=90,85,Switch A=30,30 B=30,140 C=150,30 D=150,140 P=230,40 Q=330,40 R=230,130 T=330,130 S-A S-B S-C S-D P-Q Q-T T-R R-P P-T 360x170 | Estrella: si falla un cable, cae uno; si falla el switch, caen todos. Malla: hay camino de repuesto.

## Wifi: dos bandas
| | 2,4 GHz | 5 GHz |
| alcance | más | menos |
| velocidad | menos | más |
| paredes | las atraviesa mejor | le cuestan |

En un edificio, los canales 1, 6 y 11 de 2,4 GHz no se pisan. Si todos usan el 6, todos andan mal.

## Cuando «no hay internet»
De cerca a lejos, sin saltear pasos:

1. ¿El cable está firme? ¿La luz titila?
2. ¿Tengo IP? Si empieza con 169.254, el DHCP no contestó.
3. ¿Llego al router? (`ping 192.168.0.1`)
4. ¿Llego a una IP de afuera?
5. ¿Funciona con el nombre? Si 4 anda y 5 no, es el **DNS**.

Cada respuesta descarta la mitad de las causas.

## El plano de la feria
Dibujá el gimnasio a escala con los 14 equipos, el switch, el punto de acceso y el recorrido de los cables (nunca cruzando un pasillo sin cubrir). Escribí la tabla de direcciones: red, máscara, router, impresora, rango del DHCP. Calculá los metros de cable y sumá un 10 %.
