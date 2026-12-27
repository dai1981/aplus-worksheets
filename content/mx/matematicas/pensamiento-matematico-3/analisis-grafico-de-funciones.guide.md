## Leer una gráfica como quien lee una ruta
Imagina que caminas sobre la curva, de izquierda a derecha. ¿Subes o bajas? ¿Dónde está la cima? ¿El camino se curva como tazón o como sombrero? ¿Hay un hoyo? Con esas preguntas describes cualquier función antes de tocar una fórmula.

!fn -3 3 -4 6 1 1 x^3-3*x+1 .A,-1,3 .B,1,-1 .I,0,1 | A cima, B valle, I cambio de curvatura

- Crece hasta x = −1, baja entre −1 y 1, vuelve a crecer.
- Máximo **relativo** 3 en x = −1; mínimo relativo −1 en x = 1.
- No hay máximo absoluto: a la derecha sube sin parar.

Los intervalos se dan con **x** (dónde), los extremos con **y** (cuánto).

## Subir de dos formas
| | Tazón (cóncava hacia arriba) | Sombrero (hacia abajo) |
| Sube | cada vez más rápido | cada vez más lento |
| Baja | cada vez más lento | cada vez más rápido |

“Los contagios siguen subiendo, pero cada vez menos”: sube y es sombrero. La noticia buena está en la **concavidad**, no en la altura. El punto donde cambia es el de *inflexión*.

## Simetría: medio trabajo gratis
- **Par**: doblar por el eje y. x², |x|, cos x.
- **Impar**: girar media vuelta alrededor del origen. x³, {1/x}, sen x.
- La mayoría no es ni una ni otra: x² + x.

::: ¿Par, impar o nada?
? f(x) = x⁴ − 3x² + 2, g(x) = x³ + 1
f(−x) = x⁴ − 3x² + 2: igual a f.
g(−x) = −x³ + 1: no es g ni −g.
= f es par; g no tiene ninguna de las dos simetrías
:::

En polinomios: solo exponentes pares (la constante cuenta como exponente 0) → par; solo impares → impar. El + 1 le quitó la simetría a g.

## Periodicidad
Si f(x + p) = f(x) siempre, el dibujo se repite cada p. El electrocardiograma, la marea, el consumo de luz por día. Basta estudiar **un** periodo.

## Huecos, saltos y paredes
La tarifa de estacionamiento salta cada hora. {1/x} se dispara cerca de 0. Son interrupciones, y las verás con detalle en continuidad.

## Extremos en los bordes
f(x) = x² con x de −1 a 3. El mínimo, 0, está en el vértice; el máximo, 9, en el **borde** x = 3. Quien solo revisa cimas y valles se lo pierde.

## De la historia a la curva
“La fila crecía lento; al abrir otra caja empezó a bajar rápido y luego poco a poco hasta vaciarse”. Sube (tazón o recta suave), máximo al abrir, baja en forma de tazón. No necesitas números.

## La escala engaña
Mira x³ − 3x + 1 con ventana de −100 a 100: parece x³ y las ondas desaparecen. Con la calculadora prueba **varias ventanas** antes de afirmar algo.

## Telenovela de una gráfica
Recorten de un periódico o sitio oficial una gráfica real (nivel de una presa, precio, temperatura). Peguen flechas: crece, decrece, extremos relativos y absoluto, cambios de concavidad. Redacten su “telenovela” en ocho renglones con vocabulario matemático correcto. Intercámbienla sin la gráfica: el otro equipo debe dibujarla. ¿Qué faltó decir para que saliera idéntica?
