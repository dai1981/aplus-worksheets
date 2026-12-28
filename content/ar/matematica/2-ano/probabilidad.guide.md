## Cumpleaños repetidos
En un curso de 30, ¿qué tan probable es que dos personas cumplan años el mismo día? Parece poco: hay 365 días. La respuesta es cerca de **70 %**. Al final vas a ver por qué.

## Sucesos y operaciones
Con un dado, un suceso es un conjunto de resultados. Llamemos:

- A: sale par. Casos 2, 4, 6.
- B: sale más que 3. Casos 4, 5, 6.
- A ∩ B: las dos cosas. 4 y 6.
- A ∪ B: al menos una. 2, 4, 5, 6.

| Suceso | Probabilidad |
| A | {3/6} |
| B | {3/6} |
| A ∩ B | {2/6} |
| A ∪ B | {4/6} |

{3/6} + {3/6} − {2/6} = {4/6}. El 4 y el 6 estaban contados dos veces.

## Compatibles o no
«Sacar un as» y «sacar un rey» en una carta no pueden pasar juntos: son *incompatibles* y se suman sin restar nada. «As» y «espada», sí: hay un as de espadas.

## Tabla de contingencia
| | Usa anteojos | No usa | Total |
| 2.º A | 9 | 21 | 30 |
| 2.º B | 6 | 14 | 20 |
| Total | 15 | 35 | 50 |

Elijo a alguien al azar: P(usa anteojos) = {15/50}. Si sé que es de A: {9/30}. ¡Las dos dan 0,3! Saber el curso no cambia nada: son sucesos **independientes**. Los denominadores distintos importan: la información reduce los casos posibles.

## Contar bien
::: Una patente
? Las patentes nuevas tienen dos letras, tres números y dos letras. Con 26 letras, ¿cuántas hay?
26 · 26 · 10 · 10 · 10 · 26 · 26
26⁴ · 1000
= 456.976.000
:::

Cuando hay pasos sucesivos, se multiplica. Sumar 26 + 26 + 10… cuenta otra cosa. <!--wrong-->

## Los cumpleaños, resueltos
Calculá lo contrario: que sean **todos distintos**. La segunda persona tiene {364/365}, la tercera {363/365}, y así hasta la número 30. El producto es cerca de 0,29. Entonces, 1 − 0,29 = 0,71.

La intuición falla porque pensamos en *nuestro* cumpleaños. Pero cualquier par sirve, y entre 30 personas hay 435 pares.

## Ley de los grandes números
!trend 0 0.25 1 10:0.7 50:0.58 100:0.54 500:0.51 1000:0503 | Proporción de caras según la cantidad de tiros

Al principio salta mucho. Después se estabiliza. Es una tendencia, no una garantía de un tiro en particular.

## Verificar en la escuela
Averiguá los cumpleaños de cinco cursos (solo día y mes). ¿En cuántos hay coincidencias? Según la teoría, en 7 de cada 10 cursos de 30. Probá también con los planteles de la Copa del Mundo, que tienen 26 jugadores: la probabilidad es de casi 60 %. ¿Se cumple?
