## ¿Es justo este juego?
Abril y Ciro tiran dos monedas. Si salen dos caras, gana Abril. Si salen dos cecas, gana Ciro. Si sale una de cada una, nadie gana. ¿Es justo? Sí. ¿Pasa seguido que no gane nadie?

!ptree C:1/2 X:1/2 ; C:1/2 X:1/2 ; C:1/2 X:1/2 | C es cara, X es ceca

Hay cuatro finales: CC, CX, XC y XX. En dos de ellos no gana nadie. ¡La mitad de las veces! CX y XC parecen lo mismo, pero son **dos maneras distintas** de llegar.

## Palabras y números
La probabilidad se puede escribir como fracción: casos que sirven sobre casos posibles.

| Con un dado | Sirven | Probabilidad |
| sacar 5 | 1 | {1/6} |
| sacar par | 3 | {3/6} |
| sacar menos de 7 | 6 | {6/6}, seguro |
| sacar 8 | 0 | 0, imposible |

Va de 0 (imposible) a 1 (seguro). Nunca puede dar más de 1.

## Comparar bolsas
!bag 3r 2b / 4r 6b | ¿En cuál es más probable sacar roja?

Primera: 3 de 5. Segunda: 4 de 10, que es 2 de 5. **Gana la primera**, aunque tenga menos rojas. Comparar solo las rojas lleva a elegir mal. <!--wrong-->

::: Agregar para emparejar
? En una bolsa hay 5 rojas y 2 azules. ¿Cuántas azules agrego para que los dos colores tengan las mismas posibilidades?
Tiene que haber la misma cantidad: 5 y 5.
= 3 azules
:::

## Ruletas con partes distintas
!spin 2r 1b 1y | El rojo ocupa la mitad

Hay tres colores, pero el rojo no tiene un tercio de las posibilidades: tiene la mitad. Solo se pueden contar casos si son **igual de probables**. Partí la ruleta en 4 sectores iguales y ahí sí: 2 de 4.

## Los números de la suerte
En una rifa del 1 al 100, ¿conviene más el 7 que el 100? Los dos tienen {1/100}. ¿Y comprar dos números? Ahora tenés {2/100}. El doble de posibilidades, y todavía muy poquitas.

## Lo calculado y lo que pasa
Al tirar un dado 60 veces *esperamos* unas 10 veces cada número. Es difícil que salga exactamente 10. Pueden salir 7 cuatros y 13 seises, y el dado no está cargado. Con 6000 tiradas, las diferencias se notan mucho menos.

## Laboratorio de monedas
Tirá dos monedas 40 veces. Anotá en tres columnas: dos caras, dos cecas, una y una. Antes de empezar, escribí qué esperás. Según el diagrama, la tercera columna debería juntar alrededor de 20. ¿Se acercó? Sumá tus resultados a los de otros tres compañeros y volvé a mirar.
