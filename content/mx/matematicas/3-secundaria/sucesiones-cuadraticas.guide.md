## Saludos en una fiesta
Si 2 personas se saludan, hay 1 saludo. Con 3 personas, 3. Con 4, 6. Con 5, 10. ¿Cuántos con 20? Las diferencias son 2, 3, 4…: cambian, pero cambian **parejo**. Eso es una progresión cuadrática.

| Personas | 2 | 3 | 4 | 5 | 6 |
| Saludos | 1 | 3 | 6 | 10 | 15 |
| 1.ª diferencia | | 2 | 3 | 4 | 5 |
| 2.ª diferencia | | | 1 | 1 | 1 |

Cada una de n personas saluda a n − 1, y cada saludo se contó dos veces: n(n − 1) ÷ 2. Con 20: 190.

## ¿Por qué la segunda diferencia es constante?
Mira n²: 1, 4, 9, 16. Para pasar de un cuadrado al siguiente agregas una escuadra: 3, 5, 7… Cada escuadra tiene **2** cuadritos más que la anterior.

!draw 330 120 ; r 20 85 22 22 G ; r 70 63 44 44 O ; r 70 85 22 22 G ; r 145 41 66 66 Y ; r 145 63 44 44 O ; r 145 85 22 22 G ; t 31 80 "1" 13 K ; t 92 58 "+3" 13 K ; t 178 36 "+5" 13 K | Cada escuadra crece 2

Por eso, si la segunda diferencia es 2, aparece n². Si es 6, 3n².

## Encontrar la regla en tres renglones
::: 5, 12, 23, 38, 57
? ¿Cuál es la regla?
Diferencias 7, 11, 15, 19; segunda: 4. Empieza con 2n².
2n² vale 2, 8, 18, 32, 50. Lo que falta: 3, 4, 5, 6, 7.
Lo que falta es lineal: n + 2.
= 2n² + n + 2
:::

El truco es **restar** la parte cuadrática y quedarse con algo lineal, que ya sabes resolver. Comprueba con el quinto: 50 + 5 + 2 = 57.

## Lineal o cuadrática
| Sucesión | Diferencias | Tipo |
| 4, 7, 10, 13 | 3, 3, 3 | lineal |
| 4, 7, 12, 19 | 3, 5, 7 | cuadrática |
| 4, 8, 16, 32 | 4, 8, 16 | ninguna: se duplica |

En la última, las segundas diferencias tampoco son constantes. No todo lo que se acelera es cuadrático.

## Preguntar al revés
¿Qué lugar ocupa 401 en n² + 1? n² = 400, n = 20. ¿Está el 200? n² = 199: no hay entero. No pertenece.

## Diagonales
Un polígono de n lados tiene n(n − 3) ÷ 2 diagonales. Triángulo 0, cuadrado 2, pentágono 5, hexágono 9. Diferencias: 2, 3, 4. Es la hermana de los saludos.

## Caída de una pelota
Un objeto que cae recorre cerca de 5, 20, 45, 80 metros al terminar cada segundo: 5t². Galileo notó que los tramos seguían 1, 3, 5, 7: los números impares.

## Fichas y figuras
Con fichas o frijoles construyan las cuatro primeras figuras de una sucesión inventada por ustedes: marcos, escaleras o flores. Cuenten, hagan la tabla de diferencias y encuentren la regla. Pasen a otro equipo solo la figura 1, 2 y 3; debe predecir cuántas fichas lleva la 10. Si las reglas de los dos equipos se ven distintas, desarrollen ambas: ¿son equivalentes?
