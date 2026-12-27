## Acercarse sin llegar
f(x) = {(x² − 9)//(x − 3)} no existe en 3. Pero mira:

| x | 2,9 | 2,99 | 3,01 | 3,1 |
| f(x) | 5,9 | 5,99 | 6,01 | 6,1 |

Se acerca a **6**. El límite habla del camino, no del destino. Lo que valga f(3), o que no valga nada, da igual.

## Qué hacer según lo que sale al sustituir
| Sale | Entonces |
| un número | ya está |
| {k/0}, con k ≠ 0 | infinito: mira los laterales |
| {0/0} | factoriza o conjugado |
| {∞//∞} | grados |
| ∞ − ∞ | opera o conjugado |
| {k//∞} | 0 |

{0/0} **no** es 0, ni 1, ni «no existe». Es un aviso: hay que trabajar más.

::: x → 4 de {(√x − 2)//(x − 4)}
? Sale {0/0} y hay raíz: conjugado.
Multiplico por √x + 2 arriba y abajo.
{(x − 4)//((x − 4)(√x + 2))}
Simplifico: {1//(√x + 2)}
= {1/4}
:::

## Laterales
{1//(x − 2)} cuando x → 2: con 2,001 da 1000; con 1,999, −1000. Por la derecha +∞, por la izquierda −∞. No hay límite, pero sí **asíntota vertical** x = 2.

En una función a trozos, el punto de unión se estudia siempre por los dos lados.

## En el infinito mandan los grandes
{(3x² − 100x)//(x² + 5)}: cuando x es un millón, 100x es calderilla frente a 3x². Tiende a **3**.

- grado de arriba mayor → ±∞
- iguales → cociente de coeficientes
- grado de abajo mayor → 0

Y la carrera completa: ln x, después x, x², x¹⁰⁰, y muy por delante, eˣ.

## Asíntotas
!fn -4 8 -6 10 2 2 (2*x+1)/(x-2)@-4:1.6 (2*x+1)/(x-2)@2.55:8 2@-4:8 | y = (2x + 1)/(x − 2): horizontal y = 2, vertical x = 2.

- *Verticales:* donde el denominador se anula y el numerador no.
- *Horizontal:* el límite en el infinito.
- *Oblicua:* si el grado de arriba es uno más; se obtiene dividiendo.

Una curva **puede** cortar a su asíntota horizontal. A la vertical, no.

## Continuidad y sus roturas
1. **Evitable:** hay límite, pero f(a) falta o está en otro sitio. Se arregla con un punto.
2. **Salto finito:** los laterales son distintos.
3. **Salto infinito:** alguno es ±∞.

¿Para qué k es continua f(x) = x² + k si x < 1; 3x + 2 si x ≥ 1? 1 + k = 5 → **k = 4**.

## El número e
Calcula (1 + {1/n})ⁿ para n = 1, 10, 100, 1000 y 1 000 000. Sube cada vez menos y se queda en 2,71828… Es el dinero que tendrías si 1 € al 100 % anual se capitalizara a cada **instante**. Un límite ha fabricado un número nuevo.

## Discute con Zenón
Para cruzar una habitación, recorres la mitad, luego la mitad de lo que queda, y así. Infinitos pasos. ¿Cómo es que llegas? Escribe la suma de los n primeros tramos, halla su límite y redacta una respuesta de diez líneas para Zenón. Incluye también los **tiempos** de cada tramo: ahí está la clave.
