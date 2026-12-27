## Ramas para no olvidar nada
Dos volados. ¿Cuántos resultados hay? Mucha gente dice tres: “dos águilas, dos soles, uno y uno”. Dibuja el árbol.

!ptree A:1/2 S:1/2 ; A:1/2 S:1/2 ; A:1/2 S:1/2 | A es águila y S es sol. Dos ramas y luego dos en cada una: 4 caminos

AA, AS, SA, SS. “Uno y uno” ocurre por **dos** caminos, así que su probabilidad es {2/4} y no {1/3}.

## Tabla de doble entrada
Para dos dados, el árbol sería enorme. Usa una tabla con las sumas:

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

El 7 aparece 6 veces: {6/36} = {1/6}. El 2 y el 12, una vez: {1/36}. ¿Cuántas sumas son mayores que 9? 3 + 2 + 1 = 6: también {1/6}.

## Seguro, probable, imposible
| Evento con un dado | Probabilidad |
| sale menos que 7 | 1 (seguro) |
| sale más que 2 | {4/6} |
| sale par | {3/6} |
| sale 5 | {1/6} |
| sale 8 | 0 (imposible) |

Todo cae entre 0 y 1. Si tu fracción es mayor que 1, contaste mal los casos posibles.

::: Lo contrario
? En una bolsa hay 4 fichas rojas, 5 verdes y 3 azules. ¿Probabilidad de que **no** sea verde?
Total: 12. No verdes: 4 + 3 = 7.
= {7/12}. También: 1 − {5/12}
:::

A veces es más fácil calcular lo que no quieres y restar de 1.

## Contar combinaciones
Uniforme de deportes: 3 playeras, 2 shorts, 2 gorras. El árbol se abre 3, luego 2, luego 2: 3 × 2 × 2 = 12 conjuntos. Multiplicar cuenta las hojas sin dibujar todas las ramas.

## Lo que debe pasar y lo que pasó
Lanzas un dado 60 veces. *Esperas* unos 10 cincos. Salen 13. ¿Está cargado? No necesariamente. Con 6 000 lanzamientos y 1 300 cincos, sí sospecharía: esperabas 1 000. Entre más repeticiones, más se parece la frecuencia relativa a la probabilidad.

## Con y sin regresar
Bolsa con 2 rojas y 2 azules. Sacas una roja y **no** la devuelves. Ahora quedan 1 roja y 2 azules: la probabilidad de roja bajó de {1/2} a {1/3}. Si la devuelves, sigue en {1/2}. Lee el problema con lupa.

## ¿Es justo?
*Piedra, papel o tijera*: haz la tabla de 3 × 3. De 9 casos, 3 gana una persona, 3 la otra y 3 empatan. Es justo. Ahora inventa una regla que lo haga injusto y calcula cuánto.

## Feria de probabilidad
Diseñen un juego de feria con ruleta, dados o fichas. Escriban las reglas, el árbol o la tabla y la probabilidad de ganar. Debe ser atractivo, pero la casa no puede perder siempre: si cobran 2 fichas y el premio es de 5, ¿qué probabilidad de ganar hace que quede parejo? Dos quintos. Pruébenlo 50 veces y comparen la frecuencia con la teoría. Terminen con un cartel: *“¿Por qué, a la larga, en los juegos de apuesta gana la casa?”*
