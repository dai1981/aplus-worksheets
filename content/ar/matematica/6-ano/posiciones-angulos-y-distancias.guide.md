## ¿Chocan los aviones?
Las trayectorias de dos aviones se cruzan vistas desde arriba. ¿Hay peligro? Solo si se cortan **en el espacio** y al mismo tiempo. Dos rectas pueden no ser paralelas y no tocarse nunca: *se cruzan*, como un puente y la calle de abajo. En el plano eso no existe.

## Diagnóstico de dos rectas
!flow ¿vectores_paralelos? ; ¿un_punto_de_una_está_en_la_otra? ; ¿mixto_igual_a_0? | Tres preguntas alcanzan

- Proporcionales y con un punto común: la misma recta. Sin punto común: paralelas.
- No proporcionales y [PQ, u, v] = 0: **se cortan**.
- No proporcionales y distinto de 0: **se cruzan**.

::: r: (0; 0; 0) + t(1; 1; 0), s: (0; 0; 2) + k(1; −1; 0)
? No son proporcionales. PQ = (0; 0; 2).
Determinante de (0; 0; 2), (1; 1; 0), (1; −1; 0): 2 · (−1 − 1) = −4
= se cruzan
:::

## Recta y plano
Mirá v · n. Distinto de 0: se cortan. Igual a 0: paralela o contenida; probá un punto. Que v · n sea 0 **no** quiere decir «recta perpendicular al plano». Es al revés: es perpendicular a la normal. <!--wrong-->

Para hallar el punto de corte, reemplazá las paramétricas en el plano y despejá t.

## Ángulos
| Entre | Fórmula |
| dos rectas | cos con los directores |
| dos planos | cos con las normales |
| recta y plano | **sen** con director y normal |

¿Por qué seno? Porque la normal está a 90° del plano; el ángulo con la normal es el complemento. Usá valor absoluto: se da siempre el ángulo agudo.

## Distancia de un punto a un plano
De (3; 1; 2) a 2x − y + 2z − 3 = 0: |6 − 1 + 4 − 3| : 3 = **2**. El denominador es el módulo de la normal, no la suma de sus coeficientes.

Entre planos paralelos, un punto de uno y esta fórmula.

## Distancia de un punto a una recta
|PQ × v| : |v|. Es el área del paralelogramo dividida por la base: la altura. Nada nuevo.

## Distancia entre rectas que se cruzan
|[PQ, u, v]| : |u × v|. Volumen sobre área de la base: otra vez una altura. En el ejemplo: |−4| : |(0; 0; −2)| = 2. Lógico: una está en z = 0 y la otra en z = 2.

## Reflejo en un espejo
Simétrico de P respecto de un plano: recta por P con director n, punto de corte M, y P′ = 2M − P. Así calculan los programas de diseño los reflejos en un vidrio.

## Cables en el techo
Tendé en una habitación dos hilos que se crucen sin tocarse (de una silla a un estante, y de otra silla a la puerta). Medí las coordenadas de los cuatro extremos desde un rincón. Calculá la distancia mínima. Buscá con una regla el segmento más corto entre los hilos y medilo. ¿Es perpendicular a los dos? Un error de 1 cm en las coordenadas, ¿cuánto cambia el resultado?
