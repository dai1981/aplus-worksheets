## Dos rectas en el espacio
En un plano solo hay paralelas o secantes. En el espacio aparece una posición nueva: **se cruzan**, como un puente y el río.

| Directores | [PQ, u, v] | Posición |
| proporcionales | — | paralelas o coincidentes |
| no proporcionales | = 0 | se cortan |
| no proporcionales | ≠ 0 | **se cruzan** |

En el primer caso, prueba si un punto de una está en la otra.

::: r: (1, 0, 0) + λ(1, 1, 0) y s: (0, 0, 2) + μ(1, −1, 0)
? PQ = (−1, 0, 2)
[[|−1 0 2; 1 1 0; 1 −1 0|]] = 2(−1 − 1) = −4
No es 0.
= Se cruzan
:::

Se ve en el dibujo mental: una va por el suelo y la otra, a 2 de altura.

## Ángulos: seno o coseno
- Recta–recta y plano–plano: **coseno**.
- Recta–plano: **seno**.

¿Por qué? Porque en el plano usamos su normal, que está a 90° del plano. Si calculas el coseno, obtienes el ángulo complementario.

El valor absoluto del numerador garantiza el ángulo agudo, que es el que se pide.

Atajo: ¿perpendiculares? Recta y plano, si director y normal son **proporcionales**. Paralelos, si su producto escalar es 0. Muchos lo recuerdan justo al revés.

## Distancias
| De… a… | Cómo |
| punto a plano | sustituir y dividir entre \|n\| |
| punto a recta | \|AP × u\| : \|u\| |
| recta a plano paralelo | un punto de la recta al plano |
| planos paralelos | un punto de uno al otro |
| rectas que se cruzan | \|[PQ, u, v]\| : \|u × v\| |

En el ejemplo de arriba: 4 : |(0, 0, −2)| = 4 : 2 = **2**. La diferencia de alturas. ¡Claro!

Antes de aplicar una fórmula de distancia, comprueba la **posición**: si se cortan, es 0.

## De dónde sale la fórmula punto-recta
|AP × u| es el área de un paralelogramo de base |u|. Área entre base: altura. La altura es la distancia. Entenderla vale por no olvidarla.

## Puntos con condiciones
¿Qué puntos de r: (λ, 1, 2λ) están a distancia 3 del plano 2x + 2y + z − 1 = 0?

|2λ + 2 + 2λ − 1| : 3 = 3 → |4λ + 1| = 9 → λ = 2 o λ = −{5/2}. **Dos** puntos: (2, 1, 4) y (−{5/2}, 1, −5). El valor absoluto siempre se abre en dos.

## Simétrico respecto a un plano
De P(1, 1, 1) respecto a x + y + z = 0. Perpendicular: (1 + t, 1 + t, 1 + t). Corte: si 3 + 3t se anula, t = −1 y M es (0, 0, 0). P′ = (−1, −1, −1). Con t = −2 habrías llegado directamente: el doble de camino.

## ¿Chocarán los aviones?
Un avión A sigue (0, 0, 9) + t(12, 5, 0) y B sigue (60, −40, 10) + t(3, 14, 0), en kilómetros y minutos. ¿Se cruzan sus trayectorias? ¿A qué distancia mínima pasan sus **rutas**? ¿Y los **aviones**, que no pasan a la vez por el mismo sitio? Son dos preguntas distintas. Para la segunda, escribe la distancia en función de t y busca su mínimo.
