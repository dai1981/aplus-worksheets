## La marea de Puerto Madryn
En el golfo Nuevo, el mar sube y baja varios metros dos veces por día. Si la altura media es 4 m, la amplitud 2,5 m y el ciclo dura unas 12,4 horas, un modelo es h = 4 + 2,5 · sen(2π · t : 12,4). Con esa función se sabe a qué hora se puede pasar por la playa. La trigonometría dejó de ser «de triángulos» y pasó a ser **de ciclos**.

## Radianes: medir con el radio
Un radián es el ángulo cuyo arco mide lo mismo que el radio. La vuelta entera son 2π. Para convertir: 180° = π.

| Grados | 30 | 45 | 60 | 90 | 270 |
| Radianes | {π//6} | {π//4} | {π//3} | {π//2} | {3π//2} |

Longitud de arco: s = r · α, así de corta… solo si α está en radianes. Si la calculadora está en DEG y escribís sen(2), calculás el seno de 2 grados: 0,035 en vez de 0,909. <!--wrong-->

## La circunferencia lo explica todo
!draw 320 210 ; o 160 105 85 W ; > 50,105 275,105 K ; > 160,205 160,5 K ; - 160,105 220,45 R 4 ; - 160,105 100,45 B 4 ; ~ 220,45 220,105 N 2 ; ~ 100,45 100,105 N 2 ; ~ 100,45 220,45 N 1 ; t 238 40 "45°" 14 R ; t 78 40 "135°" 14 B | Misma altura: mismo seno. Lados opuestos: coseno de signo contrario

- sen(180° − α) = sen α
- cos(180° − α) = −cos α
- sen(−α) = −sen α, cos(−α) = cos α

Para 240°: referencia 60°, tercer cuadrante, los dos negativos: sen = −{√3//2}, cos = −{1/2}.

## Suma de ángulos
sen(a + b) **no** es sen a + sen b. Con 30° y 60° daría 1,37, y ningún seno supera 1. La fórmula verdadera mezcla: sen a · cos b + cos a · sen b.

::: cos 15°
? 15 = 45 − 30
cos 45 · cos 30 + sen 45 · sen 30
{√6 + √2//4}
= ≈ 0,966
:::

## Ecuaciones: buscar todas
2 sen x = 1 entre 0° y 360°: sen x = 0,5. x = 30°, y también **150°**. La calculadora solo muestra una. En general, + 360° · k.

cos 2x = cos x: 2cos²x − cos x − 1 = 0. cos x = 1 o −{1/2}. x = 0°, 120°, 240°. No dividas nunca por sen x o cos x: perderías soluciones.

## Leer una onda
y = A · sen(Bx + C) + D. A, amplitud; {2π//B}, período; D, la línea media. Para la marea: A = 2,5, período 12,4, D = 4. Máximo 6,5; mínimo 1,5.

## Identidades
Para demostrar que tg x + {1//tg x} = {2//sen 2x}, trabajá **un solo lado**: pasá todo a seno y coseno, sumá, usá sen² + cos² = 1 y el ángulo doble. No pases términos de un miembro al otro: sería suponer lo que querés probar.

## La duración del día
Buscá la hora de salida y puesta del Sol en tu ciudad el 21 de cada mes. Calculá las horas de luz y graficalas. ¿Se parece a una onda? Hallá amplitud y línea media (¡12 horas!). Hacé lo mismo para Ushuaia y La Quiaca. ¿Qué cambia: el período, la amplitud, la línea media? Explicalo con la inclinación de la Tierra.
