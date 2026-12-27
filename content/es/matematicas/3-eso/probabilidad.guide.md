## Multiplicar por la rama
¿Por qué se **multiplica**? Imagina 420 partidas con una urna de 3 rojas y 4 azules. En {3/7} de ellas, 180, sale roja primero. De esas 180, en {2/6} sale roja otra vez: 60. 60 de 420 es {1/7}, que es {3/7} · {2/6}. Una fracción **de** una fracción.

## ¿Se devuelve o no?
| Urna 3 R y 4 A | Con devolución | Sin devolución |
| P(RR) | {3/7} · {3/7} = {9/49} | {3/7} · {2/6} = {1/7} |
| P(una de cada) | 2 · {12/49} = {24/49} | 2 · {12/42} = {4/7} |

Sin devolver, el segundo sorteo **depende** del primero. Sacar dos a la vez es lo mismo que sin devolución.

El «2 ·» aparece porque hay dos caminos: RA y AR.

## Al menos uno
::: Cuatro lanzamientos
? ¿Es más probable sacar al menos un 6 en cuatro tiradas, o no sacar ninguno?
Ninguno: ({5/6})⁴ = {625/1296} ≈ 0,48
Al menos uno: 1 − 0,48 = 0,52
= Sacar alguno, por poco
:::

Con esta apuesta ganaba dinero el caballero de Méré en el siglo XVII. Cuando cambió las reglas empezó a perder y pidió ayuda a Pascal. De sus cartas con Fermat **nació** la teoría de la probabilidad.

## Tablas de contingencia
| | Repite curso | No repite | Total |
| Va a clases extra | 2 | 38 | 40 |
| No va | 9 | 51 | 60 |
| **Total** | 11 | 89 | 100 |

- P(va y repite) = {2/100}.
- P(repite) = {11/100}.
- P(repite, **sabiendo** que va) = {2/40} = 5 %.

La tercera cambia el total: solo miro la primera fila. La palabra «sabiendo que» (o «entre los que…») encoge el mundo.

(Los datos son inventados.)

## Independientes o no
A y B son independientes si saber que ha ocurrido A no cambia la probabilidad de B. Dos tiradas de dado: sí. Llover hoy y llover mañana: no, el tiempo tiende a repetirse.

Ojo: *independientes* no es *incompatibles*. Si dos sucesos no pueden pasar a la vez, saber que uno ha ocurrido te lo dice **todo** sobre el otro.

## Cumpleaños
En una clase de 23, ¿qué probabilidad hay de que dos cumplan años el mismo día? Más del **50 %**. Con 30, cerca del 70 %. Parece imposible porque pensamos en «alguien como yo», pero hay 253 parejas distintas. Compruébalo en las clases de tu instituto.

## Una prueba médica
Una enfermedad afecta a 1 de cada 1000. El test acierta el 99 % de las veces. Te da positivo. ¿Estás enfermo? Piensa en 100 000 personas: 100 enfermas, 99 dan positivo. De las 99 900 sanas, el 1 %, 999, **también**. De 1098 positivos, solo 99 están enfermos: un 9 %. Por eso los médicos repiten las pruebas antes de decidir.

## Simulación
Programa (o haz en una hoja de cálculo) 1000 grupos de 23 cumpleaños al azar y cuenta en cuántos hay coincidencia. ¿Qué frecuencia te sale? Prueba con 10, 40 y 60 personas y dibuja la gráfica.
