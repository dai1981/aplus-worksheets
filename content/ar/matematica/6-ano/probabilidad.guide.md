## Un caso en el laboratorio
Un control antidoping detecta al 98 % de quienes usaron una sustancia y da positivo por error en el 1 % de los demás. Se estima que la usa el 2 % de los atletas. Un atleta da positivo. ¿Está probado que la usó?

Imaginá 10.000 atletas: 200 la usaron, 196 dan positivo. 9800 no, y 98 dan positivo. De 294 positivos, 196 son verdaderos: **{2/3}**. Un tercio son inocentes. Por eso existe la *contraprueba*.

## El álgebra de los sucesos
| En palabras | En símbolos |
| ocurre alguno | A ∪ B |
| ocurren los dos | A ∩ B |
| ninguno | complemento de A ∪ B |
| solo A | P(A) − P(A ∩ B) |

De Morgan: «no (A o B)» es «no A **y** no B».

::: Tres datos y todo lo demás
? P(A) = 0,5; P(B) = 0,4; P(A ∪ B) = 0,7
P(A ∩ B) = 0,5 + 0,4 − 0,7 = 0,2
P(A | B) = 0,2 : 0,4 = 0,5
Ninguno: 1 − 0,7 = 0,3
= A y B son independientes, porque P(A | B) = P(A)
:::

Una tabla de 2 × 2 organiza estos problemas mejor que cualquier fórmula.

## Independientes no es incompatibles
Si A y B no pueden ocurrir juntos, saber que pasó A me dice que B **no** pasó. Eso es la máxima dependencia. Con P(A) y P(B) positivas, nunca pueden ser las dos cosas. <!--wrong-->

## Probabilidad total y Bayes
!ptree U:0.02 N:0.98 ; +:0.98 −:0.02 ; +:0.01 −:0.99 | El árbol del control antidoping

Total: sumá todas las ramas que terminan en +: 0,0196 + 0,0098 = 0,0294. Bayes: la rama que interesa sobre el total: 0,0196 : 0,0294 ≈ 0,667.

Fijate que Bayes responde «volviendo». El 98 % del test y el 67 % de la respuesta son condicionales **invertidas**: P(+ | usó) y P(usó | +).

## El peso de la base
Con el mismo test y un 20 % de usuarios, un positivo sería casi 96 % seguro. La calidad del test no cambió: cambió el grupo. Antes de interpretar cualquier estudio, preguntá qué tan frecuente es lo que se busca.

## Sin reposición, en grupo
De 12 lámparas, 3 fallan. Elijo 2. ¿Al menos una falla? 1 − {9/12} · {8/11} = 1 − {72/132} = {5/11}.

También con combinatoria: C(9; 2) : C(12; 2) = 36 : 66.

## Sistemas en serie y en paralelo
Dos componentes que andan con probabilidad 0,9. En serie (hacen falta los dos): 0,81. En paralelo (alcanza uno): 1 − 0,1² = 0,99. Los aviones duplican sistemas por eso.

## Simular a Monty Hall… y más allá
Programá en una planilla 1000 partidas de las tres puertas con ALEATORIO. Después inventá la versión con 10 puertas, donde el conductor abre 8. ¿Cuánto conviene cambiar? Calculalo y comparalo con la simulación. ¿Qué pasa si el conductor abre puertas *al azar* y por casualidad no aparece el auto? La respuesta cambia, y explicar por qué es un gran ejercicio sobre qué información se tiene.
