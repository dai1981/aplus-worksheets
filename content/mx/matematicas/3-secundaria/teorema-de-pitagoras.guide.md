## La escalera y el muro
Una escalera de 5 m se apoya con la base a 3 m de la pared. ¿A qué altura llega? No es 5 − 3. Los que se restan son los **cuadrados**: 25 − 9 = 16; llega a 4 m.

!pyth 3 4 | Los cuadrados de los catetos, 9 y 16, llenan el de la hipotenusa, 25

## Una demostración con cuatro triángulos
Pon cuatro copias del triángulo dentro de un cuadrado de lado a + b. Acomodo 1: en las esquinas; queda un cuadrado inclinado de área c². Acomodo 2: en dos rectángulos; quedan dos cuadrados, a² y b². El marco es igual y los triángulos también: lo que sobra **tiene** que ser igual.

!draw 340 150 ; r 15 15 120 120 Y ; p G 15,15 65,15 15,85 ; p G 65,15 135,15 135,65 ; p G 135,65 135,135 85,135 ; p G 85,135 15,135 15,85 ; t 75 80 "c²" 18 K ; r 195 15 120 120 Y ; p G 195,15 265,15 195,65 ; p G 265,15 265,65 195,65 ; p G 265,65 315,65 265,135 ; p G 315,65 315,135 265,135 ; t 230 105 "a²" 17 K ; t 290 45 "b²" 16 K | Mismo marco, mismos cuatro triángulos

## Primero encuentra el ángulo recto
La hipotenusa es la que está **enfrente**, esté como esté girado el dibujo. Si buscas la hipotenusa, suma; si buscas un cateto, resta. Comprobación rápida: la hipotenusa debe ser la mayor, pero menor que los catetos juntos.

::: Diagonal de una pantalla
? Mide 111 cm de ancho y 62 de alto. ¿Diagonal?
12 321 + 3 844 = 16 165.
√16 165 ≈ 127.1 cm.
= Unas 50 pulgadas (127.1 ÷ 2.54)
:::

## Tercias que conviene reconocer
3-4-5, 5-12-13, 8-15-17 y sus múltiplos: 6-8-10, 9-12-15. Si ves 15 y 20, la hipotenusa es 25 sin calcular.

## Los albañiles y el recíproco
Para trazar una esquina a escuadra: 3 m en un hilo, 4 en el otro; si la diagonal mide 5, el ángulo es recto. Usa el teorema **al revés**. Si la diagonal da más de 5, el ángulo está abierto (obtuso); si da menos, cerrado (agudo).

## Distancia entre dos puntos
De (1, 2) a (7, 10): avanza 6 y sube 8. Distancia 10. Es Pitágoras con cuadrícula: √((x₂ − x₁)² + (y₂ − y₁)²).

## Tres dimensiones
¿Cabe un palo de 1.3 m en una caja de 1.2 × 0.4 × 0.3? Diagonal del piso: √(1.44 + 0.16) = √1.6. Con la altura: √(1.6 + 0.09) = √1.69 = 1.3. ¡Justo!

## Otras figuras sobre los lados
Con semicírculos en vez de cuadrados, las áreas también cumplen: los de los catetos suman el de la hipotenusa. Sirve cualquier figura, mientras las tres sean semejantes.

## Errores
- √(a² + b²) no es a + b.
- Aplicarlo en triángulos sin ángulo recto.
- Olvidar la raíz: “mide 100” en lugar de 10.

## Ruta de emergencia
En el plano de su escuela, a escala, marquen tres salones y el punto de reunión. Calculen la distancia recta con Pitágoras y midan la distancia caminando por pasillos. ¿Cuántos metros cuesta cada rodeo? ¿Y segundos, si caminan 1.4 m por segundo? Verifiquen una de las rectas con cinta en el patio. Propongan, con números, el mejor lugar para una segunda salida.
