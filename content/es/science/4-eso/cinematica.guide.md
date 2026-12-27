## La multa que calcula el promedio
En un radar **de tramo** hay dos cámaras. La primera apunta tu hora; la segunda, a 6 km, también. Si tardas 2 min 24 s (0,04 h), tu media fue 6 : 0,04 = 150 km/h. Frenar justo delante de la cámara no sirve: la media lo sabe todo.

## Antes de escribir una fórmula
1. Dibuja un eje, marca el **origen** y el **sentido positivo**.
2. Pasa todo a metros y segundos.
3. Haz la lista: x₀, x, v₀, v, a, t.
4. Pregúntate qué dato **falta** y elige la ecuación que no lo tiene.

| Si no conoces ni pides... | Usa |
| la posición | v = v₀ + a·t |
| la velocidad final | x = x₀ + v₀·t + ½·a·t² |
| el tiempo | v² = v₀² + 2·a·Δx |

Los signos no se adornan al final: salen del eje que has dibujado.

::: ¿Se para a tiempo?
? Un coche va a 90 km/h y ve un ciervo a 80 m. Tarda 1 s en reaccionar y frena a −6 m/s². ¿Lo atropella?
90 : 3,6 = 25 m/s
Reacción: 25 · 1 = 25 m
Frenado: 0 = 25² − 2 · 6 · d, así que d = 625 : 12 ≈ 52,1 m
Total: 25 + 52,1 = 77,1 m
= Se para a menos de 3 m. A 100 km/h no se habría parado.
:::

## Tres gráficas, el mismo viaje
| Gráfica | Pendiente | Área |
| x–t | velocidad | – |
| v–t | aceleración | desplazamiento |
| a–t | – | cambio de velocidad |

!fn 0 10 0 14 2 2 3*x@0:4 12+0*x@4:8 12-6*(x-8)@8:10 | v (m/s) frente a t (s) entre dos semáforos.

El área: 4 · 12 : 2 = 24; 4 · 12 = 48; 2 · 12 : 2 = 12. Total, 84 m. Sin una sola fórmula de MRUA.

## Dos móviles
Escribe **una ecuación de posición para cada uno, con el mismo origen y el mismo reloj**, e iguala. Si uno sale más tarde, su tiempo es (t − 3), no t.

::: Encuentro
? Valencia y Castellón distan 70 km. Un coche sale de cada ciudad, uno hacia el otro, a 80 y 60 km/h. ¿Cuándo se cruzan?
x₁ = 80t
x₂ = 70 − 60t
Se igualan las dos: el coche de la izquierda y el de la derecha suman 140 km cada hora.
70 : 140 = 0,5 h
= A la media hora, a 40 km de la primera ciudad.
:::

## Caída y lanzamiento
Con el eje hacia arriba, a = −9,8 m/s² **siempre**: al subir, al bajar y también en el punto más alto. Allí la velocidad es cero, pero la aceleración no. Si lo fuera, la pelota se quedaría colgada.

Lanzas a 14,7 m/s: sube durante 14,7 : 9,8 = 1,5 s; altura, 14,7 · 1,5 − 4,9 · 1,5² ≈ 11 m; vuelve a tu mano a los 3 s, con la misma rapidez.

## En círculo
Una noria da una vuelta cada 40 s con radio 20 m.
- Periodo T = 40 s; frecuencia f = 1 : 40 = 0,025 Hz.
- Velocidad angular ω = 2π : T ≈ 0,157 rad/s.
- Velocidad lineal v = ω · R ≈ 3,1 m/s.
- Aceleración centrípeta a = v² : R ≈ 0,49 m/s², hacia el **centro**.

Todas las cabinas tienen la misma ω; una situada a mitad de radio tendría la mitad de v.

## Tres tropiezos
- «Aceleración negativa es frenar». Solo si la velocidad es positiva. Un objeto que cae tiene ambas negativas y va cada vez más deprisa.
- Olvidar el cuadrado o el ½ en ½·a·t².
- Usar v = x : t cuando **hay aceleración**.

## Vídeo a cámara lenta
Graba a 120 fotogramas por segundo una pelota que cae junto a una pared con marcas cada 10 cm. Anota la posición cada 12 fotogramas (0,1 s). Representa x frente a **t²**: si sale una recta, la aceleración es constante, y su pendiente vale g : 2. ¿Cuánto te da?
