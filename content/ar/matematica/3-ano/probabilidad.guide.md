## El juego de las tres puertas
Detrás de una de tres puertas hay un auto. Elegís una. El conductor, que sabe dónde está, abre otra que no lo tiene y pregunta: «¿querés cambiar?». Casi todo el mundo dice que da igual. **No da igual**: cambiar gana 2 de cada 3 veces.

Si al principio elegiste bien ({1/3}), cambiar te hace perder. Si elegiste mal ({2/3}), cambiar te hace ganar. Simulalo con tres vasos y una bolita, treinta veces. Convence más que cualquier explicación.

## Ramas: multiplicar y después sumar
!ptree L:0.3 N:0.7 ; T:0.6 P:0.4 ; T:0.1 P:0.9 | Si llueve, llega tarde (T) con 0,6; si no, con 0,1

::: ¿Con qué probabilidad llega tarde?
? Hay dos caminos que terminan en T.
0,3 · 0,6 = 0,18
0,7 · 0,1 = 0,07
= 0,25
:::

A lo largo de una rama se **multiplica**. Entre ramas distintas se **suma**. Y las ramas que salen de un mismo punto suman 1: buena manera de detectar errores.

## La pregunta al revés
Llegó tarde. ¿Qué tan probable es que haya llovido? De los 0,25 de tardanzas, 0,18 vienen de la lluvia: 0,18 : 0,25 = **0,72**. No es 0,6. «Tarde, si llueve» y «llovió, si llegó tarde» son preguntas distintas. Confundirlas tiene hasta nombre: la falacia del fiscal. <!--wrong-->

## Un test que asusta
Una enfermedad afecta a 1 de cada 1000. El test acierta el 99 % de las veces. Te da positivo. ¿Estás enfermo? Entre 100.000 personas: 100 enfermas, 99 positivas. 99.900 sanas, 999 falsos positivos. De 1098 positivos, solo 99 están enfermos: **9 %**. Por eso los médicos piden un segundo estudio.

## Tabla de doble entrada
| | Deporte | No deporte | Total |
| Lentes | 8 | 12 | 20 |
| Sin lentes | 28 | 32 | 60 |
| Total | 36 | 44 | 80 |

- P(lentes y deporte) = {8/80}: divide por **todos**.
- P(lentes, si hace deporte) = {8/36}: divide por los que hacen deporte.
- P(deporte, si usa lentes) = {8/20}.

Tres denominadores, tres preguntas.

## Independencia
A y B son independientes si saber que pasó uno no cambia al otro. Entonces P(A ∩ B) = P(A) · P(B). Aquí: {20/80} · {36/80} = 0,1125 y {8/80} = 0,1. Parecidos, no iguales.

*Incompatibles* es otra cosa: no pueden ocurrir juntos. Dos sucesos incompatibles con probabilidad positiva nunca son independientes: si pasó uno, el otro seguro no.

## Al menos uno
Un penal se convierte el 75 % de las veces. En una serie de 5, ¿probabilidad de errar al menos uno? 1 − 0,75⁵ ≈ 1 − 0,24 = **0,76**.

## La generala
En la generala se tiran cinco dados. ¿Cuántos resultados hay? 6⁵ = 7776. ¿Cuántas generalas servidas? 6. Probabilidad: {1/1296}. ¿Y una escalera servida? Ordená cinco números distintos: 5 · 4 · 3 · 2 · 1 = 120 maneras por cada escalera. Calculá la probabilidad y compará con los puntos que da el juego. ¿Te parecen justos? Proponé una tabla de puntajes mejor.
