## El cierre del círculo
Empezaste con áreas (Arquímedes) y con velocidades (Newton). Aquí se encuentran.

Manejas a velocidad constante de 60 km/h durante 2 h: 120 km. En la gráfica de velocidad es un rectángulo de 2 × 60: **área = distancia**. ¿Y si la velocidad cambia? El área bajo la curva sigue siendo la distancia.

## Rectángulos que se afinan
Área bajo y = x² de 0 a 3.

| Rectángulos | Por abajo | Por arriba |
| 3 | 5 | 14 |
| 6 | 6.875 | 11.375 |
| 30 | 8.555 | 9.455 |
| 300 | 8.955 | 9.045 |

Las dos se cierran sobre **9**.

!draw 300 170 ; - 30,150 280,150 K 2 ; - 30,150 30,15 K 2 ; r 70 146 40 4 G ; r 110 135 40 15 G ; r 150 117 40 33 G ; r 190 92 40 58 G ; r 230 59 40 91 G ; c O 3 "M30 150Q150 150 270 19" ; t 105 60 "por abajo" 14 G | Cada rectángulo se queda corto; con más, el hueco se achica

∫ es una S alargada, de *suma*; dx, el ancho diminuto; f(x), la altura.

## ¿Por qué aparece la antiderivada?
Llama A(x) al área acumulada desde 0 hasta x. Si avanzas un pelito h, agregas una tira de ancho h y altura casi f(x): el área crece f(x) · h. Divide entre h: **A′(x) = f(x)**. La rapidez con que crece el área es la altura de la curva.

Entonces, para hallar áreas busca una función cuya derivada sea f. Para x²: {x³//3}. De 0 a 3: 9 − 0 = 9. Lo que costó 300 rectángulos sale en un renglón.

::: Con dos límites
? ∫ de 1 a 4 de (2x + 3) dx
F(x) = x² + 3x.
F(4) − F(1) = 28 − 4.
= 24
:::

Revisa con geometría: trapecio de alturas 5 y 11, base 3: (5 + 11) × 3 ÷ 2 = 24.

## La constante que se va
x² + 3x + 7 también sirve: (28 + 7) − (4 + 7) = 24. En la integral definida C se cancela. En la indefinida **escríbela**: representa a toda una familia. Con un dato la encuentras: si F(0) = 7, C = 7.

## Área con signo
Debajo del eje, la integral cuenta negativo. ∫ de 0 a 2π de sen x dx = 0: lo de arriba compensa lo de abajo. Si preguntan por **área**, separa en los cruces y suma valores absolutos: 4. En movimiento: la integral de v da el *desplazamiento*; el área total, la *distancia recorrida*.

## Total acumulado
| Integras | Obtienes |
| velocidad | cambio de posición |
| caudal (L/min) | litros |
| costo marginal | costo adicional |
| potencia (kW) | energía (kWh) |

Un tinaco recibe 12 − 0.4t litros por minuto. En 20 minutos: 12 × 20 − 0.2 × 400 = 160 L.

## Y aquí regresa la campana
En primer semestre buscaste probabilidades en una tabla. ¿Qué eran? **Áreas bajo la curva normal**, integrales. La campana no tiene antiderivada expresable con funciones conocidas: por eso se necesitan tablas o computadora, que en el fondo suman rectángulos finísimos (o algo más astuto).

## Comprobar es fácil
Deriva tu resultado: si regresa la función original, está bien. ∫ x³ dx = {x⁴//4} + C, porque su derivada es x³. No hay excusa para entregar una integral sin verificar.

## Ojo
- ∫ f · g no es el producto de integrales.
- La regla {xⁿ⁺¹//n + 1} falla con n = −1: ∫ {1/x} dx = ln|x| + C.
- F(b) − F(a), en ese orden, con paréntesis si F(a) es negativo.

## Velocímetro en video
Desde el asiento de pasajero, graben el velocímetro durante tres minutos (nunca quien maneja) o usen los datos de una aplicación deportiva en una caminata. Anoten la velocidad cada 10 segundos, conviertan a m/s y sumen rectángulos por abajo y por arriba. Comparen con el odómetro o el mapa. ¿Cayó entre las dos sumas? Elaboren un cartel que cuente, en cuatro viñetas, el camino de Zenón al teorema fundamental.
