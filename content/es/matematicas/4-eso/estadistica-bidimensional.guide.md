## Parejas de datos
¿Tiene algo que ver la altura con el número de pie? Para saberlo no sirven dos listas sueltas: hacen falta **parejas**, un punto por persona.

| Forma de la nube | Correlación |
| sube y es estrecha | positiva fuerte |
| sube y es ancha | positiva débil |
| baja | negativa |
| sin forma | ninguna |
| curva clara | hay relación, pero **no lineal** |

La última es una trampa: *r* solo mide el parecido con una **recta**. Puntos sobre una parábola perfecta pueden dar r = 0.

## Leer r
r = 0,95 y r = −0,95 son igual de fuertes. El signo dice la dirección; el valor absoluto, la fuerza. Y r no tiene unidades: da igual medir en cm o en metros.

r = 1,2 significa solo una cosa: te has equivocado.

!draw 340 130 ; o 30 90 4 B ; o 45 78 4 B ; o 60 72 4 B ; o 75 55 4 B ; o 90 45 4 B ; o 100 30 4 B ; o 140 35 4 G ; o 155 85 4 G ; o 170 50 4 G ; o 185 95 4 G ; o 200 40 4 G ; o 212 75 4 G ; o 250 30 4 R ; o 263 48 4 R ; o 278 52 4 R ; o 292 72 4 R ; o 305 80 4 R ; o 318 95 4 R ; t 65 120 "r = 0,98" 14 B ; t 176 120 "r = −0,1" 14 G ; t 285 120 "r = −0,98" 14 R | Tres nubes y su correlación aproximada.

## La recta que mejor se ajusta
::: Altura (x, en cm) y número de pie (y): y = 0,25x − 3
? Estima para 172 cm y para 60 cm.
0,25 · 172 − 3 = 40
0,25 · 60 − 3 = 12
= Un 40 es razonable. El otro resultado no es de fiar.
:::

¿Por qué? Si los datos eran de personas de 150 a 190 cm, 172 está **dentro**. 60 está fuera: es un bebé. Estimar fuera del rango (*extrapolar*) es arriesgado.

La pendiente se interpreta: por cada centímetro más, un cuarto de número más, **de media**.

La recta pasa siempre por el punto de las medias, (x̄, ȳ).

## Tablas de doble entrada
| | Deporte | No | Total |
| Desayuna | 42 | 18 | 60 |
| No desayuna | 12 | 28 | 40 |
| Total | 54 | 46 | 100 |

Hace deporte el 70 % de los que desayunan (42 de 60) y el 30 % de los que no (12 de 40). Compara **porcentajes por filas**, no los números sueltos. (Datos inventados.)

## Correlación no es causa
En Europa hay correlación positiva entre el número de cigüeñas de un país y los nacimientos. ¿Traen niños? Los países grandes tienen más de todo. Ante una correlación, busca:

1. Una tercera variable.
2. La dirección contraria (¿A causa B, o B causa A?).
3. La casualidad: entre miles de parejas de datos, alguna coincide.

## El dato que manda
Un solo punto muy alejado puede fabricar una correlación o destrozarla. Mira **siempre** la nube antes de creer en r. El estadístico Anscombe inventó cuatro conjuntos con la misma media, la misma r y la misma recta, y dibujos completamente distintos. Búscalos.

## Investiga
Elige dos variables que puedas medir en 25 personas: palmo y altura, horas de móvil y horas de sueño, distancia al instituto y minutos que tardan. Haz la nube, calcula r con la hoja de cálculo (`COEF.DE.CORREL`), añade la recta y escribe qué puedes afirmar… y qué no.
