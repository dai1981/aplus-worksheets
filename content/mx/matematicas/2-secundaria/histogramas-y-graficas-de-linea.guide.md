## Cuando hay demasiados valores distintos
Se midió el tiempo de traslado de 40 estudiantes: 12, 37, 25, 41… Casi todos distintos. Una barra por valor sería inútil. Se agrupan en **intervalos**.

| Minutos | Frecuencia |
| 0 a menos de 10 | 6 |
| 10 a menos de 20 | 14 |
| 20 a menos de 30 | 11 |
| 30 a menos de 40 | 6 |
| 40 a menos de 50 | 3 |

El “menos de” evita que el 20 se cuente dos veces.

!draw 330 150 ; - 40,125 310,125 K ; - 40,125 40,10 K ; r 40 80 50 45 G ; r 90 20 50 105 G ; r 140 42 50 83 G ; r 190 80 50 45 G ; r 240 102 50 23 G ; t 65 74 "6" 13 K ; t 115 14 "14" 13 K ; t 165 36 "11" 13 K ; t 215 74 "6" 13 K ; t 265 96 "3" 13 K ; t 40 142 "0" 12 K ; t 90 142 "10" 12 K ; t 140 142 "20" 12 K ; t 190 142 "30" 12 K ; t 240 142 "40" 12 K ; t 290 142 "50" 12 K | Barras pegadas: el tiempo es continuo

## Histograma no es gráfica de barras
En las de barras, las categorías (futbol, danza) se pueden cambiar de orden y van separadas. En un histograma, el eje es una **recta numérica**: no puedes reordenar ni dejar huecos.

## ¿Cuántos intervalos?
Pocos esconden la forma; demasiados la rompen. Entre 5 y 10 suele funcionar. Prueba dos anchos distintos: a veces cambia la historia.

::: Lo que se pierde
? Con la tabla, ¿cuántos tardan menos de 25 minutos?
Menos de 20: 20 estudiantes.
Entre 20 y 25: no se sabe; quizá la mitad de 11.
= Unos 25 o 26. Agrupar da claridad y quita detalle
:::

## Polígono de frecuencias
Une los puntos medios de los techos: (5, 6), (15, 14), (25, 11)… Sirve para encimar dos grupos y comparar sin barras que se tapen.

## Gráfica de línea: el tiempo manda
!trend 0 5 30 lun:18 mar:21 mié:20 jue:26 vie:24 | Temperatura al mediodía, en °C

Mira los **tramos**. El más inclinado, miércoles a jueves, es el cambio más rápido: +6. El punto más alto no es lo mismo que el mayor aumento.

Unir los puntos tiene sentido porque la temperatura pasó por valores intermedios. Unir “futbol” con “danza” no.

## Cuando la escala engaña
Si el eje va de 18 a 26 el cambio se ve dramático; de 0 a 100, plano. En líneas se permite no empezar en cero, pero hay que **avisar** con una marca de corte.

## Predecir con cautela
Prolongar la línea se llama *extrapolar*. Si un bebé crece 2 cm al mes, a los 20 años no mide 5 m. Las tendencias cambian.

## Pulso del grupo
Midan su pulso en reposo (latidos en 30 segundos por 2). Junten los datos sin nombres y hagan un histograma con intervalos de 10. Luego una persona salta durante un minuto y se mide el pulso cada minuto por cinco minutos: gráfica de línea. ¿En qué tramo baja más rápido? Escriban un párrafo que use las dos gráficas y diga qué pregunta responde cada una y cuál no puede responder.
