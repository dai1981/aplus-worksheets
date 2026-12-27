## Ver que es cierto, demostrar que lo es
En secundaria acomodaste cuatro triángulos dentro de un cuadrado. Ahora una demostración con **semejanza**. En un triángulo rectángulo traza la altura sobre la hipotenusa c.

!draw 320 150 ; p L 40,120 280,120 100,16 ; - 100,16 100,120 O 3 ; r 100 108 12 12 W ; t 58 62 "b" 16 K ; t 204 58 "a" 16 K ; t 70 140 "p" 15 G ; t 190 140 "q" 15 G ; t 113 78 "h" 15 O | La altura crea dos triángulos semejantes al grande

- El de la derecha y el grande: {a/c} = {q/a}, entonces a² = cq.
- El de la izquierda y el grande: {b/c} = {p/b}, entonces b² = cp.
- Suma: a² + b² = c(p + q) = c × c = **c²**.

De paso obtuviste h² = pq.

## Congruentes: ¿qué basta?
| Criterio | Basta | ¿Por qué convence? |
| LLL | tres lados | tres varillas atornilladas no se deforman |
| LAL | dos lados y el ángulo **entre** ellos | un compás abierto fijo |
| ALA | un lado y los dos ángulos en él | dos miradas que se cruzan |

AAA no: da semejanza, no congruencia. LLA tampoco: a veces hay dos triángulos posibles.

## Escuadra con una cuerda
Una cuerda con 12 tramos iguales, tensada en 3, 4 y 5, forma un ángulo recto. Es el **recíproco** de Pitágoras. Sirve para trazar cimientos. Si a² + b² es mayor que c², el triángulo es acutángulo; si es menor, obtusángulo.

::: Dos usos seguidos
? Un cable va de la punta de un poste de 8 m a una estaca a 6 m del pie. A media altura del poste sale otro cable paralelo. ¿Cuánto mide?
Primero: √(64 + 36) = 10 m.
El triángulo chico tiene razón {1/2}.
= 5 m
:::

## Áreas y semejanza
Razón de lados k; de áreas, **k²**. Un mapa al doble ocupa cuatro veces más papel. En cuerpos, volumen k³.

## Cuadriláteros cíclicos
¿Por qué los ángulos opuestos suman 180°? Cada ángulo inscrito mide la mitad de su arco. Los arcos de dos ángulos opuestos completan los 360°. La mitad: 180°. Por eso todo rectángulo cabe en una circunferencia, y un rombo que no sea cuadrado, no.

## El triángulo de Napoleón
Dibuja **cualquier** triángulo. Sobre cada lado construye, hacia afuera, uno equilátero. Marca el centro de cada uno. Une los tres centros: siempre sale un triángulo **equilátero**. Lleva el nombre de Napoleón Bonaparte, aficionado a la geometría, aunque no hay certeza de que lo haya descubierto.

Construirlo en GeoGebra y arrastrar los vértices convence; no demuestra. La demostración usa congruencia, semejanza y ángulos inscritos: todo lo de esta progresión.

## Errores de cuidado
- Escribir los vértices en desorden: si ABC es semejante a DEF, A va con D.
- Usar razones cruzadas: chico ÷ grande de un lado y grande ÷ chico del otro.
- Suponer que un ángulo “se ve” recto.

## Investigación con GeoGebra
Construyan el triángulo de Napoleón. Midan los lados del triángulo de los centros. Muevan los vértices originales: ¿sigue equilátero cuando el original casi se aplasta? Hagan los equiláteros hacia **adentro**: ¿qué pasa? Resten las áreas de los dos triángulos de centros y compárenlas con el área original. Formulen una conjetura por escrito, distinguiendo lo que observaron de lo que podrían demostrar.
