## La Cuesta del Obispo con un camión cargado
Bajando de 3400 metros hacia Chicoana, un camión de 30 toneladas no usa solo los frenos: va en segunda, con freno motor. ¿Por qué no alcanza con pisar el pedal? Porque en cada segundo la pendiente le agrega impulso y los frenos se recalientan. Esto se ve con un diagrama y dos ecuaciones.

## Plano inclinado con roce
Ejes: x a lo largo de la rampa, y perpendicular.

!draw 320 180 ; p Y 20,160 300,160 300,40 ; p O 146,78 176,65 190,97 160,110 ; > 168,88 168,166 R "" ; > 168,88 140,24 G "" ; > 168,88 224,64 K "" ; > 168,88 112,112 B "" ; t 184 160 "P" 14 K ; t 128 28 "N" 14 K ; t 236 58 "Fr" 14 K ; t 78 108 "P · sen α" 13 K ; t 58 154 "α" 14 K | El bloque baja: el roce apunta cuesta arriba.

- Eje y: N = m · g · cos α.
- Eje x: m · g · sen α − μ · N = m · a.
- Entonces **a = g · (sen α − μ · cos α)**.

La masa se canceló: cargado o vacío, la aceleración es la misma. Lo que cambia es la **energía** que los frenos tienen que disipar.

::: ¿Se queda o se va?
? ¿Desde qué ángulo empieza a resbalar un cajón con μ estático = 0,58?
Justo antes: sen α = μ · cos α, o sea tg α = μ.
= α = 30°. Medir ese ángulo es la forma más simple de medir μ.
:::

## Cuerpos vinculados
Dos masas unidas por una soga ideal tienen **la misma |a|**. Truco: primero el sistema entero (la tensión se cancela), después un cuerpo solo para hallar T.

::: Máquina de Atwood
? Masas de 3 y 5 kg colgadas de una polea ideal. g = 10.
Sistema: (5 − 3) · 10 = 8 · a, a = 2,5 m/s².
Cuerpo de 3 kg: T − 30 = 3 · 2,5.
= T = 37,5 N. Está **entre** los dos pesos (30 y 50). Si no, revisá.
:::

## Curvas: la fuerza centrípeta no es una fuerza nueva
Es el **nombre** de la resultante hacia el centro. En una curva plana la pone el rozamiento: μ · m · g = m · v² : r, y v máx = √(μ · g · r).

Curva de 80 m de radio: seco (μ = 0,8), 25 m/s (90 km/h); mojado (0,4), 17,7 m/s (64 km/h); hielo (0,1), 8,9 m/s (32 km/h).

!graph 10 90 seco:90 mojado:64 hielo:32 | Velocidad máxima en km/h en la misma curva.

En una pileta de lavarropas centrifugando, la ropa sigue recta y el tambor la empuja hacia adentro. El agua, por los agujeros, se va por la **tangente**.

## Cantidad de movimiento
p = m · v. **Impulso**: F · Δt = Δp.

Un airbag no reduce Δp; alarga Δt de 0,01 a 0,1 s: diez veces menos fuerza.

En un sistema aislado, p total se conserva **siempre**, haya o no choque elástico.

| Choque | Se conserva p | Se conserva Ec |
| elástico | sí | sí |
| inelástico | sí | no |
| plástico (quedan pegados) | sí | no, pérdida máxima |

::: Vagones en el puerto de Rosario
? Un vagón de 40 t a 3 m/s engancha a otro de 20 t quieto. ¿Velocidad final y energía perdida?
40 · 3 = 60 · v, v = 2 m/s.
Antes: ½ · 40000 · 9 = 180 kJ. Después: ½ · 60000 · 4 = 120 kJ.
= 2 m/s y 60 kJ, un tercio, en ruido, calor y deformación.
:::

## Un sistema elegido con cuidado
La Tierra y una pelota que cae forman un sistema donde p se conserva: la Tierra «sube» hacia la pelota, a una velocidad ridícula. Si tomás la pelota sola, no se conserva, porque hay una fuerza externa. **El sistema lo elegís vos.**

## Detectores de error
- ¿Dibujaste «fuerza del movimiento»? No existe.
- ¿N = m · g en una rampa? Falta el coseno.
- ¿Momento sin signo? Dos patinadores que se separan: uno es negativo.

## Coeficiente de tu zapatilla
Una tabla, un transportador y tres zapatillas. Levantá la tabla hasta que resbalen; μ = tg α. Repetí con la suela mojada. ¿Depende de la masa? Meté un libro adentro y comprobá.
