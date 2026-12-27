## La receta de la abuela

La abuela no te explica el sofrito cada vez que cocina. Dice «haz un sofrito» y tú ya sabes. Una **función** es eso: una palabra que esconde unos pasos ya probados.

```py
def sofrito(cebollas):
    return cebollas * 12

print(sofrito(2))
print(sofrito(5))
---
24
60
```

Minutos de fuego, a doce por cebolla. Una receta, dos usos.

## Anatomía en cuatro partes

- **def** y el nombre: verbo o cosa que calcula. Mejor media_notas que f2.
- **Parámetros**: los huecos. Se llenan al llamar.
- **Cuerpo**: lo que va con sangría. No se ejecuta hasta la llamada.
- **return**: entrega el resultado **y termina** la función.

Lo último tiene consecuencias. Si hay algo debajo de un return, no se ejecuta nunca.

## return no es print

Esta confusión da más problemas que ninguna.

```py
def a(x):
    print(x * 2)

def b(x):
    return x * 2

r = b(4) + 1
print(r)
s = a(4)
print(s)
---
9
8
None
```

La función b **entrega** 8, y con ese 8 se puede seguir operando. La función a lo **enseña** en pantalla y se va con las manos vacías: s guarda None, que significa «nada».

Piensa en un camarero. return te trae el plato a la mesa. print te lo enseña desde la cocina.

## Lo que pasa dentro se queda dentro

```py
def rebaja(p):
    total = p - 5
    return total

total = 100
print(rebaja(30), total)
---
25 100
```

Hay dos variables llamadas total y no se molestan: la de dentro nace y muere con la llamada. Se llama variable **local**. Gracias a eso puedes usar una función sin saber qué nombres empleó quien la escribió.

## Unas funciones llaman a otras

!flow precio con descuento ; más IVA ; ticket | Cada función hace una sola cosa.

::: El precio final
? def d(p): return p − 10 y def iva(p): return p × 1,21. ¿Qué da iva(d(110))?
Se empieza por dentro: d(110) = 100
Después, iva(100) = 121
= 121 €
:::

¿Y d(iva(110))? Primero 133,1 y luego 123,1. Cambiar el orden cambia el resultado: el descuento se aplica antes o después del impuesto.

## No inventes la rueda

Python trae **bibliotecas**, cajones llenos de funciones que mucha gente ha probado.

```py
import math
print(math.sqrt(144))
print(round(math.pi, 2))
---
12.0
3.14
```

Para tus propias funciones puedes hacer lo mismo: guárdalas en un archivo, por ejemplo utiles.py, y escribe import utiles en otro programa de la misma carpeta.

Reutilizar código ajeno tiene dos condiciones: comprobar que su licencia lo permite y **entender** qué hace. Copiar algo que no sabes explicar es invitar a un desconocido a tu programa.

## ¿Cuándo merece la pena una función?

1. Has copiado y pegado las mismas líneas dos veces.
2. Un trozo necesita un comentario para saberse qué hace: ponle ese comentario como nombre.
3. Quieres probar esa parte sola.

## Tu caja de herramientas

Escribe tres funciones que te sirvan de verdad este curso: pasar minutos a horas y minutos, calcular cuánto necesitas en el último examen, saber si un año es bisiesto. Prueba cada una con dos casos que hayas resuelto a mano. Guárdalas juntas. En marzo te alegrarás de no tener que volver a pensarlas.
