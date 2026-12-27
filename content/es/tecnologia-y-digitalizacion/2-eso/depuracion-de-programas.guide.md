## Un detective con teclado

Ningún programa sale bien a la primera. Tampoco los de quien lleva veinte años programando. La diferencia es que esa persona no cambia cosas al azar: **busca pistas**.

Hay tres tipos de sospechoso.

| Error | Qué ves | Dónde mirar |
| de sintaxis | no arranca | la línea indicada o la anterior |
| de ejecución | arranca y se para | el dato que recibió |
| lógico | termina, pero miente | todo el razonamiento |

El tercero es el más peligroso: el ordenador no avisa, porque para él todo ha ido bien.

## Leer el mensaje, de abajo arriba

Cuando Python se detiene, la **última** línea dice qué ha pasado. Aprende estos cuatro nombres y tendrás medio trabajo hecho.

- **SyntaxError**: falta algo al escribir, casi siempre dos puntos, una comilla o un paréntesis.
- **NameError**: usas un nombre que no existe. ¿Lo escribiste con otra letra?
- **TypeError**: mezclas tipos, por ejemplo "3" + 4.
- **IndexError**: pides una posición que la lista no tiene.

A veces el error está una línea **más arriba** de la que señala: el paréntesis que no cerraste en la 5 se nota en la 6.

## La traza: hacer de ordenador

Este programa debería contar los días de más de 30 grados. Muestra 1 y la respuesta correcta es 3.

```py n
dias = [31, 28, 33, 35]
c = 0
for t in dias:
    c = 0
    if t > 30:
        c = c + 1
print(c)
---
1
```

Rellena una tabla, una fila por vuelta:

| Vuelta | t | c al final |
| 1.ª | 31 | 1 |
| 2.ª | 28 | 0 |
| 3.ª | 33 | 1 |
| 4.ª | 35 | 1 |

En la segunda vuelta el contador **vuelve a cero**. La culpable es la línea 4: poner c a cero dentro del bucle borra lo contado. Sobra.

## El print espía

¿No quieres hacer la tabla a mano? Mete un print dentro del bucle y que hable el programa.

```py
s = 0
for i in range(1, 4):
    s = s + i
    print("vuelta", i, "suma", s)
---
vuelta 1 suma 1
vuelta 2 suma 3
vuelta 3 suma 6
```

Cuando encuentres el fallo, borra al espía.

## Casos de prueba que muerden

Una función que decide si se puede entrar en una atracción a partir de 140 cm funciona con 150 y con 120. ¿Está bien? Aún no lo sabes: falta probar **140**, justo en la frontera, donde se confunden > y >=.

::: Preparar las pruebas
? Un programa calcula la media de una lista de notas. ¿Con qué listas lo probarías?
Una normal: [6, 8] debe dar 7.
Una con un solo valor: [5] debe dar 5.
Una vacía: [ ] provocaría una división entre cero.
= Un caso corriente, uno mínimo y uno límite
:::

La respuesta se calcula **antes**, a mano. Si no, cualquier número que salga te parecerá bueno.

## Un cambio cada vez

Si tocas cinco líneas y de pronto funciona, no sabrás cuál era el error. Y si deja de funcionar, tampoco. Cambia una, ejecuta, observa. ¿Sigues atascado? Explícale el programa en voz alta a alguien, o a un muñeco. Al llegar a la línea mala, muchas veces te oyes decir: «y aquí hace… ah».

## Duelo de bichos

Escribe un programa de seis líneas que funcione. Haz una copia y esconde en ella **un** error lógico. Cámbiate la copia con otra persona: gana quien lo encuentre antes y sepa explicar en una frase por qué el resultado era falso. Guardad los errores de toda la clase; en junio tendréis una guía estupenda.
