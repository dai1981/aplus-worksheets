## El tablero y los granos
Una leyenda dice que el inventor del ajedrez pidió un grano de trigo por la primera casilla, dos por la segunda, cuatro por la tercera, y así hasta la 64. El rey se rio. Después hicieron la cuenta.

En la última casilla: 2⁶³, más de 9 trillones de granos. Es mucho más de lo que se cosecha en el mundo en un año. **Multiplicar** siempre termina ganándole a sumar.

## Dos maneras de crecer
| | Aritmética | Geométrica |
| Regla | sumo d | multiplico por r |
| Ejemplo | 5; 8; 11; 14 | 5; 10; 20; 40 |
| Término n | a₁ + (n − 1)d | a₁ · rⁿ⁻¹ |

Para reconocerla, restá términos seguidos; si no da constante, dividí.

El «n − 1» aparece porque hasta el primer término todavía no diste ningún paso. Poner n · d corre toda la sucesión un lugar. <!--wrong-->

## La suma del chico Gauss
1 + 2 + … + 100. Sumá las puntas: 101. El segundo y el anteúltimo: 101. Hay 50 parejas: **5050**. De ahí sale Sₙ = (a₁ + aₙ) · n : 2.

::: Un anfiteatro
? La primera fila tiene 18 butacas y cada una tiene 4 más. Son 15 filas.
a₁₅ = 18 + 14 · 4 = 74
(18 + 74) · 15 : 2
= 690 butacas
:::

## Encontrar la regla con dos datos
En una aritmética, a₃ = 11 y a₈ = 31. Entre ellos hay 5 pasos y 20 de diferencia: d = 4. a₁ = 11 − 8 = 3.

En una geométrica, a₂ = 6 y a₅ = 48: tres pasos, 48 : 6 = 8 = r³. r = 2.

## Suma geométrica
1 + 2 + 4 + 8 + … con 10 términos: (2¹⁰ − 1) : (2 − 1) = 1023. ¿Por qué? Llamá S a la suma. 2S es la misma, corrida. Al restar se cancela casi todo.

Con razón entre −1 y 1 pasa algo increíble: se pueden sumar **infinitos** términos. {1/2} + {1/4} + {1/8} + … = 1. La fórmula: a₁ : (1 − r).

## Decimales periódicos, otra vez
0,777… = 0,7 + 0,07 + 0,007 + … Es geométrica con r = 0,1. Suma: 0,7 : 0,9 = {7/9}. La generatriz era una progresión disfrazada.

## Interés compuesto
$100.000 al 3 % mensual: cada mes se multiplica por 1,03. Después de 12 meses, 100.000 · 1,03¹² ≈ $142.576. Con interés simple, 136.000.

## Otras sucesiones
1; 1; 2; 3; 5; 8; 13… no es ni una ni otra: cada término es la suma de los dos anteriores. Se define *por recurrencia*. El cociente entre vecinos se acerca a 1,618…

## Pelota que rebota
Dejá caer una pelota desde 1 m contra una pared con regla, y filmá en cámara lenta. Anotá las alturas de los primeros cuatro rebotes. Dividí cada una por la anterior. ¿La razón es más o menos constante? Predecí el sexto. Si rebotara para siempre, ¿la distancia total recorrida sería infinita? Calculala con la fórmula.
