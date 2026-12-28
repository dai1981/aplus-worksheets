## Tolerancias
En un plano de fábrica se lee «perno de 12 mm ± 0,05». Un perno de 12,03 sirve. Uno de 12,06 se descarta. ¿Cuántas medidas aceptables hay? **Infinitas**: todas las que están entre 11,95 y 12,05. Eso es un intervalo.

En símbolos: |x − 12| ≤ 0,05. «La distancia entre la medida y 12 es de 0,05 o menos».

## Cuatro maneras de decir lo mismo
| Palabras | Desigualdad | Intervalo |
| desde −2, sin incluirlo, hasta 5 | −2 < x ≤ 5 | (−2; 5] |
| 3 o más | x ≥ 3 | [3; +∞) |
| menos de 7 | x < 7 | (−∞; 7) |

El infinito no es un número: no se llega a él y por eso lleva siempre paréntesis.

En la Argentina se separa con punto y coma, porque (2,5; 4) y (2; 5,4) serían imposibles de distinguir con comas.

## Un extremo que no pertenece
¿Cuál es el mayor número de (0; 1)? No hay. 0,9 está, 0,99 está, 0,999 está… Siempre aparece uno mayor. En cambio, en (0; 1] el mayor es 1. Un solo punto cambia la respuesta.

## Unión e intersección
!draw 320 130 ; > 20,100 305,100 K ; - 60,40 200,40 B 6 ; o 60 40 6 W ; o 200 40 6 B ; - 130,68 270,68 O 6 ; o 130 68 6 O ; o 270 68 6 W ; ~ 130,68 130,100 N 1 ; ~ 200,40 200,100 N 1 ; - 130,100 200,100 G 6 ; t 60 120 "−3" 13 K ; t 130 120 "0" 13 K ; t 200 120 "3" 13 K ; t 270 120 "6" 13 K | A = (−3; 3], B = [0; 6). En verde, los que están en los dos

A ∩ B = [0; 3]. A ∪ B = (−3; 6). Para cada borde preguntá si pertenece **a los dos** (intersección) o **a alguno** (unión).

## El valor absoluto es una distancia
::: |x − 3| ≤ 2 y |x − 3| > 2
? A 2 o menos de distancia del 3: entre 1 y 5.
A más de 2: antes de 1 o después de 5.
= [1; 5] y (−∞; 1) ∪ (5; +∞)
:::

La segunda **no** se puede escribir como «5 < x < 1»: ningún número cumple las dos cosas. <!--wrong-->

|x + 4| es |x − (−4)|: distancia a −4.

## Del intervalo al módulo
[−1; 9]: el centro es 4 y el radio 5. |x − 4| ≤ 5. Centro, el promedio de los extremos; radio, la mitad de la longitud.

## Igualdades con módulo
|2x − 1| = 7: lo de adentro es 7 o −7. x = 4 o x = −3. |x| = −2 no tiene solución: una distancia no es negativa.

## Encajar √2
[1; 2], [1,4; 1,5], [1,41; 1,42], [1,414; 1,415]… Cada intervalo está adentro del anterior y se achica diez veces. El único número que está en **todos** es √2. Así se construyen los reales: no dejan ningún agujero en la recta.

## Etiquetas y límites
Juntá cinco etiquetas o carteles con tolerancias: «conservar entre 2 °C y 8 °C», «peso neto 500 g», «edad: 3+», «velocidad mínima y máxima». Traducí cada uno a desigualdad, intervalo y módulo. ¿Cuáles tienen un extremo incluido? ¿En cuáles no queda claro? Reescribí los dudosos para que nadie pueda malinterpretarlos.
