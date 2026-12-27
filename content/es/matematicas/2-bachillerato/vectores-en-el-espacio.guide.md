## Un rincón de la habitación
Mira un rincón del suelo: tres aristas perpendiculares. Son los ejes. La lámpara está en (2, 3, 2,4): dos metros por una pared, tres por la otra y 2,4 de alto. Su distancia al rincón: √(4 + 9 + 5,76) ≈ **4,33 m**. Pitágoras, dos veces.

## ¿Independientes?
Tres vectores son **dependientes** si están en un mismo plano. Se decide con un determinante:

[[|1 2 0; 3 1 1; 1 −3 1|]] = 1(1 + 3) − 2(3 − 1) + 0 = 0

Dependientes. En efecto, w = v − 2u. Si no fuera 0, formarían una **base**.

## Tres productos, tres resultados
| Producto | Resultado | Sirve para |
| escalar u · v | número | ángulos, perpendicularidad |
| vectorial u × v | **vector** | perpendicular común, áreas |
| mixto [u, v, w] | número | volúmenes, coplanarios |

Escribir «u × v = 5» no tiene sentido. Es un error que delata.

## El vectorial con cuidado
::: u = (2, 1, −1), v = (1, 3, 2)
? Desarrollo por la fila de i, j, k.
i: 1 · 2 − (−1) · 3 = 5
j: −(2 · 2 − (−1) · 1) = −5
k: 2 · 3 − 1 · 1 = 5
Compruebo: (5, −5, 5) · u = 10 − 5 − 5 = 0 y con v, 5 − 15 + 10 = 0
= (5, −5, 5)
:::

El signo menos de la **j** es la mayor fuente de fallos. Los dos productos escalares lo detectan en cinco segundos.

v × u = −(u × v). El orden cambia el sentido.

## Áreas y volúmenes
- Paralelogramo: |u × v|. Aquí, √75 ≈ 8,66.
- **Triángulo:** la mitad.
- Paralelepípedo: valor absoluto del mixto.
- **Tetraedro:** la sexta parte.

Para el triángulo ABC usa AB y AC, los dos desde el mismo vértice.

¿Cuatro puntos están en un mismo plano? [AB, AC, AD] = 0.

## Con condiciones
Vectores perpendiculares a u = (1, 1, 0) y v = (0, 1, 1) de módulo 6. u × v = (1, −1, 1), módulo √3. Unitario por ±6: ±(2√3, −2√3, 2√3). Hay **dos**, uno para cada lado.

Halla k para que (k, 2, 1) y (3, −1, k) sean perpendiculares: 3k − 2 + k = 0 → k = {1/2}.

## En física, por todas partes
El momento de una fuerza es r × F: por eso es más fácil abrir una puerta empujando **lejos** de las bisagras y en perpendicular. La fuerza magnética sobre una carga es q(v × B): perpendicular a su movimiento, y la hace girar.

## Regla de la mano derecha
Apunta los dedos en la dirección de u y ciérralos hacia v: el pulgar señala u × v. Comprueba con los ejes: i × j = k. ¿Y j × i? ¿Y k × i? Haz una tabla 3 × 3 con todos los productos de i, j y k. Averigua después si (u × v) × w es igual a u × (v × w), con un ejemplo. La respuesta sorprende.
