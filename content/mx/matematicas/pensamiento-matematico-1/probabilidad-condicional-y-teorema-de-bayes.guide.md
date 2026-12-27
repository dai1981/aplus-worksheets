## La prueba dio positivo. ¿Y ahora?
Una enfermedad afecta a 1 de cada 100 personas. Una prueba detecta al 90 % de quienes la tienen y da positivo por error en el 5 % de quienes no. Sales positivo. ¿Probabilidad de tenerla? Casi todos contestan 90 %. Contemos con 10 000 personas:

| | Positivo | Negativo | Total |
| Enfermas | 90 | 10 | 100 |
| Sanas | 495 | 9 405 | 9 900 |
| Total | 585 | 9 415 | 10 000 |

De los 585 positivos, solo 90 están enfermos: 90 ÷ 585 ≈ **0.15**. Las personas sanas son tantas que sus pocos errores superan a los aciertos. Por eso se pide una segunda prueba.

## “Dado que” reduce el mundo
P(A | B) no es una probabilidad “de las dos”: es la de A **dentro** de B. La barra te dice qué fila o columna es ahora tu total.

P(positivo | enferma) = 0.90, pero P(enferma | positivo) = 0.15. Voltear la barra cambia la pregunta. Confundirlas ha provocado errores médicos y judiciales.

## Bayes es esta misma tabla escrita con fórmula
P(E | +) = {0.01 × 0.90//0.01 × 0.90 + 0.99 × 0.05} = {0.009//0.0585} ≈ 0.154.

Arriba: el camino que te interesa. Abajo: **todos** los caminos que llevan al positivo.

!ptree E:1/100 S:99/100 ; +:9/10 −:1/10 ; +:5/100 −:95/100 | Dos ramas terminan en positivo

::: Actualizar otra vez
? Se repite la prueba, independiente, y vuelve a salir positiva. ¿Ahora?
El nuevo punto de partida es 0.154.
{0.154 × 0.9//0.154 × 0.9 + 0.846 × 0.05} = {0.1386//0.1809}.
= Cerca de 0.77
:::

Eso es aprender de los datos: la conclusión de ayer es el punto de partida de hoy.

## Independencia: la información que no informa
Si P(A | B) = P(A), saber B no sirve para nada respecto de A. En un grupo, 12 de 20 mujeres y 9 de 15 hombres prefieren el turno matutino: 0.6 y 0.6. Preferencia y sexo son independientes en **esos datos**.

Excluyentes es lo contrario de independientes: si ocurre uno, ya sabes que el otro no.

## Cadena de condicionales
P(A y B) = P(A) × P(B | A). Dos ases seguidos de una baraja de 40 cartas con 4 ases, sin regresar: {4/40} × {3/39} ≈ 0.0077.

## Monty Hall
Tres puertas, un premio. Eliges una. Quien conduce, que **sabe** dónde está, abre otra vacía y te ofrece cambiar. Conviene: si te quedas ganas {1/3}; si cambias, {2/3}. La puerta abierta no fue al azar; por eso da información.

## Simular antes de creer
En parejas jueguen Monty Hall con tres vasos y una moneda: 30 veces sin cambiar y 30 cambiando. Anoten aciertos. Después hagan 200 papelitos que representen la tabla del inicio a escala (2 enfermas, 198 sanas; 2 positivos verdaderos y 10 falsos) y saquen positivos al azar. Redacten un mensaje de cinco líneas para una familia asustada por un resultado positivo: claro, sin minimizar y sin inventar certezas.
