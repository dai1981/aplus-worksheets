## Demostrar que son semejantes
En 4.º ya no basta con que «lo parezcan». Hay que dar un criterio.

| Criterio | Hace falta |
| AA | dos ángulos iguales |
| LAL | dos lados proporcionales y el ángulo entre ellos |
| LLL | tres lados proporcionales |

4, 6, 8 y 6, 9, 12: {6/4} = {9/6} = {12/8} = 1,5. Semejantes por LLL.

8 × 5 y 16 × 11: {16/8} = 2, pero {11/5} = 2,2. No lo son. Sumar 6 a cada lado, o «casi el doble», no vale.

## Un triángulo partido en tres
Traza la altura sobre la hipotenusa de un triángulo rectángulo. Aparecen dos triángulos pequeños, y los **tres** son semejantes: comparten ángulos.

!draw 340 190 ; - 40,150 300,150 K 3 ; - 40,150 134,22 K 3 ; - 134,22 300,150 K 3 ; ~ 134,22 134,150 R 3 ; t 146 100 "h" 17 R ; t 88 170 "m" 17 B ; t 215 170 "n" 17 G ; t 72 82 "b" 17 K ; t 232 78 "a" 17 K | m y n son las proyecciones de los catetos.

- **Teorema de la altura:** h² = m · n.
- **Teorema del cateto:** b² = c · m, a² = c · n, con c = m + n.

::: m = 4 cm y n = 9 cm
? Calcula la altura y los catetos.
h² = 4 · 9 = 36, h = 6
b² = 13 · 4 = 52, b ≈ 7,2
a² = 13 · 9 = 117, a ≈ 10,8
Compruebo Pitágoras: 52 + 117 = 169 = 13²
= 6; 7,2 y 10,8 cm
:::

¡Suma los dos teoremas del cateto y tienes a² + b² = c(m + n) = c²! Una demostración de Pitágoras en una línea.

## Áreas y volúmenes: la raíz correcta
Dos botes semejantes contienen 250 mL y 2 L. Razón de volúmenes: 8. Razón de **longitudes**: ³√8 = 2. Razón de etiquetas (área): 4.

| Me dan | Para obtener k |
| longitudes | nada |
| áreas | raíz cuadrada |
| volúmenes | raíz cúbica |

## Un tronco de cono
Un vaso tiene radios 4 y 3 cm y 9 cm de alto. ¿Volumen? Prolóngalo hasta la punta. Por semejanza, si la punta que falta mide x: {x/3} = {(x + 9)//4} → x = 27. Cono grande: π · 16 · 36 : 3 = 192π. Pequeño: π · 9 · 27 : 3 = 81π. Diferencia: 111π ≈ **349 cm³**.

## ¿Puede existir King Kong?
Un gorila de 1,8 m pesa 180 kg. Uno diez veces más alto pesaría 180 · 1000 = 180 toneladas. Pero la sección de sus huesos solo sería 100 veces mayor: cada centímetro cuadrado soportaría **diez veces** más. Se romperían. Por eso los elefantes tienen las patas tan gruesas en proporción, y los insectos, tan finas.

## La cámara oscura
Haz un agujero con un alfiler en una caja y pon papel vegetal en el lado contrario. Verás el mundo **del revés**. Los triángulos semejantes a los dos lados del agujero dan: tamaño de la imagen entre tamaño del objeto = fondo de la caja entre distancia. Úsalo para calcular la altura de un árbol y compara con otro método.
