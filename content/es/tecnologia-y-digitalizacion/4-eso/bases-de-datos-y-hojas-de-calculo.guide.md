## La biblioteca que se hizo un lío

La biblioteca del centro llevaba los préstamos en una hoja: libro, alumno, teléfono, curso. Irene sacó doce libros y su teléfono quedó escrito doce veces. Cuando cambió de número, se corrigió en nueve filas. ¿Cuál era el bueno? Nadie lo sabía.

La solución es una idea sencilla: **cada dato se guarda una sola vez**.

## Dos tablas y un hilo

| id | nombre | curso |
| 7 | Irene | 4.º A |
| 9 | Samir | 4.º B |

| libro | id_alumno | días |
| Nada | 7 | 12 |
| Momo | 9 | 4 |
| Platero y yo | 7 | 20 |

El número 7 es el hilo. En la primera tabla es la **clave primaria**: no se repite nunca. En la segunda es una **clave ajena**, que señala a una fila de la otra. El nombre no sirve de clave, porque puede haber dos Irenes.

## Preguntar con SQL

```sql
SELECT libro, dias
FROM prestamo
WHERE dias > 10
ORDER BY dias DESC
```

Léelo como una frase: *elige el libro y los días, de la tabla préstamo, donde los días pasen de diez, ordenado de más a menos*. Saldrían Platero y yo (20) y Nada (12).

Las otras palabras útiles resumen en vez de enseñar filas:

```sql
SELECT id_alumno, COUNT(*)
FROM prestamo
GROUP BY id_alumno
```

GROUP BY hace montones y COUNT cuenta cada montón: el 7 tiene dos préstamos; el 9, uno.

## Y, O y los paréntesis

::: ¿Cuántas filas?
? Hay cinco préstamos de 3, 8, 12, 15 y 20 días. Los de 8 y 15 son de cómics. ¿Cuántas filas devuelve WHERE dias > 10 AND genero = ’cómic’? ¿Y con OR?
Más de 10 días: 12, 15 y 20. Cómics: 8 y 15.
AND: las dos cosas a la vez, solo el de 15.
OR: al menos una, 8, 12, 15 y 20.
= 1 fila con AND, 4 filas con OR
:::

Cuidado con el lenguaje de la calle. «Quiero los de 4.º A **y** los de 4.º B» se escribe con **OR**: ningún alumno está en las dos clases a la vez.

## La hoja de cálculo, para calcular

Una hoja es imbatible para probar cuentas. Lo importante es que las fórmulas apunten a celdas y no a números escritos a mano.

- **=B2*C2** copiada hacia abajo se convierte en =B3*C3: referencia **relativa**.
- **=B2*$F$1** sigue mirando siempre a F1: referencia **absoluta**, perfecta para el IVA.

=PROMEDIO, =MAX, =MIN y =CONTAR.SI resuelven casi todo un trabajo de clase.

## La media no lo cuenta todo

```py
sueldos = [1200, 1250, 1300, 1350, 9000]
media = sum(sueldos) / len(sueldos)
mediana = sorted(sueldos)[len(sueldos) // 2]
print(media, mediana)
---
2820.0 1300
```

En esa empresa, ¿se cobra bien? La media dice 2820 €; cuatro de cinco no llegan ni a la mitad. La **mediana**, el valor del centro, describe mejor lo que gana una persona corriente. Cuando haya un dato muy alejado, da las dos.

## Elegir el gráfico

Líneas para lo que cambia con el tiempo; barras para comparar cosas distintas; sectores solo si hay pocas partes de un todo. Tres comprobaciones antes de entregarlo: el eje empieza en cero (en barras, siempre), hay título y hay unidades.

## Investigación con datos de verdad

Entra en el portal de datos abiertos de tu ayuntamiento o en el del Gobierno, *datos.gob.es*. Descarga una tabla que te despierte una pregunta: árboles, bicicletas, ruidos, precios. Límpiala (filas vacías, fechas mal escritas), calcula media y mediana y haz **un** gráfico. Termina con una frase que empiece por «Los datos muestran que…» y otra que empiece por «Lo que estos datos no dicen es…».
