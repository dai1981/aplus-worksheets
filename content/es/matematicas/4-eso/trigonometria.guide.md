## Una razón que solo depende del ángulo
Dibuja tres triángulos rectángulos con un ángulo de 35°, uno pequeño, otro mediano y otro enorme. Divide el cateto opuesto entre la hipotenusa. Siempre sale 0,57. Son **semejantes**: por eso el seno existe.

Antes de escribir nada, rotula el triángulo *desde el ángulo que usas*: opuesto, contiguo, hipotenusa. Si cambias de ángulo, opuesto y contiguo se intercambian.

| Tengo y busco | Uso |
| opuesto e hipotenusa | seno |
| contiguo e hipotenusa | coseno |
| opuesto y contiguo | tangente |

## Los valores que se deducen
No los memorices: dibújalos.

- *Medio cuadrado* de lado 1: diagonal √2. sen 45° = {1//√2} = {√2//2}.
- *Medio triángulo equilátero* de lado 2: catetos 1 y √3. sen 30° = {1/2}, sen 60° = {√3//2}.

Una regla de mano: los senos de 0°, 30°, 45°, 60° y 90° son {√0//2}, {√1//2}, {√2//2}, {√3//2} y {√4//2}.

## Dos relaciones, muchos datos
::: sen α = {5/13}, α agudo
? Halla el coseno y la tangente.
cos² α = 1 − {25/169} = {144/169}
cos α = {12/13}
tg α = {5/13} : {12/13} = {5/12}
= {12/13} y {5/12}
:::

En otro cuadrante, la raíz puede ser **negativa**. Decide el signo con el dibujo.

## La circunferencia de radio 1
!draw 340 220 ; - 60,110 280,110 K 2 ; - 170,10 170,210 K 2 ; c #999 3 "M250 110A80 80 0 0 0 90 110A80 80 0 0 0 250 110" ; - 170,110 119,48 B 4 ; ~ 119,48 119,110 R 3 ; - 170,110 119,110 G 4 ; o 119 48 5 B ; t 100 82 "sen" 14 R ; t 145 127 "cos" 14 G ; t 196 96 "130°" 14 K ; t 265 28 "I" 15 K ; t 72 28 "II" 15 K ; t 72 200 "III" 15 K ; t 265 200 "IV" 15 K | En el segundo cuadrante, seno positivo y coseno negativo.

El punto de la circunferencia es (cos α, sen α). Así tienen sentido ángulos de 200° o −30°, donde ya no hay triángulo.

sen 130° = sen 50°; cos 130° = −cos 50°.

## Radianes
Un radián es el ángulo cuyo arco mide lo mismo que el radio, unos 57,3°. Media vuelta son π radianes. 60° = {π//3}; {5π//6} = 150°.

Y mira la **calculadora**: DEG para grados, RAD para radianes. sen 30 en modo RAD da −0,988. Ese es el fallo que más puntos cuesta.

## Doble observación
Desde un punto veo una torre con 30°. Avanzo 40 m y la veo con 60°. Sea x lo que me falta: h = x · √3 y h = (x + 40) : √3. Igualo: 3x = x + 40 → x = 20, h = **34,6 m**. No he necesitado llegar al pie.

## Un teodolito de clase
Pega una pajita a un transportador y cuelga un hilo con una tuerca. Mira por la pajita el punto más alto de tu instituto y lee el ángulo. Mide la distancia y añade la altura de tus ojos. Repite desde otras dos distancias. ¿Cuánto cambia el resultado si te equivocas en 2°? ¿Desde qué distancia conviene medir?

(La trigonometría se trabaja sobre todo en Matemáticas B.)
