## Un plano con nombres
En el plano de una ciudad, el hospital está en (3, 5) y el club en (5, 3). Si el taxista confunde el orden, llega a otro barrio.

!xy 8 1 Hospital,3,5 Club,5,3 Plaza,6,6 | Primero hacia la derecha, después hacia arriba

El primer número es la distancia hacia la **derecha**. El segundo, hacia **arriba**. El (0, 0) es la esquina de donde sale todo: el *origen*.

## Pares especiales
- (4, 0): está apoyado en el eje horizontal.
- (0, 4): está sobre el eje vertical.
- (4, 4): sobre la diagonal.

::: Completar el rectángulo
? Tres vértices de un rectángulo son (1, 2), (6, 2) y (6, 5). ¿Cuál es el cuarto?
Tiene que estar arriba de (1, 2): primer número, 1.
A la misma altura que (6, 5): segundo número, 5.
= (1, 5)
:::

Sin dibujar podés saber cuánto mide el lado de abajo: 6 − 1 = 5.

## Mover una figura
Sumale 3 al primer número de todos los vértices y la figura se corre 3 lugares a la derecha. Sumale 2 al segundo y sube 2. La figura no cambia de tamaño ni de forma. Eso es una **traslación**.

## El espejo
!mgrid .##:.../###:.../..#:.../.##:... | Pintá los que faltan para que sea simétrica

Contá desde el espejo. Cada cuadradito tiene un compañero a la **misma distancia**, del otro lado y en la misma fila. Si doblás por el eje, se tapan uno a otro.

## Buscar todos los ejes
| Figura | Ejes de simetría |
| triángulo equilátero | 3 |
| cuadrado | 4 |
| rectángulo | 2 |
| rombo | 2 |
| paralelogramo común | 0 |
| círculo | infinitos |

El paralelogramo común engaña. Parece que se puede partir por la mitad, y sí se puede: las dos partes son iguales. Pero no coinciden al **doblar**. Recortalo y comprobá.

## Arte con simetría
Los tejidos y la cerámica de muchos pueblos originarios usan figuras reflejadas y repetidas. Una guarda puede tener eje vertical, horizontal o los dos.

!guarda Rr Ge Bt Yc Bt Ge Rr | El medio de la tira es un eje: izquierda y derecha se espejan

¿Cómo seguirías el tejido para que haya otro eje?

## El error de contar puntos
Para reflejar un punto que está a 2 cuadraditos del eje, algunos cuentan 2 desde el *punto*. <!--wrong--> Hay que contar 2 **desde el eje**, hacia el otro lado.

## Dibujo por dictado de coordenadas
Hacé un animal con rectas en una cuadrícula de 10 por 10. Escribí sus vértices en orden. Que otra persona lo reproduzca. Después pedile que dibuje su **reflejo** respecto de la línea vertical que pasa por el 10. ¿Qué número cambia en cada par y cuál queda igual?
