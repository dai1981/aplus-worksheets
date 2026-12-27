## Los datos ya vienen en tablas
Una cadena de librerías con dos tiendas y tres productos genera cada día una tabla. Quita los rótulos y tienes una matriz. La gracia está en que las operaciones contestan a preguntas:

| Pregunta | Operación |
| ¿ventas de enero más febrero? | A + B |
| ¿y si todo sube un 10 %? | 1,1 · A |
| ¿cuánto ingresa cada tienda? | A · P |
| ver los productos por filas | Aᵗ |

## Poner etiquetas evita errores
En A · P, piensa en las unidades: (tiendas × **productos**) · (**productos** × precio). La etiqueta del medio debe ser la misma y desaparece. Queda tiendas × precio. Si las etiquetas no casan, el producto no significa nada aunque los números encajen.

::: Un taller hace mesas y sillas
? Mesa: 4 h de trabajo y 9 kg de madera. Silla: 1 h y 3 kg. Pedido: 10 mesas y 40 sillas.
[[10 40]] [[4 9; 1 3]]
10 · 4 + 40 · 1 = 80
10 · 9 + 40 · 3 = 210
= 80 horas y 210 kg
:::

Si además la hora cuesta 15 € y el kilo 2 €, multiplica otra vez: 80 · 15 + 210 · 2 = **1620 €**.

## Multiplicar por la matriz de unos
[[1 1]] a la izquierda suma columnas; [[1; 1]] a la derecha suma **filas**. Así se escriben los totales en el lenguaje de matrices. Suele aparecer en la PAU con la pregunta «interpreta el resultado».

## Inversa 2 × 2
A = [[4 3; 1 1]]. |A| = 1. Cambio de sitio el 4 y el 1, cambio de signo el 3 y el otro 1, divido entre 1: A⁻¹ = [[1 −3; −1 4]].

Compruebo la primera fila de A · A⁻¹: 4 − 3 = 1 y −12 + 12 = 0. Bien.

Una matriz con dos filas proporcionales no tiene inversa. Es como dividir entre 0.

## Ecuaciones matriciales, primero con letras
- AX + B = C → AX = C − B → X = **A⁻¹(C − B)**
- XA = B → X = **BA⁻¹**
- AX = X + B → (A − I)X = B → X = (A − I)⁻¹B

El lado importa. A⁻¹B y BA⁻¹ suelen ser distintos. Y nunca escribas {B/A}.

## Predecir cuotas de mercado
Dos compañías de móvil, R y S. Cada año, R conserva al 80 % de sus clientes y S, al 90 %. Hoy tienen el 50 % cada una.

[[0,5 0,5]] [[0,8 0,2; 0,1 0,9]] = [[0,45 0,55]]

Al año siguiente se multiplica otra vez: R baja a 0,415. ¿Desaparecerá? No. Busca x con 0,8x + 0,1(1 − x) = x: x = **{1/3}**. Se estabiliza ahí.

## Potencias con patrón
Si A² = A, todas las potencias son A. Si A² = I, alternan. Calcula A² y A³ **antes** de contestar por A⁵⁰.

## Tu propia red
Haz una matriz con cinco personas de tu grupo: 1 si alguien sigue a otra en una red social y 0 si no. No tiene por qué ser simétrica. Suma las columnas: ¿quién tiene más seguidores? Eleva al cuadrado: ¿qué cuenta cada número? Usa la función de producto de matrices de tu hoja de cálculo. ¿Quién sería la mejor persona para difundir una noticia?
