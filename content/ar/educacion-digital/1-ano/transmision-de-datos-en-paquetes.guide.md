## Mudar una biblioteca en mochilas
La biblioteca popular se muda a tres cuadras. No hay camión, pero hay 30 pibes con mochilas. Cada mochila lleva un papel: «Caja 7 de 30. Destino: salón nuevo». Unos van por la avenida, otros cortan por la plaza. Llegan mezclados y no importa: el número alcanza para ordenar los estantes. Internet hace exactamente eso.

!pic ard-paquete | Cinco partes. Los datos son una sola; el resto es para que llegue bien.

## ¿Por qué no mandarlo entero?
- Si algo se rompe, se repite **un** paquete y no toda la película.
- El cable se comparte: los paquetes de tu juego se intercalan con los de la videollamada de tu abuela.
- Si un camino se corta, los siguientes van por otro.

## Cuántos paquetes hacen falta
::: Una foto en paquetes
? Una foto de 2 MB viaja en paquetes con 1400 bytes de datos cada uno.
2 MB = 2000000 bytes.
2000000 : 1400 ≈ 1428,6.
= 1429 paquetes. Siempre se redondea **para arriba**: el último va medio vacío, pero va.
:::

```py
import math
for total in [500, 1400, 1401, 5000]:
    print(total, "bytes ->", math.ceil(total / 1400), "paquetes")
---
500 bytes -> 1 paquetes
1400 bytes -> 1 paquetes
1401 bytes -> 2 paquetes
5000 bytes -> 4 paquetes
```

Un byte de más y ya hace falta otra mochila.

## El router: un cartero que no abre los sobres
!net A=30,80,Vos B=110,30 C=110,130 D=210,30 E=210,130 F=310,80,Destino A-B A-C B-D C-E D-F E-F B-E 360x160 | Cada router solo sabe cuál es el próximo salto. Nadie conoce el camino completo.

Si se corta B–D, los paquetes pasan por B–E y nadie se entera, salvo por unos milisegundos.

## Reconstruir
```py
llegaron = [(3, "ñan"), (1, "Vi "), (4, "dú"), (2, "un ")]
llegaron.sort()
mensaje = ""
for numero, pedazo in llegaron:
    mensaje = mensaje + pedazo
print(mensaje)
---
Vi un ñandú
```

Si faltara el 2, el receptor vería un salto de 1 a 3 y pediría **solo ese**.

## Velocidad y demora no son lo mismo
**Ancho de banda**: cuántos bits pasan por segundo. **Latencia**: cuánto tarda en llegar el primero.

Un camión lleno de discos rígidos por la Ruta 40 tiene un ancho de banda bárbaro y una latencia de dos días. Para jugar en línea importa la segunda.

::: Bajar la tarea
? Un archivo de 15 MB con una conexión de 30 Mbit/s.
15 · 8 = 120 Mbit.
120 : 30 = 4.
= 4 segundos, si nadie más usa la red. Olvidarse del 8 da medio segundo: demasiado lindo.
:::

## Lo que la gente cree
«Los paquetes llegan en orden.» A veces, pero nadie lo garantiza.
«Si se pierde uno, se pierde todo.» En una descarga, se vuelve a pedir. En una llamada en vivo **no**: llegaría tarde. Por eso la voz se corta y sigue.

## La biblioteca en el aula
Escribí un refrán y cortalo en 8 papelitos numerados «n/8». Repartilos en dos filas de compañeros que los pasen a distinta velocidad. Alguien «pierde» uno a propósito. ¿Cómo se da cuenta el receptor? ¿Qué mensaje tiene que mandar de vuelta? Cronometrá con 8 papelitos y con 2.
