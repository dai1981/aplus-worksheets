## La polilla de 1947
Grace Hopper y su equipo encontraron una polilla atorada en un relevador de la computadora Mark II y la pegaron en la bitácora: “primer caso real de un *bug* encontrado”. La palabra ya se usaba; el insecto la hizo famosa.

Todos los programas tienen errores. Quien programa bien no es quien no los comete: es quien los **caza con método**.

## Tres especies
| Error | Cuándo | Ejemplo |
| sintaxis | antes de empezar | falta `:` |
| ejecución | a medio camino | dividir entre 0 |
| lógico | nunca avisa | promedio mal hecho |

El tercero es el peligroso: el programa termina contento y el resultado es falso.

## Leer el mensaje de abajo hacia arriba
```text
Traceback (most recent call last):
  File "tienda.py", line 4, in <module>
    print(precio / piezas)
ZeroDivisionError: division by zero
```

Última línea: **qué** pasó. Arriba: **dónde**. La línea señalada es donde tronó; la causa puede estar antes: ¿quién puso `piezas` en 0?

## La traza: hacerse computadora
```py
notas = [8, 9, 10]
suma = 0
for n in notas:
    suma = n
print(suma / 3)
---
3.3333333333333335
```

El promedio debería ser 9. Hagamos la tabla:

| Vuelta | n | suma | Debería ser |
| 1 | 8 | 8 | 8 |
| 2 | 9 | 9 | 17 |
| 3 | 10 | 10 | 27 |

En la **segunda** vuelta se separan. `suma = n` borra lo anterior; tenía que ser `suma = suma + n`.

::: Ahora tú
? El programa debe contar cuántos números son mayores que 5, pero siempre da 0 o 1. Dentro del ciclo dice: `cuenta = 0`, luego `if n > 5: cuenta = cuenta + 1`. ¿Qué pasa?
En cada vuelta cuenta vuelve a cero.
= `cuenta = 0` debe ir **antes** del ciclo.
:::

## Partir a la mitad
Un programa de 80 líneas da mal. Pon un `print` en la 40. ¿Ahí ya está mal? El error está arriba. ¿Está bien? Está abajo. Repite: 80, 40, 20, 10, 5. Con unas siete revisiones llegas a la línea.

## Casos de prueba que sí sirven
::: Prueba la función “mayor de tres”
? ¿Por qué no basta con (1, 2, 3)?
Siempre gana el último: no sabes si compara o solo devuelve el tercero.
Hay que cambiar el lugar del mayor, empatar y usar negativos.
= (3, 1, 2), (1, 3, 2), (7, 7, 7), (−4, −1, −6).
:::

## La técnica del pato de hule
Explícale el programa, línea por línea y en voz alta, a un muñeco. A media explicación solemos escuchar nuestro propio error.

!flow paper=leer_mensaje ; snail=hacer_traza ; key=cambiar_una_cosa ; bell=probar | Un cambio a la vez. Si cambias tres y funciona, no sabrás cuál fue.

## Malos hábitos
- Cambiar signos al azar hasta que “jale”.
- Borrar todo y empezar de nuevo.
- Arreglar solo el ejemplo del profesor.
- Dejar el `print` de prueba olvidado.

## Concurso de bugs
Escribe un programa correcto de unas ocho líneas. Mete **un** error lógico y anota en secreto cuál. Intercambia: el otro debe entregar la tabla de la traza, la vuelta donde falla y la corrección. Puntos extra si inventa la prueba que lo habría descubierto desde el principio.
