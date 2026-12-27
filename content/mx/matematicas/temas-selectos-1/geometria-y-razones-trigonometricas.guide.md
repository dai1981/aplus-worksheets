## Medir lo que no puedes tocar
El campanario de tu pueblo no te deja llegar a su base: hay una reja. Con un transportador, un popote, un hilo y una tuerca puedes conocer su altura sin cruzarla.

Te paras en A y ves la punta a 35°. Avanzas 20 m hacia la torre, a B: ahora, 50°.

!draw 320 170 ; - 20,140 300,140 K 2 ; - 260,140 260,30 G 4 ; - 50,140 260,30 O 2 ; - 150,140 260,30 B 2 ; t 92 134 "35°" 12 K ; t 184 134 "50°" 12 K ; t 100 160 "20 m" 13 K ; t 205 160 "x" 13 K ; t 278 88 "h" 15 G ; t 45 160 "A" 13 K ; t 150 160 "B" 13 K | Dos miradas y una distancia bastan

h = x · tan 50° = (x + 20) · tan 35°. Con tan 50° ≈ 1.192 y tan 35° ≈ 0.700: 1.192x = 0.7x + 14 → x ≈ 28.5 y h ≈ **33.9 m**. Suma la altura de tus ojos.

Pitágoras no servía: no conocías **dos lados** de ningún triángulo. La trigonometría conecta lados con ángulos.

## Por qué funcionan las razones
Todos los triángulos rectángulos con un ángulo de 35° son semejantes, desde el de tu cuaderno hasta el de la torre. En todos, opuesto ÷ adyacente da lo mismo: 0.700. Una tabla de tangentes es una lista de semejanzas ya medidas.

## Tres ángulos sin calculadora
Parte un triángulo equilátero de lado 2: catetos 1 y √3, hipotenusa 2.

| | 30° | 45° | 60° |
| sen | {1/2} | {√2//2} | {√3//2} |
| cos | {√3//2} | {√2//2} | {1/2} |
| tan | {1//√3} | 1 | √3 |

El seno de un ángulo es el coseno de su **complemento**: el opuesto de uno es el adyacente del otro.

::: ¿Cumple la norma?
? Una rampa sube 45 cm en 6 m horizontales. Supón que la norma pide no más de 6 %.
Pendiente: 0.45 ÷ 6 = 0.075.
Ángulo: tan⁻¹(0.075) ≈ 4.3°.
= 7.5 %: no cumple; necesitaría 7.5 m de largo
:::

## ¿El marco es semejante al cuadro?
Una huerta rectangular de 20 × 10 m con un pasillo de 2 m alrededor: por fuera, 24 × 14. {24/20} = 1.2, {14/10} = 1.4. **No** son semejantes. Pero en una huerta triangular con pasillo de ancho parejo, los lados exteriores son paralelos a los interiores y **sí** lo son. En triángulos bastan los ángulos; en rectángulos, no.

## Congruencia que da resultados
En un triángulo isósceles, la altura parte la base a la mitad: forma dos triángulos congruentes. Ese detalle abre la puerta para usar razones en triángulos que no tenían ángulo recto.

## Dónde se cae la gente
- Medir el ángulo desde la vertical y usarlo como si fuera desde el suelo.
- Poner sen cuando sobra la hipotenusa y se conocen los catetos: es tan.
- tan⁻¹ no es 1 ÷ tan: es “¿qué ángulo tiene esta tangente?”.
- Redondear tan 35° a 0.7 está bien; a 1, no.

## Salir a medir
Construyan un clinómetro. Elijan una torre, árbol o edificio cuya base **no** puedan tocar. Tomen tres parejas de medidas con distintas distancias y calculen tres alturas. Promedien y den el rango. ¿Qué error causa equivocarse 1° cuando el ángulo es de 20° y cuando es de 80°? Averígüenlo con la calculadora y recomienden dónde conviene pararse.
