## El Rosario–Buenos Aires de las 7
Un tren sale de Rosario a 60 km/h. Media hora después sale otro de Buenos Aires, a 300 km, hacia el primero, a 80 km/h. ¿Dónde se cruzan? Es el problema más famoso y más temido. Tiene tres pasos y siempre los mismos: **origen, sentido, ecuación**.

## Encuentro, paso por paso
::: Los dos trenes
? Origen en Rosario, positivo hacia Buenos Aires, t en horas desde la salida del primero.
Primero: x₁ = 60 · t.
Segundo: x₂ = 300 − 80 · (t − 0,5). Lleva menos porque viene hacia el origen.
Se igualan x₁ y x₂. Al sacar el paréntesis, x₂ queda 340 − 80 · t.
Juntando las t: 140 veces t da 340, entonces t ≈ 2,43 h.
= Se cruzan a los 146 km de Rosario, unas 2 h 26 min después de la primera salida.
:::

El error clásico: poner los dos con t, como si hubieran salido a la vez, u olvidar el signo menos.

## Las tres ecuaciones del MRUA y cuándo usar cada una
| Ecuación | No aparece | Elegila si |
| v = v₀ + a · t | Δx | no te dan ni piden distancia |
| Δx = v₀ · t + ½ · a · t² | v | no te dan ni piden velocidad final |
| v² = v₀² + 2 · a · Δx | t | no te dan ni piden tiempo |

Hacé la lista: qué tengo, qué busco, qué **no** me interesa. La ecuación se elige sola.

::: ¿Alcanza la pista de Ushuaia?
? Un avión necesita 70 m/s para despegar y acelera a 2,5 m/s². ¿Cuánta pista usa?
No dan ni piden tiempo: tercera ecuación.
70² = 0 + 2 · 2,5 · Δx.
4900 = 5 · Δx.
= 980 m. La pista tiene más de 2700, con margen para frenar si algo falla.
:::

## Gráficos que hablan entre sí
La **pendiente** de x–t es la velocidad. La **pendiente** de v–t es la aceleración. El **área** de v–t es el desplazamiento.

!trend 0 5 20 0_s:0 4_s:16 8_s:16 12_s:16 16_s:0 | Velocidad (m/s) de un colectivo entre dos paradas.

Áreas: triángulo ½ · 4 · 16 = 32, rectángulo 8 · 16 = 128, triángulo 32. Total: 192 m.
Aceleración al arrancar: 16 : 4 = 4 m/s². Al frenar: −4 m/s².

## Tiro vertical
Sube frenando y baja acelerando, siempre con a = −g. Tres datos gratis:

- arriba, v = 0 **pero a no**;
- tarda lo mismo en subir que en bajar a la misma altura;
- vuelve con la misma rapidez con la que salió.

::: Tiro al aro
? Una pelota sale hacia arriba a 12 m/s. Con g = 10, ¿qué altura alcanza y cuánto está en el aire?
0 = 144 − 20 · h, entonces h = 7,2 m.
Sube en 12 : 10 = 1,2 s.
= 7,2 m y 2,4 s.
:::

## Circular uniforme
La rapidez no cambia; la **dirección**, sí. Entonces hay aceleración, hacia el centro.

- Período T: segundos por vuelta. Frecuencia f = 1 : T.
- v = 2 · π · r : T.
- a = v² : r.

Una calesita de 3 m de radio que da una vuelta cada 12 s: v = 2 · π · 3 : 12 ≈ 1,57 m/s; a ≈ 0,82 m/s². En el borde vas más rápido que cerca del centro, aunque los dos tarden lo mismo.

En la ruta: a la misma curva, el doble de velocidad exige **cuatro** veces más agarre.

## Autochequeo de unidades
Si mezclás km/h con segundos, el resultado no significa nada. Pasá **todo** a m y s antes de empezar.

¿Resultado razonable? Una persona corriendo a 40 m/s o un auto que frena en 2 m te avisan que algo salió mal.

## Preguntas conceptuales
¿Puede un cuerpo tener velocidad hacia el este y aceleración hacia el oeste? Sí: está frenando.
¿Velocidad media es el promedio de las velocidades? No. Ida a 60 y vuelta a 30 por el mismo camino da 40, no 45. Probalo con 60 km.

## Laboratorio con un plano inclinado
Una canaleta, una bolita y marcas cada 20 cm. Filmá en cámara lenta. Graficá x contra t (curva) y x contra **t²** (recta). La pendiente de la recta es la mitad de la aceleración. Es lo mismo que hizo Galileo, que medía el tiempo con un balde que goteaba.
