## Un número que mide
Las filas de [[3 1; 1 2]] son dos vectores. El paralelogramo que forman tiene área 3 · 2 − 1 · 1 = **5**. Ese es el determinante. En orden 3, un volumen.

!draw 340 190 ; - 40,160 320,160 K 2 ; - 60,180 60,20 K 1 ; c #2f7fc4 3 "M60 160L195 115L240 25L105 70Z" ; - 60,160 195,115 R 4 ; - 60,160 105,70 G 4 ; t 160 146 "(3, 1)" 15 R ; t 50 100 "(1, 2)" 15 G ; t 150 94 "área 5" 16 B | Si las dos flechas se alinean, el área es 0: el determinante también.

De ahí salen sin memorizar: filas proporcionales → 0; doblar una fila → doble área; intercambiar filas → cambia el signo (la orientación).

## Sarrus o ceros
Sarrus solo sirve en orden **3**. En orden 4, nunca.

La alternativa universal: hacer **ceros** en una fila o columna y desarrollar por ella.

::: [[|2 1 3; 1 0 −1; 4 2 5|]]
? La segunda fila casi tiene ceros. Hago C₃ + C₁.
[[|2 1 5; 1 0 0; 4 2 9|]]
Desarrollo por la fila 2: −1 · (1 · 9 − 5 · 2)
= 1
:::

El «−1» del principio es el **signo del lugar**: + − + / − + − / + − +. Se olvida muchísimo.

## Qué cambia y qué no
| Hago | El determinante |
| Fᵢ + k · Fⱼ | no cambia |
| intercambio dos filas | cambia de signo |
| multiplico una fila por k | se multiplica por k |
| multiplico **toda** la matriz por k | por kⁿ |
| traspongo | no cambia |

Con |A| = 5 en orden 3: |2A| = 8 · 5 = 40; |A⁻¹| = {1/5}; |A²| = 25; |−A| = −5. Y |A + B| **no** se puede saber.

Error típico: hacer 2F₁ + F₂ y guardarlo en F₁. Eso multiplica el determinante por 2. La fila que sustituyes debe ir con coeficiente **1**.

## Sacar factores
[[|a b c; 2a+1 2b+1 2c+1; 3 3 3|]]: F₂ − 2F₁ da (1, 1, 1), proporcional a (3, 3, 3). Vale **0**, sin desarrollar nada. Los ejercicios «sin desarrollar» premian mirar.

## Inversa por adjuntos
1. |A|. Si es 0, no hay inversa.
2. Matriz de adjuntos, con sus signos.
3. Traspongo.
4. Divido entre |A|.

El orden de los pasos 2 y 3 se puede cambiar; **saltarse** el 3, no.

## Parámetros
¿Para qué k tiene inversa [[1 k 0; 0 1 k; k 0 1]]? |A| = 1 + k³. Para todo k distinto de **−1**. La frase completa importa: «tiene inversa para k ≠ −1», no «k = −1».

## Rango con menores
Busca el mayor determinante no nulo que puedas recortar. Si uno de orden 2 no es 0, el rango es al menos 2. Para que sea 2 y no 3, tienen que anularse **todos** los de orden 3.

## Vandermonde
Calcula [[|1 1 1; a b c; a² b² c²|]] con a = 2, b = 3, c = 5 y comprueba que es (3 − 2)(5 − 2)(5 − 3). Demuestra el caso general haciendo ceros. Este determinante explica por qué por tres puntos con distinta x pasa **exactamente una** parábola. ¿Ves la relación?
