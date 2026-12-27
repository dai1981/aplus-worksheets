## Conocer el cambio antes que la cantidad
A veces no sabes cuánto habrá, pero sí **cómo cambia**: “entre más bacterias, más nacen”. Una ecuación diferencial escribe esa regla. Su solución no es un número: es una **función** completa.

{dP/dt} = 0.3P. ¿Qué función tiene derivada proporcional a sí misma? La exponencial: P = P₀e^(0.3t). Compruébalo derivando: 0.3 · P₀e^(0.3t) = 0.3P.

## Traduce la frase
| Dice | Escribe |
| crece a ritmo constante | dP/dt = c |
| crece en proporción a lo que hay | dP/dt = kP |
| se desintegra en proporción a lo que queda | dN/dt = −kN |
| se enfría según la diferencia con el ambiente | dT/dt = −k(T − Tₐ) |
| crece, pero se frena al acercarse al tope M | dP/dt = kP(1 − P/M) |

## Con tope: curva en S
Nada crece para siempre. Con pocos conejos, 1 − {P/M} vale casi 1: exponencial. Cerca del tope, casi 0: se aplana. La rapidez máxima ocurre a la **mitad** de M: el punto de inflexión.

!fn 0 12 0 110 2 20 100/(1+19*exp(-0.8*x)) .I,3.68,50 | Crecimiento logístico: tope 100, máxima rapidez en 50

## Euler: caminar siguiendo flechas
La ecuación te da la pendiente en cada punto. Avanza un pasito recto, recalcula y avanza otra vez.

::: Tres pasos
? dy/dt = 0.5y, y(0) = 100, paso h = 1
y(1) ≈ 100 + 50 = 150.
y(2) ≈ 150 + 75 = 225.
y(3) ≈ 225 + 112.5.
= 337.5; el valor exacto es 100e^1.5 ≈ 448
:::

Se quedó corto porque usa la pendiente vieja mientras la curva se empina. Con pasos de 0.1 se obtiene cerca de 432. Muchas simulaciones del clima y videojuegos usan versiones mejoradas de esta idea.

## Depredador y presa
Conejos C y zorros Z:
- Los conejos se reproducen, y disminuyen con cada encuentro: C′ = aC − bCZ.
- Los zorros mueren sin comida, y aumentan con cada encuentro: Z′ = −cZ + dCZ.

El producto CZ representa **encuentros**. Resultado: ciclos. Muchos conejos → más zorros → menos conejos → menos zorros → más conejos. Los registros de liebres y linces en Canadá muestran un vaivén parecido.

## Epidemias
Modelo SIR: susceptibles, infectados, recuperados. S′ = −βSI; I′ = βSI − γI; R′ = γI. Si cada caso contagia en promedio a más de una persona, crece; a menos de una, se apaga. Vacunar reduce S; el cubrebocas y la ventilación, β. “Aplanar la curva”, frase que se escuchó mucho durante la pandemia de COVID-19, significa bajar β para que el pico de I no rebase a los hospitales.

## Caos: reglas simples, futuro incierto
En los años sesenta, Edward Lorenz simulaba el clima con ecuaciones sencillas. Repitió un cálculo escribiendo 0.506 en lugar de 0.506127 y el pronóstico terminó siendo completamente distinto. Las reglas eran exactas, sin azar; pero errores diminutos crecían. Por eso el tiempo se predice a días, no a meses.

Prueba con xₙ₊₁ = 4xₙ(1 − xₙ), empezando en 0.3 y en 0.3001. A los diez o quince pasos ya no se parecen.

## Decaimiento y fechas
N = N₀e^(−kt). De la vida media T: k = {ln 2//T}. Si T = 8 días, k ≈ 0.0866 por día. Las unidades de k son “por tiempo”.

## Un modelo siempre recorta
Pregunta: ¿qué supuestos hace?, ¿cuándo deja de valer?, ¿qué pasaría si un dato está mal medido? Un modelo útil no es el que tiene más letras, sino el que responde la pregunta y admite sus límites.

## Epidemia de papel
En un grupo de 30, cada quien tiene un número. Al inicio, una “infectada”. En cada ronda, cada infectada saca dos números al azar: quienes salgan se contagian si eran susceptibles; tras dos rondas, la infectada se recupera. Registren S, I y R por ronda y grafiquen. Repitan con un número en vez de dos. Luego simulen el SIR en una hoja de cálculo con Euler y ajusten β. ¿Qué parte del salón nunca se contagió en cada caso?
