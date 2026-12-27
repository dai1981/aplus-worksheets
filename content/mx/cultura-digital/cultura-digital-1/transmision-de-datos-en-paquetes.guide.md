## Una banda que viaja en siete camionetas
Una banda sinaloense va de Mazatlán a Tijuana. Las tubas no caben con los clarinetes. Cada camioneta lleva una hoja: **destino**, **número 3 de 7** y lo que carga. Unas toman la autopista de cuota y otras, la libre. Al llegar se cuentan. ¿Falta la 5? Se pide **esa**, no a toda la banda.

## Qué trae cada paquete
!pic mxd-paquete | Los datos y lo necesario para entregarlos.

La **suma de verificación** es una cuenta sencilla con los datos. Si al llegar no da igual, algo se dañó y se pide de nuevo.

## Calcular paquetes
::: Una foto
? Una foto de 2.5 MB se manda en paquetes de 1 500 bytes. ¿Cuántos son?
2.5 MB = 2 500 000 bytes.
2 500 000 ÷ 1 500 = 1 666.6…
= 1 667 paquetes. Siempre se redondea **hacia arriba**.
:::

::: Lo que no se ve
? Cada paquete agrega 40 bytes de datos de envío. ¿Cuánto “papel de envoltura” viajó?
1 667 × 40 = 66 680 bytes.
= Unos 67 kB, menos del 3 % de la foto. Con paquetes de 100 bytes, sería 40 %.
:::

## Ordenar y descubrir huecos
```py
recibidos = {3: "ma", 1: "Ma", 4: "rgo", 2: "ria"}
total = 5
faltan = [n for n in range(1, total + 1) if n not in recibidos]
print("Faltan:", faltan)
recibidos[5] = "t"
print("".join(recibidos[n] for n in range(1, total + 1)))
---
Faltan: [5]
Mariamargot
```

Sin números tendríamos un revoltijo. Con ellos, además, se nota la **ausencia**.

## ¿Por qué no mandar todo junto?
!net C=30,80,Tú A=120,30 B=120,130 D=230,30 E=230,130 S=320,80,Destino C-A C-B A-D B-E D-S E-S A-E 360x160 | Si se corta A–D, los paquetes siguen por A–E.

- Un enlace se comparte entre miles sin que nadie lo acapare.
- Si se pierde un pedazo, se repite solo ese.
- Si falla un camino, hay otro.

## Llegar completo o llegar a tiempo
| | Completo primero | A tiempo primero |
| ejemplo | un documento | una videollamada |
| si falta un paquete | se vuelve a pedir | se salta |
| protocolo | TCP | UDP |

En una videollamada, un pedazo que llega dos segundos tarde ya no sirve. Por eso a veces la voz suena robótica: faltaron paquetes y nadie los pidió otra vez.

## Pérdida en números
::: Mala señal
? Se envían 400 paquetes y se pierden 12. ¿Qué porcentaje es? ¿Cuántos se mandan en total si los 12 llegan al segundo intento?
12 ÷ 400 = 0.03.
400 + 12 = 412.
= 3 % de pérdida; 412 envíos.
:::

## No te confundas
- “Todos van por el mismo camino.” Cada router decide con lo que sabe en ese instante.
- “Primero llega el 1.” No siempre.
- “Más rápido es menos paquetes.” La cantidad depende del tamaño del mensaje, no de tu contrato.

## Mensajería sin hablar
Escribe un refrán y córtalo en ocho papelitos numerados “n de 8”. Mándalos por tres filas distintas del salón. El docente “pierde” dos. Quien recibe solo puede contestar con un papel que diga qué números faltan. Tomen el tiempo con papelitos de una palabra y de cuatro letras. ¿Qué tamaño ganó? ¿Y si se pierden cuatro?
