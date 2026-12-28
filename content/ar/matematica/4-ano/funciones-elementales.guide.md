## Cuatro formas de cambiar
- Un tanque que se llena a 20 L por minuto: **lineal**.
- La altura de una pelota: **cuadrática**.
- El tiempo de un viaje según la velocidad: **de proporcionalidad inversa**.
- Una noticia que se comparte: **exponencial**.

Reconocer la familia a la que pertenece un fenómeno permite predecirlo. Cada una deja una huella en la tabla.

## Huellas en la tabla
| x | 0 | 1 | 2 | 3 | Señal |
| lineal | 5 | 8 | 11 | 14 | sumo 3 |
| exponencial | 5 | 10 | 20 | 40 | por 2 |
| cuadrática | 5 | 6 | 9 | 14 | + 1, + 3, + 5 |

## Hipérbola
!fn -6 6 -6 6 2 2 6/x@-6:-0.6 6/x@0.6:6 | y = 6 : x. Dos ramas que se acercan a los ejes sin tocarlos

Los ejes son **asíntotas**. En y = {6//x − 2} + 1 se corren a x = 2 e y = 1. Encontrá primero las asíntotas y después dos puntos por rama.

## Exponencial: crecer según lo que hay
y = k · aˣ. En x = 0 vale k. Si a > 1, crece; si está entre 0 y 1, decrece. **Nunca** llega a 0 ni es negativa.

::: Medicamento
? Se toman 400 mg y cada 6 horas queda la mitad. ¿Cuánto hay a las 18 horas? ¿Y a las 9?
y = 400 · 0,5^(t/6)
t = 18: 400 · 0,125 = 50 mg
t = 9: 400 · 0,5^(1,5) ≈ 141 mg
= 50 mg y 141 mg
:::

A las 9 horas no quedan 150, el promedio entre 200 y 100. La exponencial no baja en línea recta. <!--wrong-->

## Logarítmica: la otra cara
Si y = 2ˣ dice cuánto hay después de x días, y = log₂ x dice cuántos días hacen falta. Sus gráficos son simétricos respecto de la recta y = x. Pasa por (1; 0), y su dominio son solo los positivos.

## Crecer despacio, crecer rápido
| x | 10 | 20 | 30 |
| x² | 100 | 400 | 900 |
| 2ˣ | 1024 | 1.048.576 | 1.073.741.824 |
| log₂ x | 3,3 | 4,3 | 4,9 |

Tarde o temprano, toda exponencial creciente supera a cualquier potencia.

## Transformaciones que sirven para todas
f(x) + k sube; f(x − h) va a la derecha; −f(x) se da vuelta hacia abajo; f(−x), de izquierda a derecha. Aprendelas una vez y dibujá cientos de funciones.

## Funciones por partes
Una tarifa: hasta 5 km, $3.000; después, $400 por km adicional. f(x) = 3000 si x ≤ 5, y 3000 + 400(x − 5) si x > 5. El gráfico es horizontal y luego sube. En x = 5 las dos partes coinciden: no hay salto.

## Enfriar un té
Serví té bien caliente (con ayuda de un adulto) y medí la temperatura cada 3 minutos durante media hora. Restale a cada valor la temperatura del ambiente. Dividí cada diferencia por la anterior. ¿Es casi constante? Escribí la fórmula y predecí cuándo estará a 40 °C. ¿Qué cambia si tapás la taza? ¿Es otra k u otra base?
