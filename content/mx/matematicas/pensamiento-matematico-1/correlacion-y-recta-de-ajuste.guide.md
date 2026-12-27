## La nube que apunta hacia arriba
Diez puestos de esquites anotaron la temperatura máxima y los vasos de agua fresca vendidos. Al dibujar cada día como un punto, la nube se estira de abajo a la izquierda hacia arriba a la derecha: **correlación positiva**.

!draw 330 160 ; - 40,140 315,140 K 2 ; - 40,140 40,15 K 2 ; - 55,125 300,30 O 3 ; o 70 128 5 G ; o 95 108 5 G ; o 120 112 5 G ; o 145 95 5 G ; o 165 105 5 G ; o 190 80 5 G ; o 215 72 5 G ; o 240 38 5 G ; o 262 48 5 G ; o 285 28 5 G ; t 280 155 "temperatura" 12 K ; t 72 12 "vasos" 12 K | Unos puntos arriba de la recta y otros abajo: eso es ajustar

## r: un número entre −1 y 1
| r | Se ve |
| 0.95 | casi una línea que sube |
| 0.5 | nube alargada |
| 0 | nube sin dirección lineal |
| −0.8 | baja con claridad |

El signo dice **dirección**; el tamaño, **fuerza**. −0.9 es más fuerte que 0.6. Y r no tiene unidades: da lo mismo medir en °C o en °F.

## r cercano a 0 no significa “no hay relación”
Rendimiento y nervios: con pocos o muchos nervios se rinde poco; con algunos, mejor. Forma de U invertida, r ≈ 0, pero la relación existe. Por eso **siempre se dibuja primero**.

## Qué dice la recta
ŷ = −40 + 5x, con x en °C.
- Pendiente 5: por cada grado más, unos 5 vasos más **en promedio**.
- Ordenada −40: a 0 °C, “menos 40 vasos”. No tiene sentido, porque ningún dato estuvo cerca de 0. No interpretes la ordenada fuera del rango.

::: Residuo
? Un día de 30 °C se vendieron 122 vasos. ¿Cuánto falló la recta?
ŷ = −40 + 150 = 110.
122 − 110.
= Residuo +12: vendió 12 más de lo estimado
:::

La recta de *mínimos cuadrados* es la que hace menor la suma de los residuos al cuadrado.

## ¿Qué tanto explica?
r² indica qué fracción de la variación de y acompaña linealmente a x. Con r = 0.9, r² = 0.81. Con r = 0.5, apenas 0.25: aunque “medio” suena a mitad, no lo es.

## Un punto puede arrastrarlo todo
Un solo valor muy alejado puede crear correlación donde no hay o destruir una real. Calcula r con y sin él, y reporta las dos cifras si cambian mucho.

## Causa, coincidencia o tercera variable
- Zapatos más grandes, mejor lectura en niñas y niños. Tercera variable: la **edad**.
- Dos series que crecen con los años correlacionan casi siempre, aunque no tengan que ver.
- A veces la flecha va al revés: ¿más policías provocan delito, o donde hay delito mandan policías?

## Hoja de cálculo
=COEF.DE.CORREL(A2:A11,B2:B11) da r. =PENDIENTE(B2:B11,A2:A11) da b: primero las **y**. Invertirlas da otra recta.

## Mide tu mundo
Midan estatura y largo del brazo extendido (o de la mano) de 20 personas voluntarias. Dibujen la nube, tracen a ojo una recta con un hilo y escriban su ecuación con dos puntos del hilo. Luego usen la computadora. ¿Qué tan cerca estuvo el hilo? Estimen la estatura de alguien que no participó y calculen el residuo. ¿Usarían la recta para un bebé? Justifiquen con la palabra *extrapolar*.
