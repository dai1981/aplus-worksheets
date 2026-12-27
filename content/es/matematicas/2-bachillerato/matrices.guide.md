## Una tabla que opera
Una matriz guarda datos en filas y columnas. Lo interesante es que se puede **multiplicar**, y ese producto significa algo.

Una cafetería vende el lunes 30 cafés y 12 bocadillos; el martes, 25 y 20. El café cuesta 1,50 € y el bocadillo, 4 €.

[[30 12; 25 20]] [[1,5; 4]] = [[93; 117,5]]

Cada fila por la columna de precios: los ingresos de cada **día**. Si intentas multiplicar al revés, las dimensiones no encajan: (2 × 1) por (2 × 2). El sentido y las dimensiones avisan a la vez.

## Antes de multiplicar, dimensiones
(m × **n**) · (**n** × p) = m × p. Los de dentro tienen que coincidir; los de fuera dan el resultado.

::: A = [[2 1; 0 −1]], B = [[1 3; 4 0]]
? AB y BA
AB: 2 · 1 + 1 · 4 = 6; 2 · 3 + 1 · 0 = 6; −4; 0
AB = [[6 6; −4 0]]
BA = [[2 −2; 8 4]]
= No son iguales.
:::

## Lo que ya no vale
| Con números | Con matrices |
| ab = ba | casi nunca |
| ab = 0 → a = 0 o b = 0 | falso |
| (a + b)² = a² + 2ab + b² | A² + AB + BA + B² |
| ab = ac → b = c | solo si A tiene inversa |

Sacar factor común también exige cuidado: AX + X = (A + **I**)X, y no (A + 1)X.

## Ecuaciones matriciales
Despeja como si fuera álgebra, pero sin dividir nunca: multiplica por la inversa **por el mismo lado** en los dos miembros.

- AX = B → X = A⁻¹B
- XA = B → X = BA⁻¹
- AXB = C → X = A⁻¹CB⁻¹
- AX + B = X → (A − I)X = −B → X = (I − A)⁻¹B

En la PAU se valora que lo escribas en **letras** antes de poner un solo número.

## Potencias: busca la regla
Si A = [[1 1; 0 1]], A² = [[1 2; 0 1]] y A³ = [[1 3; 0 1]]. La conjetura Aⁿ = [[1 n; 0 1]] se demuestra por **inducción**: si vale para n, Aⁿ · A = [[1 n+1; 0 1]].

Otras veces A² = I, o A³ = 0, y las potencias se repiten. Calcula tres o cuatro antes de asustarte por A²⁰²⁶: divide el exponente entre el periodo.

## Inversa 2 × 2 y comprobación
Para [[a b; c d]]: cambia de sitio a y d, cambia el signo de b y c, y divide entre ad − bc. Comprueba **siempre** con A · A⁻¹ = I. Es gratis y detecta cualquier fallo.

## Rango: filas que aportan
El rango es el número de filas independientes. Haz Gauss y cuenta las que no quedan a cero. [[1 2 3; 2 4 6; 1 0 1]]: la segunda es el doble de la primera. Rango **2**.

## Grafos y rutas
!draw 340 160 ; - 60,80 160,30 K 3 ; - 60,80 160,130 K 3 ; - 160,30 160,130 K 3 ; - 160,30 280,80 K 3 ; o 60 80 16 #cfe3f5 ; o 160 30 16 #cfe3f5 ; o 160 130 16 #cfe3f5 ; o 280 80 16 #cfe3f5 ; t 60 85 "1" 16 K ; t 160 35 "2" 16 K ; t 160 135 "3" 16 K ; t 280 85 "4" 16 K | Cuatro ciudades y sus vuelos directos.

Escribe la matriz M con un 1 donde hay vuelo. Calcula M². El elemento de la fila 1 y columna 4 cuenta los viajes de 1 a 4 con **una escala**. ¿Por qué? Mira qué se suma en ese producto. Haz lo mismo con las líneas de metro o de autobús de tu ciudad.
