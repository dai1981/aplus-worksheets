## Dos preguntas a la misma persona
Si preguntas a 200 personas cuánto ganan y cuánto gastan en ocio, no tienes dos listas: tienes 200 **parejas**. Romper las parejas ordenando cada columna por separado destruye toda la información. Es un error real al usar hojas de cálculo.

## Tablas de contingencia
Con cualidades en vez de números se cruzan en una tabla. Datos inventados sobre lectura en papel:

| | Lee | No lee | Total |
| Menores de 30 | 36 | 54 | 90 |
| De 30 o más | 77 | 33 | 110 |
| Total | 113 | 87 | 200 |

- *Marginal:* 113 de 200, el 56,5 %, leen.
- *Condicionada:* entre los jóvenes, 36 de 90, el **40 %**; entre los demás, 77 de 110, el **70 %**.

Comparar 36 con 77 sería injusto, porque los grupos no tienen el mismo tamaño. Compara porcentajes **por filas**.

## Del dibujo al coeficiente
!draw 340 150 ; o 30 120 4 B ; o 45 100 4 B ; o 60 92 4 B ; o 75 66 4 B ; o 92 50 4 B ; o 145 60 4 G ; o 160 110 4 G ; o 172 40 4 G ; o 188 90 4 G ; o 200 62 4 G ; o 252 40 4 R ; o 266 62 4 R ; o 282 70 4 R ; o 298 98 4 R ; o 312 112 4 R ; t 62 144 "r ≈ 1" 14 B ; t 174 144 "r ≈ 0" 14 G ; t 282 144 "r ≈ −1" 14 R | Antes de calcular r, míralo.

El signo dice el sentido, y el tamaño, lo juntos que están los puntos. **No** dice la pendiente: una recta casi plana puede tener r = 0,99.

## Precio y ventas
::: Precio x (€): 4, 5, 6, 7, 8. Ventas y: 30, 27, 22, 20, 16
? Medias: x̄ = 6, ȳ = 23
Σxy = 120 + 135 + 132 + 140 + 128 = 655
Covarianza: 131 − 138 = −7
Varianza de x: 38 − 36 = 2
Varianza de y: 553,8 − 529 = 24,8
r = −7 : √(2 · 24,8) ≈ −0,994
= Relación inversa muy fuerte
:::

Recta: y − 23 = −3,5(x − 6), es decir, y = −3,5x + 44. Cada euro de subida resta unas **3,5 ventas**. A 6,50 €, unas 21. A 13 €, −1,5: la recta ya no vale.

## Correlación no es causa
- En los pueblos con más cigüeñas nacen más niños. Son pueblos más **grandes**.
- Cuando se venden más helados hay más ahogamientos. Es **verano**.
- Donde hay más policía hay más delitos. ¿Qué causa qué?

Tres explicaciones posibles: una tercera variable, la causa al revés o pura casualidad.

## Un dato que lo cambia todo
Nueve hogares sin relación clara y uno con ingresos altísimos pueden dar r = 0,9. Quita ese punto y recalcula. Si r se desploma, no había relación: había un **valor atípico**.

## Cuarteto de Anscombe
Busca los cuatro conjuntos de datos que publicó Francis Anscombe en 1973. Tienen casi las mismas medias, varianzas, r y recta de regresión. Represéntalos en una hoja de cálculo. ¿Qué ves? Escribe en una frase la lección. Después elige dos columnas de datos del INE sobre tu comunidad y haz primero el **dibujo**.
