## ¿Cuánta agua salió?
Una canilla se abre de a poco: su caudal es 2t litros por minuto. ¿Cuánta agua sale en 6 minutos? No es caudal por tiempo, porque el caudal cambia. Si partís el tiempo en trocitos y sumás, te acercás. El área bajo la recta es un triángulo: 6 · 12 : 2 = **36 L**.

Integrar es sumar infinitas contribuciones diminutas. La S estirada, ∫, es de *suma*.

## Barrow
Derivada y área resultan ser operaciones inversas, algo nada evidente. ∫ de a a b de f = F(b) − F(a).

::: ∫ de 1 a 3 de (x² + 2) dx
? F(x) = {x³//3} + 2x
F(3) = 9 + 6 = 15
F(1) = {1/3} + 2 = {7/3}
= {38/3} ≈ 12,67
:::

Escribí F(a) **entre paréntesis** antes de restar. Una C no hace falta: se cancelaría.

## Integral no es siempre área
∫ de 0 a 2π de sen x = 0. ¿Área cero? No: la parte de arriba y la de abajo se compensan. El área es 2 + 2 = 4. Para áreas, buscá los ceros, separá y sumá valores absolutos. <!--wrong-->

| Situación | Conviene |
| desplazamiento | integral con signo |
| distancia recorrida | valor absoluto |
| superficie de pintura | valor absoluto |

## Entre dos curvas
!fn -1 3 -1 5 1 1 x^2 2*x .A,0,0 .B,2,4 | y = 2x va por arriba de y = x² entre 0 y 2

1) Igualá para hallar los cortes: 0 y 2. 2) ¿Cuál va arriba? Probá x = 1: 2 contra 1. 3) ∫ de 0 a 2 de (2x − x²) = 4 − {8/3} = {4/3}.

No importa si las curvas están debajo del eje: arriba menos abajo funciona igual. Si se cruzan en el medio, separá.

## Teorema fundamental
F(x) = ∫ de 0 a x de e^(−t²) dt tiene derivada e^(−x²), aunque no podamos escribir F. Si el límite superior es x³, aparece la cadena: por 3x².

## Volúmenes
Girando y = f(x) alrededor del eje x: V = π ∫ f² dx. Con f = r constante sale el cilindro. Con la recta y = {r//h}x, sale {1/3}πr²h: **el tercio del cono**, por fin demostrado. Con la semicircunferencia, la esfera.

## Valor medio
La altura de un rectángulo con la misma área: {1//b − a} ∫ f. La temperatura media de un día se calcula así, no promediando máxima y mínima.

## Aproximar
Trapecios: con n franjas, sumá alturas. Sirve cuando no hay primitiva o solo hay datos medidos cada hora.

## El perfil de un florero
Fotografiá de costado un florero o una botella curva junto a una regla. Marcá el radio cada 2 cm de altura. Calculá el volumen con discos: suma de πr² · 2. Llenalo con agua y medí. ¿Cuánto fue el error? Repetí con franjas de 1 cm. ¿Mejora? Probá ajustar el contorno con una parábola y usar Barrow.
