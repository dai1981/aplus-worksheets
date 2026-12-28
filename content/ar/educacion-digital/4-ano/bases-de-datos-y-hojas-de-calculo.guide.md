## La biblioteca popular en una planilla
Al principio fue una planilla: libro, a quién se prestó, teléfono, dirección. Rosa se llevó once libros, así que su dirección está escrita once veces. Se mudó. Corrigieron nueve. Ahora Rosa vive **en dos lugares**. Ese día la planilla quedó chica.

## Cada cosa, una sola vez
!pic ard-tablas | El número de la derecha une las dos tablas.

La **clave primaria** identifica una fila y no se repite. La **clave foránea** apunta a otra tabla. La dirección de Rosa se guarda una vez; los préstamos la señalan.

¿Por qué no usar el nombre como clave? Hay dos Rosa Díaz.

## Preguntar en SQL
```sql
SELECT nombre, altura
FROM cerro
WHERE altura > 6500 AND provincia = 'Catamarca'
ORDER BY altura DESC
```

Se lee casi como una oración: *mostrá* estas columnas, *de* esta tabla, *donde* se cumpla esto, *ordenado* por aquello. Probémoslo de verdad:

```py
import sqlite3
b = sqlite3.connect(":memory:")
b.execute("CREATE TABLE cerro (nombre TEXT, provincia TEXT, altura INTEGER)")
b.executemany("INSERT INTO cerro VALUES (?, ?, ?)", [("Ojos del Salado", "Catamarca", 6891), ("Aconcagua", "Mendoza", 6961), ("Pissis", "Catamarca", 6795), ("Lanín", "Neuquén", 3776)])
for fila in b.execute("SELECT nombre, altura FROM cerro WHERE altura > 6500 AND provincia = 'Catamarca' ORDER BY altura DESC"):
    print(fila)
---
('Ojos del Salado', 6891)
('Pissis', 6795)
```

::: AND no es «y» de la calle
? «Quiero ver los cerros de Mendoza **y** de Neuquén.» ¿AND u OR?
AND pide que un cerro esté en las dos provincias a la vez: da cero filas.
= `WHERE provincia = ’Mendoza’ OR provincia = ’Neuquén’`. En castellano decimos «y», pero cada fila cumple una **u** otra.
:::

## La hoja de cálculo
!pic ard-hoja | Si cambiás B2, el total se corrige solo.

Al copiar una fórmula, las referencias se corren. El signo $ las clava.

| | A | B | C |
| 1 | aumento | 0,15 | |
| 2 | yerba | 4000 | =B2*(1+B$1) |
| 3 | harina | 1200 | =B3*(1+B$1) |

Sin el $, en la fila 3 la fórmula buscaría el aumento en B2, donde está el precio de la yerba.

`=SUMA(B2:B20)`, `=PROMEDIO(…)`, `=CONTAR.SI(C2:C20;">=7")`, `=SI(C2>=7;"aprobó";"recupera")`. En la configuración argentina se separa con **punto y coma**.

## Basura entra, basura sale
«Córdoba», «Cordoba», «CBA» y «córdoba » (con un espacio) son cuatro provincias distintas para la computadora. Antes de graficar: unificar, sacar repetidos, revisar los vacíos. Un vacío **no es** un cero: cambia el promedio.

## ¿Planilla o base de datos?
Planilla: una persona, pocas filas, cuentas y gráficos. Base: varias personas a la vez, miles de filas, datos que se relacionan. No es una más «seria» que otra.

## Gráfico honesto
Líneas para lo que cambia con el tiempo; barras para comparar cosas, **siempre desde cero**; torta solo con pocas partes de un total.

## La base del club
Diseñen en papel la base de un club de barrio: socios, actividades, pagos. Escriban las tablas, la clave de cada una y una línea por cada relación. Después redacten cinco preguntas que haría la tesorera y la consulta que las contesta. ¿Cuál no se puede contestar? Ese dato falta.
