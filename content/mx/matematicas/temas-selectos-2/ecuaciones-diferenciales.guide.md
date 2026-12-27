## Preguntarle al modelo sin resolverlo
{dP/dt} = 0.2P(1 − {P/800}). ¿Crecerá una población de 300? Sustituye: 0.2 × 300 × 0.625 = 37.5, positivo: sí. ¿Y una de 1 000? 0.2 × 1 000 × (−0.25) = −50: disminuye. ¿Y 800? Cero: **equilibrio**. Sin una sola integral ya conoces el futuro.

!draw 320 90 ; - 20,45 300,45 K 2 ; o 40 45 7 W ; o 200 45 7 G ; > 60,30 110,30 G "" ; > 130,30 180,30 G "" ; > 285,30 220,30 O "" ; t 40 75 "0" 14 K ; t 200 75 "800" 14 K ; t 285 75 "1 000" 14 K | Las flechas muestran hacia dónde va P

Un equilibrio que atrae es **estable** (800); el que repele, inestable (0: basta una pareja para que empiece a crecer).

## Campo de direcciones
En cada punto (t, y) dibuja una rayita con la pendiente que dicta la ecuación. Para y′ = −0.5y: en y = 4, pendiente −2; en y = 2, −1; en y = 0, horizontal. Suelta una hoja en esa corriente: su recorrido es la solución. Cada punto de partida da una curva distinta.

## Liebres y linces, con signos
x presas, y depredadores:
- {dx/dt} = αx − βxy
- {dy/dt} = δxy − γy

| Término | Significa |
| αx | las presas se reproducen |
| −βxy | encuentros que terminan mal para la presa |
| δxy | comida que se vuelve crías de depredador |
| −γy | depredadores que mueren sin alimento |

Equilibrio: x = {γ//δ}, y = {α//β}. Fuera de él, giran en ciclos. Cambia los dos signos de las interacciones a **positivo** y tendrás cooperación, como abeja y flor; a **negativo**, competencia por el mismo recurso.

::: Paso de Euler
? α = 0.5, β = 0.02, γ = 0.4, δ = 0.01; x = 60, y = 20
dx/dt = 30 − 24 = +6.
dy/dt = 12 − 8 = +4.
= En una unidad de tiempo: unas 66 presas y 24 depredadores
:::

Las dos suben; pronto habrá tantos depredadores que las presas empezarán a bajar.

## Epidemia: ¿cuándo baja?
I′ = I(βS − γ). El paréntesis decide: si S > {γ//β}, crecen los casos; si S baja de ese umbral, disminuyen, aunque **queden personas susceptibles**. Es la base de la inmunidad colectiva. Vacunar baja S sin pasar por la enfermedad.

## Tres cuerpos
Dos astros que se atraen: Newton da una solución exacta, cónicas. Agrega un tercero y no existe una fórmula general útil. Poincaré, a fines del siglo XIX, encontró ahí un comportamiento enredadísimo: una puerta de entrada al caos. Las sondas espaciales viajan gracias a cálculos **numéricos**, paso a paso.

## Sincronía
Un público que aplaude al azar termina palmeando al mismo ritmo; las luciérnagas de los bosques de Tlaxcala destellan casi al unísono. El modelo de Kuramoto lo describe: cada oscilador se acelera o se frena un poco según lo que hacen los demás. Si la conexión supera un umbral, aparece el orden.

## Comprobar una solución
¿P = 800 ÷ (1 + 3e^(−0.2t)) empieza en 200? Con t = 0: 800 ÷ 4 = 200. ¿Tiende a 800? La exponencial se apaga: sí. Dos pruebas rápidas antes de derivar.

## Unidades
En dP/dt = kP, k se mide en “por año” o “por día”. Si mezclas k por año con pasos en días, tu epidemia será 365 veces más veloz.

## Bosque en la hoja de cálculo
Programen el modelo de Lotka-Volterra con Euler (h = 0.1) y los parámetros de arriba. Grafiquen x e y contra t, y también **y contra x**. ¿Qué figura sale? Prueben h = 1: ¿la espiral es real o un error del método? Luego agreguen cacería de depredadores (un término −0.1y) y expliquen el efecto, quizá inesperado, sobre las presas. Discutan qué ignora el modelo respecto de un ecosistema mexicano real.
