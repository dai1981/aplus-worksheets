## Un número que resume “hacia dónde va”
Sabes que la presa tiene 60 % de agua. ¿Buenas o malas noticias? Depende: ¿viene subiendo o bajando, y qué tan rápido? El valor es f(a). La **derivada** f′(a) es la tendencia en ese instante. Muchas decisiones dependen más de la segunda.

## Desde la definición
f′(a) = lím h→0 {f(a + h) − f(a)//h}. Probemos con f(x) = x³:

(a + h)³ = a³ + 3a²h + 3ah² + h³. Resta a³, divide entre h: 3a² + 3ah + h². Cuando h → 0: **3a²**.

| f | f′ | Patrón |
| x | 1 | |
| x² | 2x | el exponente baja |
| x³ | 3x² | y se le resta 1 |
| x⁴ | 4x³ | n·xⁿ⁻¹ |

¿Por qué siempre? En (a + h)ⁿ el término con una sola h aparece n veces: n·aⁿ⁻¹h. Todos los demás llevan h² o más y se desvanecen.

## Derivar es también geometría
Un cuadrado de lado x. Si el lado crece un poquito h, se agregan **dos** tiras de x por h y una esquina diminuta h². El área crece 2x por cada unidad de lado.

!draw 260 170 ; r 30 40 110 110 G ; r 140 40 18 110 O ; r 30 22 110 18 O ; r 140 22 18 18 Y ; t 85 100 "x²" 20 W ; t 200 100 "x × h" 14 K ; t 85 14 "x × h" 14 K | Dos tiras: por eso la derivada de x² es 2x

## La derivada es otra función
f(x) = x² − 4x. f′(x) = 2x − 4.

| x | 0 | 1 | 2 | 3 | 4 |
| f(x) | 0 | −3 | −4 | −3 | 0 |
| f′(x) | −4 | −2 | 0 | 2 | 4 |

Donde f baja, f′ es negativa; en el fondo, 0; al subir, positiva. No confundas **altura** con **inclinación**: en x = 0 la función vale 0 y baja con fuerza.

::: Lectura completa
? P(t) = 200 + 30t − t² es la gente en una plaza, t horas. Interpreta P(5) y P′(5).
P(5) = 200 + 150 − 25 = 325.
P′(t) = 30 − 2t → P′(5) = 20.
= Hay 325 personas y en ese momento aumentan a razón de 20 por hora
:::

Las unidades de f′ son las de f **entre** las de x.

## Dónde no hay derivada
- En esquinas: |x| en 0. Por la izquierda −1, por la derecha 1.
- En saltos y huecos: si no es continua, no es derivable.
- Con tangente vertical: la raíz cúbica en 0.

Derivable implica continua; al revés, no.

## Cuatro formas de escribir lo mismo
f′(x), y′, {dy/dx}, y un puntito encima en física. {dy/dx} recuerda de dónde viene: un cociente de cambios pequeñitos.

## Errores que se repiten
- (5)′ = 5. No: 0. Lo constante no cambia.
- (3x²)′ = 3 + 2x. No: 6x.
- Sustituir primero: f(2) es un número y su derivada, 0. Primero deriva, luego evalúa.

## Dibujar f′ sin fórmula
En papel milimétrico tracen una curva con subidas y bajadas. En diez puntos coloquen una regla como tangente, midan la pendiente y grafiquen esos valores debajo, alineados. ¿Dónde cruza cero? Después usen un lector de movimiento o una tabla de posición de un compañero que camina frente a una cinta, y obtengan su gráfica de velocidad del mismo modo. Cuenten la historia que narra cada una.
