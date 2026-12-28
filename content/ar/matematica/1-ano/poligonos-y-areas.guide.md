## Loteo en la ruta
Un agrimensor mide un terreno de cuatro lados desparejos. No hay fórmula para «cuadrilátero cualquiera», pero hay un método que no falla: **triangular**. Una diagonal lo parte en dos triángulos. De cada uno mide base y altura.

!draw 320 160 ; p L 40,130 270,130 230,30 90,50 ; - 40,130 230,30 R 2 ; t 185 105 "1" 16 K ; t 110 75 "2" 16 K | Cualquier polígono se parte en triángulos

## Cada fórmula, una razón
| Figura | Área | Viene de |
| paralelogramo | b · h | cortar y trasladar |
| triángulo | b · h : 2 | medio paralelogramo |
| trapecio | (B + b) · h : 2 | dos juntos |
| rombo | D · d : 2 | medio rectángulo |
| regular | P · ap : 2 | n triángulos |

En el polígono regular: n triángulos de base l y altura ap. n · l · ap : 2, y n · l es el perímetro.

## ¿Qué pasa si…?
- Si aumento la base un 10 % y la altura un 10 %, el área crece 1,1 · 1,1 = 1,21: un **21 %**.
- Si aumento una 10 % y disminuyo la otra 10 %, queda 0,99: baja 1 %.
- Si triplico todo, el perímetro se triplica y el área se multiplica por 9.

::: Con álgebra
? Un trapecio tiene área 84 cm², altura 7 cm y la base mayor es el doble de la menor.
(2x + x) · 7 : 2 = 84
21x = 168
x = 8
= bases de 8 y 16 cm
:::

## La altura de afuera
En un triángulo con un ángulo obtuso, la altura desde el vértice puede caer en la prolongación de la base. Igual es la distancia perpendicular. Usar el lado inclinado en su lugar da siempre **de más**. <!--wrong-->

## Áreas sombreadas
Dos caminos: sumar las partes o restar lo que sobra. Un marco de 40 × 30 cm con un vidrio de 34 × 24: 1200 − 816 = 384 cm². ¿Y si conocés el ancho del marco, 3 cm? El vidrio mide 6 cm menos de cada lado, no 3.

## Perímetro fijo, área máxima
Con 40 m de alambre, un corral rectangular de lados x y 20 − x encierra x · (20 − x).

| x | 2 | 5 | 8 | 10 | 12 |
| área | 36 | 75 | 96 | 100 | 96 |

El máximo es el cuadrado. ¿Y si un lado es una pared que ya existe? Entonces la respuesta cambia: 10, 20 y 10 dan 200 m². Verificalo.

## Triángulos congruentes
Dos triángulos con los tres lados iguales son iguales, superponibles. También con dos lados y el ángulo comprendido, o un lado y sus dos ángulos. Con tres ángulos no: pueden ser uno ampliación del otro.

## Mapa de tu manzana
Con una imagen satelital y su escala, calculá la superficie de tu manzana, de una plaza y de un estadio. Partí en polígonos simples. Compará con el dato oficial si existe. ¿De cuánto fue tu error en porcentaje? Explicá de dónde puede venir: de la escala, del contorno, del redondeo.
