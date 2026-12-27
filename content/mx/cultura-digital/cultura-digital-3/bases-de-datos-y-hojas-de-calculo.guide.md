## 126 millones de fichas
El Censo de 2020 contó a 126 014 024 personas. En papel, llenarían bodegas. En una base de datos, contestan en segundos: ¿cuántas hablan una lengua indígena?, ¿en qué municipio hay más niñas que niños? El dato suelto no dice mucho; **la pregunta** lo vuelve información.

## Anatomía de una tabla
!pic mxd-tablas | Dos tablas y un número que las une.

- **Registro**: una fila, una cosa.
- **Atributo**: una columna, una característica.
- **Clave primaria**: no se repite nunca. La CURP sirve; el nombre, no.
- **Clave foránea**: el número de otra tabla.

::: ¿Por qué dos tablas y no una?
? Si anotas el teléfono del alumno en cada préstamo y él cambia de número, ¿qué pasa?
Habría que corregirlo en todos sus préstamos.
Si olvidas uno, la base se contradice.
= Con dos tablas, el teléfono está **una sola vez**.
:::

## Preguntar en SQL
```sql
SELECT nombre, poblacion
FROM municipio
WHERE poblacion > 100000 AND estado = 'Puebla'
ORDER BY poblacion DESC;
```

Se lee casi como una frase: *dame* estas columnas, *de* esta tabla, *donde* se cumpla esto, *ordenado* de mayor a menor.

| Cláusula | Pregunta que contesta |
| `COUNT(*)` | ¿cuántos? |
| `AVG(x)` | ¿cuál es el promedio? |
| `GROUP BY` | ¿por cada…? |
| `JOIN` | ¿y de la otra tabla? |

::: AND contra OR
? Una tabla tiene 3 libros de terror, 4 de más de 300 páginas y 2 que cumplen ambas cosas. ¿Cuántos salen con AND? ¿Y con OR?
AND: los que cumplen las dos, 2.
OR: 3 + 4 − 2, porque esos 2 se contaron dos veces.
= 2 y 5.
:::

## La hoja de cálculo
!pic mxd-hoja | Si cambias B2, el total se corrige solo. Eso es lo que no hace una tabla escrita a mano.

**$ congela.** Si tienes el IVA en B1 y precios en A3, A4, A5…, escribe `=A3*$B$1` y copia hacia abajo: A3 cambia a A4, pero B1 se queda.

## Promedio o mediana
::: Sueldos en un taller
? Cinco personas ganan 8, 9, 9, 10 y 64 mil pesos. ¿Cuál es el promedio? ¿Y la mediana?
Suma: 8 + 9 + 9 + 10 + 64 = 100. Promedio: 100 ÷ 5 = 20.
Ordenados, el de en medio es 9.
= Promedio 20 mil; mediana 9 mil. Nadie gana 20: un valor extremo jaló el promedio.
:::

## Limpiar antes de analizar
“CDMX”, “Cd. de México” y “D.F.” son tres lugares para la computadora. Antes de contar: unifica nombres, busca vacíos y desconfía de una edad de 215.

## Traspiés
- Usar una celda para dos datos: “Juan, 5.º B”. Sepáralos.
- Escribir “25 pesos” en vez de 25: ya no se puede sumar.
- Gráfica de pastel con 14 rebanadas. Usa barras.

## INEGI en el salón
Entren al Censo o a la ENDUTIH en la página del INEGI y descarguen un dato de su estado en tres años. Limpien, calculen el cambio porcentual y hagan una sola gráfica con **título que diga la conclusión** (“Subió el uso de internet en Chiapas”), no solo el tema.
