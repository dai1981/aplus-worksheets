## Soltar o lanzar desde la Quebrada
En Acapulco, los clavadistas saltan desde unos 35 metros. Deben calcular cuándo llega la ola: si saltan tarde, hay poca agua. Entre el salto y el agua pasan casi tres segundos. La cinemática permite saberlo antes de saltar.

## Elegir la ecuación
Haz una lista de lo que sabes y lo que buscas.

| Si no aparece… | Usa |
| la posición | v = v₀ + a t |
| la velocidad final | x = v₀ t + ½ a t² |
| el tiempo | v² = v₀² + 2 a x |

::: El clavadista
? Cae desde 35 m, partiendo del reposo. ¿Cuánto tarda y a qué velocidad entra? Usa g = 9.8 m/s².
35 = ½ × 9.8 × t².
t² = 35 ÷ 4.9 ≈ 7.14.
t ≈ 2.67 s.
v = 9.8 × 2.67 ≈ 26.2 m/s.
= Unos 2.7 s y 26 m/s, cerca de 94 km/h.
:::

## Caída libre, segundo a segundo
!graph 10 50 1_s:5 2_s:20 3_s:45 | Metros recorridos desde que se suelta, redondeando g a 10 m/s².

No cae lo mismo cada segundo: 5, luego 15, luego 25. Galileo lo descubrió con bolas en rampas, porque no tenía relojes para medir una caída.

## Dos gráficas para el mismo viaje
!fn 0 8 0 20 1 5 4*x@0:3 12@3:6 12-6*(x-6)@6:8 | Velocidad en m/s y tiempo en s.

- La **pendiente** es la aceleración: 4 m/s² al principio, 0 en medio, −6 m/s² al final.
- El **área** bajo la línea es la distancia.

::: Leer el área
? ¿Qué distancia recorre en los 8 segundos?
Primer triángulo: 3 × 12 ÷ 2 = 18.
Rectángulo: 3 × 12 = 36.
Último triángulo: 2 × 12 ÷ 2 = 12.
18 + 36 + 12 = 66.
= 66 m.
:::

## Hacia arriba y de regreso
Lanzas una pelota a 14.7 m/s. Pierde 9.8 m/s cada segundo: en 1.5 s llega arriba y ahí su velocidad es **cero**. Pero su aceleración sigue siendo 9.8 m/s² hacia abajo; si no, se quedaría flotando. Tarda lo mismo en bajar.

## Dar vueltas
En el movimiento circular uniforme la rapidez no cambia, la dirección sí. Por eso hay aceleración, dirigida al centro.

::: La rueda de la fortuna
? Una rueda de 10 m de radio da una vuelta en 40 s. ¿Qué rapidez llevan las canastillas?
Vuelta: 2 × 3.14 × 10 = 62.8 m.
62.8 ÷ 40 = 1.57.
= Unos 1.6 m/s.
:::

## Fallas frecuentes
- Mezclar km/h con segundos. Convierte primero.
- Olvidar que ½ a t² lleva el tiempo **al cuadrado**.
- Escribir g positiva y también v₀ hacia arriba positiva. Elige un sentido y respétalo.

## Laboratorio con goteo
Fijen un gotero que suelte gotas a ritmo constante en un carrito. Háganlo bajar por una rampa sobre papel. Midan las separaciones entre gotas. Si crecen siempre en la misma cantidad, la aceleración es constante. ¿Lo es? Calculen cuánto aumenta cada espacio y relaciónenlo con la inclinación.
