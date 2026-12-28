## La polilla del cuaderno
Los errores más caros de la historia de la programación fueron **chiquitos**: un signo, una unidad, un guion que faltaba. En 1947, el equipo de Grace Hopper pegó en el cuaderno una polilla que había trabado una computadora: «primer *bug* real encontrado». El chiste quedó. Encontrar errores es un oficio, y tiene método.

!flow bug=reproducir ; snail=acorralar ; key=corregir_uno ; bell=volver_a_probar | Si no podés hacer que falle cuando querés, todavía no lo entendiste.

## Tres familias
| Error | Cuándo | Quién avisa |
| sintaxis | antes de arrancar | Python |
| ejecución | en la mitad | Python |
| lógico | nunca | **nadie** |

El tercero es el peligroso: el programa termina contento con un resultado falso.

## Leer el mensaje de abajo hacia arriba
```text
Traceback (most recent call last):
  File "notas.py", line 3, in <module>
    print(total / cantidad)
ZeroDivisionError: division by zero
```

La **última** línea dice qué pasó. La anterior, dónde. El resto es el recorrido. En sintaxis, ojo: el paréntesis que falta suele estar en la línea **anterior** a la que señala.

## La traza: jugar a ser la computadora
Este programa quería contar cuántas notas son 7 o más.

```py
notas = [8, 7, 4, 10]
aprobadas = 0
for n in notas:
    if n > 7:
        aprobadas = aprobadas + 1
print(aprobadas)
---
2
```

| n | ¿n > 7? | aprobadas |
| 8 | sí | 1 |
| 7 | **no** | 1 |
| 4 | no | 1 |
| 10 | sí | 2 |

La fila del 7 lo delata: tenía que ser `>=`. Sin la tabla, uno mira el código y «se ve bien».

## Casos que rompen programas
Probar con datos cómodos no prueba nada. Buscá los **bordes**:

- el valor justo del límite (7),
- el cero y los negativos,
- la lista vacía,
- un solo elemento,
- todos iguales.

::: Diseñar pruebas
? Una función dice si un año es bisiesto: divisible por 4, salvo los terminados en 00 que no lo sean por 400. ¿Qué cuatro años probás?
2024: por 4. Sí.
2023: no.
1900: por 100 y no por 400. No.
2000: por 400. Sí.
= Uno por cada camino. Con 2020, 2024 y 2028 estarías probando tres veces lo mismo.
:::

## El print detective
Cuando el programa es largo, poné un `print` en la mitad. ¿El valor ya está mal ahí? El error está antes. ¿Está bien? Después. Con cada pregunta descartás **la mitad** del código.

```py
def promedio(xs):
    s = 0
    for x in xs:
        s = s + x
    print("control: s =", s)
    return s / len(xs)

print(promedio([6, 9, 9]))
---
control: s = 24
8.0
```

## Pato de goma
Explicale tu programa, línea por línea y en voz alta, a un muñeco. Es una técnica real y tiene nombre: *rubber duck debugging*. Funciona porque te obliga a decir lo que el código **hace** y no lo que querías que hiciera.

## Cambiar una cosa por vez
Si tocás tres líneas y anda, no sabés cuál era. Y tal vez agregaste un error nuevo que tapa al otro.

## Sabotaje amistoso
Escribí un programa de 8 líneas que funcione. Hacé una copia y metele **un** error lógico. Intercambialo con alguien. Gana quien primero escribe tres cosas: la línea, un caso que lo muestra y la corrección. Pedir pistas vale, pero resta.
