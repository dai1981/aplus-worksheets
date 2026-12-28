## El Prode de la fecha
En el Prode había que acertar 13 partidos, cada uno con tres resultados: local, empate o visitante. ¿Cuántas boletas distintas se podían llenar? 3 · 3 · 3… trece veces: 3¹³ = **1.594.323**. Jugar una daba una probabilidad ínfima.

Contar sin enumerar. De eso se trata.

## Tres preguntas, en orden
!flow ¿Importa_el_orden? ; ¿Se_puede_repetir? ; ¿Entran_todos? | Con las tres respuestas ya sabés qué cuenta hacer

| Situación | Orden | Repite | Cuenta |
| clave de 4 dígitos | sí | sí | 10⁴ |
| podio de 8 corredoras | sí | no | 8 · 7 · 6 |
| fila de 5 personas | sí | no | 5! |
| grupo de 3 entre 8 | no | no | 56 |

## Del podio al grupo
Con 8 personas hay 336 podios. Pero el *grupo* Ana-Beto-Caro aparece en 3! = 6 podios distintos. 336 : 6 = **56**. Toda la teoría de las combinaciones está en esa división: contar con orden y dividir por las veces que contaste lo mismo.

::: Comisión mixta
? De 6 chicas y 4 chicos se eligen 2 y 2.
Chicas: 6 · 5 : 2 = 15
Chicos: 4 · 3 : 2 = 6
15 · 6
= 90
:::

Entre etapas se **multiplica**. Se suma cuando son casos separados: «una comisión solo de chicas *o* solo de chicos».

## Permutaciones con repetidos
¿Cuántos anagramas tiene PATAGONIA? 9 letras, con tres A. 9! : 3! = 362.880 : 6 = 60.480. Sin dividir, contás como distintas palabras que se leen igual. <!--wrong-->

## Restricciones: empezá por lo difícil
¿Cuántos números pares de 3 cifras distintas se arman con 1, 2, 3, 4, 5? Fijá primero la última: 2 o 4 (dos opciones). Después, 4 y 3. Total 24.

A veces conviene contar lo contrario: claves de 4 dígitos con *algún* 7: 10.000 − 9⁴ = 3439.

## El triángulo de siempre
Los números combinatorios forman el triángulo de Pascal. C(5; 2) = C(5; 3) = 10: elegir quiénes van es lo mismo que elegir quiénes se quedan. Y la suma de una fila es 2ⁿ: todos los grupos posibles, incluso el vacío.

## Quini y perspectiva
En un sorteo con 46 números y 6 aciertos: C(46; 6) = 9.366.819 combinaciones. Si jugás una por semana, el tiempo medio hasta acertar es de unos **180.000 años**. Los humanos modernos existen hace unos 300.000.

## Contraseñas
Compará: 8 letras minúsculas, 26⁸ ≈ 2 · 10¹¹. 12 letras minúsculas, 26¹² ≈ 10¹⁷. 8 caracteres de 95 tipos, 95⁸ ≈ 7 · 10¹⁵. ¿Qué sirve más: símbolos raros o **largo**? Suponé que un programa prueba diez mil millones por segundo. Calculá cuánto tarda con cada una. Escribí tres consejos para tu familia, apoyados en los números. Y nunca uses de ejemplo tu clave de verdad.
