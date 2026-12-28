## Instrucciones para bailar una chacarera
Avance y retroceso, giro, vuelta entera, zapateo y zarandeo, media vuelta, coronación. Quien baila sigue una lista de pasos en orden, repite algunos y elige según el momento. Una coreografía es un **algoritmo** que se ejecuta con los pies.

!flow heart=en_orden ; key=si…_entonces ; snail=otra_vez | Con solo tres ideas se arma cualquier programa: secuencia, selección y repetición.

## Secuencia: el orden importa
```py
a = 5
b = a + 1
a = 10
print(b)
---
6
```

`b` quedó en 6. Cambiar `a` después no viaja hacia atrás: cada línea se ejecuta una vez, en su momento, y listo.

## Selección: un solo camino
!chart Inicio ; /Leer_temperatura ; ?temperatura_<_3 => Tapar_las_plantas => Dejarlas_al_aire ; Fin | Una noche de invierno en la huerta. De cada rombo salen dos flechas y se usa una sola.

```py
t = 8
if t < 3:
    print("riesgo de helada")
elif t < 12:
    print("fresco")
else:
    print("templado")
---
fresco
```

Python revisa **de arriba hacia abajo** y se queda con la primera condición verdadera. Por eso `elif t < 12` no necesita aclarar «y mayor o igual que 3»: si llegó hasta ahí, ya se sabe.

::: ¿Importa el orden de los if?
? Alguien invierte las condiciones: primero `t < 12` y después `t < 3`. ¿Qué imprime con t = 1?
1 es menor que 12: entra en la primera.
Nunca llega a preguntar por 3.
= «fresco», y se hielan las plantas. Va primero la condición más exigente.
:::

## Repetición: dos formas de dar vueltas
**for**: sabés cuántas veces. **while**: sabés hasta cuándo.

```py
for i in range(3):
    print("zapateo", i)
litros = 1
vueltas = 0
while litros < 20:
    litros = litros * 2
    vueltas = vueltas + 1
print(litros, vueltas)
---
zapateo 0
zapateo 1
zapateo 2
32 5
```

El tanque termina en 32 y no en 20: `while` pregunta **antes** de cada vuelta. Con 16 todavía entra, y sale con 32.

## range, sin adivinar
| Escribo | Da |
| `range(4)` | 0 1 2 3 |
| `range(2, 6)` | 2 3 4 5 |
| `range(0, 10, 3)` | 0 3 6 9 |

El último número **no entra**. ¿Cuántos valores hay? El segundo menos el primero.

## El bucle que nunca frena
Si adentro del `while` nada cambia la condición, el programa queda dando vueltas. Antes de ejecutar, buscá la línea que acerca el final. Si no la encontrás, esa es la que falta. Para cortar: Ctrl + C.

## La sangría dibuja el bloque
Cuatro espacios a la derecha significan «esto va adentro». Moverlos cambia el programa sin que aparezca ningún error: es la equivocación más silenciosa de Python.

## Programar a alguien de tu familia
Vendale los ojos con un pañuelo y llevá a esa persona de la cocina a la puerta con solo tres órdenes: *avanzá un paso*, *girá a la derecha*, *frená si tocás algo*. Escribí el programa **antes**. ¿Dónde usaste repetición? ¿Dónde selección? Contá cuántas correcciones hicieron falta.
