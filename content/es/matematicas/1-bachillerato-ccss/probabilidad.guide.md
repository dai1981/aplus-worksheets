## Un seguro, por dentro
¿Cómo decide una aseguradora el precio de una póliza? No sabe si *tú* tendrás un golpe. Sabe que, de cada 1000 conductores como tú, unos 60 lo tienen. La probabilidad no predice el caso; describe el **conjunto**.

Es la frecuencia relativa a la larga: la ley de los grandes números.

## Sucesos con palabras
| Expresión | Se lee |
| A ∪ B | A o B, o los dos |
| A ∩ B | A y B a la vez |
| Ā | no A |
| A ∩ B̄ | A pero no B |

P(A ∩ B̄) = P(A) − P(A ∩ B). Dibuja dos círculos y sombrea: se ve solo.

::: Un barrio
? El 45 % tiene perro o gato, el 30 % tiene perro y el 22 % tiene gato.
Los dos: 30 + 22 − 45 = 7 %
Solo perro: 30 − 7 = 23 %
Ninguno: 100 − 45 = 55 %
= 7 %, 23 % y 55 %
:::

Restar los que se han contado dos veces es toda la fórmula de la unión.

## La tabla de contingencia, tu mejor amiga
Si el enunciado da porcentajes, imagina **1000 personas** y rellena una tabla. En una empresa, el 40 % trabaja en turno de noche; el 15 % de ellos y el 5 % de los demás llegan tarde.

| | Tarde | A tiempo | Total |
| Noche | 60 | 340 | 400 |
| Día | 30 | 570 | 600 |
| Total | 90 | 910 | 1000 |

- P(tarde) = 0,09
- P(noche | tarde) = 60 : 90 ≈ **0,67**
- P(tarde | noche) = 60 : 400 = 0,15

Las dos últimas usan el mismo 60 y **distinto total**. Confundirlas es el fallo estrella.

## ¿Son independientes?
Si lo fueran, el porcentaje de tardones sería igual en los dos turnos. 15 % contra 5 %: no lo son. «Independientes» no significa «que no pueden ocurrir a la vez»; eso es **incompatibles**.

## Con y sin devolución
De una urna con 5 rojas y 3 azules saco dos. Las dos rojas:

- con devolución: {5/8} · {5/8} = {25/64}
- sin devolución: {5/8} · {4/7} = {5/14}

Sacar «dos a la vez» equivale a **sin** devolución.

## Contar sin listar
¿Cuántos comités de 3 personas salen de 8? 8 · 7 · 6 = 336 ordenados; cada comité se ha contado 6 veces. 336 : 6 = **56**. Si el orden importara (presidenta, tesorero, secretaria), serían los 336.

## Preguntas incómodas
¿Cómo saber cuánta gente copia en los exámenes si nadie lo confiesa? Cada persona tira una moneda **en secreto**: si sale cara, responde «sí»; si sale cruz, dice la verdad. Con 200 respuestas, unas 100 serán caras. Si hay 130 «sí», 30 vienen de las 100 cruces: el **30 %** copia. Nadie puede ser acusado. Haced la encuesta en clase con una pregunta más ligera y calculad el resultado.
