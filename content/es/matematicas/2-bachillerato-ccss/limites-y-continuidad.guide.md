## Lo que preguntan de verdad
En esta asignatura los límites aparecen casi siempre en tres trajes:

- una función **a trozos** con un parámetro;
- unas **asíntotas** que hay que interpretar;
- un «¿qué pasará **a largo plazo**?».

## A trozos, paso a paso
::: Afluencia a una piscina, en cientos de personas
? f(t) = at − t² si 0 ≤ t ≤ 4; 2t + 4 − a si 4 < t ≤ 8. ¿Continua para qué a?
Por la izquierda de 4: 4a − 16
Por la derecha: 8 + 4 − a = 12 − a
Igualo: 5a = 28
= a = 5,6
:::

Redacción completa: «cada trozo es un polinomio, luego es continuo. En t = 4, f(4) y los dos límites laterales deben coincidir». Sin la primera frase falta la mitad del argumento.

Fíjate en quién tiene el signo ≤: ese trozo da el valor **f(4)**.

## Dominio antes que nada
{(x + 1)//(x² − 9)} tiene problemas en 3 y −3. Pero en f(x) = {(x + 1)//(x² − 9)} si x ≤ 0, solo cuenta el −3. El 3 no pertenece a ese trozo. Mira siempre **dónde se aplica** cada fórmula.

## Asíntotas y agujeros
{(x² − x − 6)//(x² − 9)} = {((x − 3)(x + 2))//((x − 3)(x + 3))}.

- En x = 3 se simplifica: el límite es {5/6}. Hay un **agujero** (discontinuidad evitable), no una asíntota.
- En x = −3 no se simplifica: asíntota vertical.
- En el infinito, y = 1.

Que el denominador se anule no garantiza asíntota. Hay que calcular el límite.

## Oblicua, dividiendo
{(2x² + 3x + 7)//(x + 1)}: cociente 2x + 1, resto 6. Por tanto f(x) = 2x + 1 + {6//(x + 1)}. Lo último se va a 0. Asíntota **y = 2x + 1**. Una función racional no tiene a la vez horizontal y oblicua.

## Largo plazo
!fn 0 30 0 500 5 100 500*x/(x+6)@0:30 | Audiencia de un pódcast, en miles: 500t/(t + 6).

El límite, 500, es la **saturación**. El modelo promete acercarse, no alcanzarlo. En el examen se escribe: «a largo plazo, la audiencia tiende a estabilizarse en torno a 500 000 oyentes».

Con exponenciales, 0,8ᵗ → 0 y 1,2ᵗ → ∞. En {600//(1 + 9 · 0,7ᵗ)} se va el segundo sumando y queda 600.

## Dos errores silenciosos
1. Escribir lím y seguir arrastrando la palabra *después* de sustituir, o dejar de escribirla antes.
2. Decir «∞ − ∞ = 0». Con √(x² + 6x) − x el resultado es **3**: multiplica por el conjugado y compruébalo con x = 1000.

## Una función con historia
Inventa la gráfica de la ocupación de una playa a lo largo de un día de agosto: a trozos, con tres fórmulas sencillas, continua. Escribe los parámetros que necesites y ajústalos para que no haya saltos. Después introduce un salto **a propósito** (llega un crucero, empieza una tormenta) y explica qué representa.
