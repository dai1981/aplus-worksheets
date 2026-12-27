## Números que aparecen en las noticias
«El paro baja 0,3 puntos», «la deuda supera el billón», «la población crece un 0,8 % anual». Todos son números reales con un **margen de error**. En Ciencias Sociales importa tanto el valor como cuántas cifras son de fiar.

## Error absoluto y relativo
Una encuesta estima 48 000 asistentes y fueron 50 000. Error absoluto, 2000. Relativo, 2000 : 50 000 = 0,04, un **4 %**.

Equivocarse en 2000 personas en una manifestación no es lo mismo que en el censo de España. El relativo es el que permite comparar.

Un billón español es un millón de millones: 10¹². El *billion* inglés es 10⁹. Muchos titulares traducidos fallan ahí.

## Intervalos para describir grupos
| Con palabras | Intervalo |
| de 16 a 29 años, incluidos | [16, 29] |
| más de 1500 € | (1500, +∞) |
| a menos de 2 puntos de 5 | (3, 7) |

La última es |x − 5| < 2. Las barras miden distancia.

## ¿Para qué quiero un logaritmo aquí?
Para una sola cosa: **bajar un exponente**. En 1,05ᵗ = 2 la incógnita está arriba, y ninguna raíz sirve.

::: Una red social tiene 3 millones de usuarios y crece un 12 % al año
? ¿Cuándo llegará a 10 millones?
3 · 1,12ᵗ = 10
1,12ᵗ = 3,3333
t = log 3,3333 : log 1,12 ≈ 10,62
= Durante el año 11
:::

Antes de tomar logaritmos, **aísla** la potencia. log(3 · 1,12ᵗ) no es 3 · t · log 1,12.

Da igual usar log o ln: el cociente es el mismo. Lo que no puedes es mezclarlos.

## Decrecer
Un pueblo pierde el 2,5 % de sus habitantes al año. ¿Cuándo le quedará la mitad? 0,975ᵗ = 0,5 → t = log 0,5 : log 0,975 ≈ **27,4 años**. No depende de cuántos vecinos haya: el tiempo de reducción a la mitad es siempre el mismo.

Los dos logaritmos son negativos y el cociente sale positivo. Si te sale un tiempo negativo, revisa los signos.

## Propiedades que ahorran trabajo
- log(ab) = log a + log b
- log(a/b) = log a − log b
- log aⁿ = n log a

Y ninguna para log(a + b). Es la trampa preferida de los exámenes.

## Escalas logarítmicas
Representar en la misma gráfica la población de una aldea y la de China parece imposible. En una escala logarítmica, cada paso **multiplica por 10**.

!steps 10 una clase pequeña ; 1000 un pueblo ; 100 000 una ciudad ; 10 000 000 un país pequeño | Pasos iguales, cada uno 100 veces mayor.

En ese tipo de gráfica, un crecimiento exponencial se ve como una **recta**. Los epidemiólogos las usan para ver a tiempo si una curva se frena.

## Con datos del INE
Busca la población de tu provincia en 2005 y en 2025. Calcula la tasa media anual: (final : inicial)^(1/20) − 1. Con esa tasa, ¿cuándo se duplicaría o se reduciría a la mitad? Compara con una provincia muy distinta. Escribe dos razones por las que la predicción puede fallar.
