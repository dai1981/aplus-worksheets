## Una red en vez de un arpón
Decir «la media es 7,2 horas» es lanzar un arpón: seguro que falla por algo. Decir «está entre 6,9 y 7,5, con un 95 % de confianza» es lanzar una red. A cambio de precisión, ganas **seguridad**.

## La anatomía
!draw 340 120 ; - 40,55 300,55 K 2 ; - 80,55 260,55 G 6 ; o 170 55 6 B ; - 80,42 80,68 G 3 ; - 260,42 260,68 G 3 ; t 170 30 "x̄" 17 B ; t 80 92 "x̄ − E" 15 G ; t 260 92 "x̄ + E" 15 G ; t 125 78 "E" 15 K ; t 215 78 "E" 15 K | El centro es la media de la muestra. E es el error máximo.

La amplitud total es **2E**. Con el intervalo (12, 18) puedes recuperar todo: media 15, error 3.

## Un caso completo
::: Tiempo de reparto de una empresa, σ = 8 minutos
? 100 pedidos dan una media de 41 minutos. Confianza, 95 %.
z = 1,96
Error típico: 8 : 10 = 0,8
E = 1,96 · 0,8 = 1,568
41 − 1,568 y 41 + 1,568
= (39,43; 42,57)
:::

La empresa anuncia «40 minutos de media». El 40 está **dentro**: los datos no lo desmienten. Si anunciara 38, sí habría motivos para dudar.

## ¿Qué significa el 95 %?
Si repitieras el estudio cien veces, unos 95 de los cien intervalos contendrían la media verdadera. El tuyo, el que tienes delante, la contiene o no; no lo sabes.

**No** significa que el 95 % de los pedidos tarde entre 39 y 43 minutos. Eso es otra pregunta: habla de datos sueltos, no de la media.

## De dónde sale z
Para el 92 %: sobra un 8 %, 4 % en cada cola. Busco 0,96 en la tabla → z ≈ **1,75**. El error habitual es buscar 0,92.

| Confianza | Busco | z |
| 90 % | 0,95 | 1,645 |
| 95 % | 0,975 | 1,96 |
| 99 % | 0,995 | 2,575 |

## Tirar de los tres hilos
- Más confianza → z mayor → intervalo más **ancho**.
- Más muestra → más *estrecho*.
- Más variabilidad (σ) → más ancho.

¿Quieres más confianza y más precisión a la vez? Solo hay un camino: preguntar a más gente.

## Tamaño de la muestra
Con σ = 8, ¿cuántos pedidos para un error menor que 1 minuto al 95 %? n = (1,96 · 8 : 1)² = 245,86 → **246**. Siempre hacia arriba: con 245 el error pasaría un poco de 1.

## Encuestas electorales
De 900 personas, 387 votarían a un partido: p̂ = 0,43. Error al 95 %: 1,96 · √(0,43 · 0,57 : 900) ≈ 0,032. Intervalo, del **39,8 % al 46,2 %**.

Si otro partido tiene un 41 %, los intervalos se pisan: hay **empate técnico**. Un titular con «gana» sería imprudente.

Si no se conoce p̂, se usa el peor caso, 0,5. Para un error del 3 % al 95 %: (1,96 : 0,03)² · 0,25 ≈ 1067,1 → 1068 personas. Por eso verás tantas encuestas de unas mil.

## La ficha técnica
Busca una encuesta reciente en un periódico o un barómetro del CIS. Localiza su **ficha técnica**: universo, tamaño, fechas, método, error. Recalcula el error con la fórmula. ¿Coincide? Construye el intervalo de tres respuestas y decide qué titular está justificado y cuál no. Lee también qué hacen con los que no contestan.
