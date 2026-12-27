## ¿Cómo se come un elefante?
A mordidas. Organizar el festival de Día de Muertos del plantel asusta. “Conseguir 40 flores de cempasúchil para el jueves”, no. **Descomponer** es partir hasta que cada pedazo se pueda hacer y comprobar.

!tree Festival(Ofrenda(Flores,Pan),Música(Banda,Sonido),Avisos(Cartel)) | Las hojas del árbol son tareas; lo de arriba, solo nombres de grupo.

¿Cuándo parar? Cuando puedas decir **quién**, **cuándo** y **cómo sabrás que quedó**.

## Descubrir lo que se repite
Observa estos cálculos:

- papel para una mesa de 2 por 1: 2 × 1
- papel para una mesa de 3 por 1.5: 3 × 1.5
- papel para la pared de 6 por 2: 6 × 2

Cambian los números; la **idea** es la misma. Lo que cambia se vuelve **parámetro**.

```py
def papel(largo, ancho):
    return largo * ancho
print(papel(2, 1) + papel(3, 1.5) + papel(6, 2))
---
18.5
```

Eso es **generalizar**: resolver una vez para todos los casos.

## Papel picado: un patrón con parámetros
```py
def tira(figura, veces):
    return (figura + "-") * veces
print(tira("flor", 3))
print(tira("calavera", 2))
---
flor-flor-flor-
calavera-calavera-
```

Con dos parámetros salen infinitas tiras.

::: ¿Qué debe ser parámetro?
? Quieres una función que calcule el costo de un viaje escolar: renta del autobús $6 000, entrada $80 por persona. El año próximo cambiarán los precios.
Cambia: cuántas personas van.
También cambian la renta y la entrada.
= Tres parámetros: `costo(personas, renta, entrada)`. Lo fijo es la fórmula: renta + entrada × personas.
:::

::: Costo por persona
? ¿Cuánto toca a cada quien si van 40? ¿Y si van 30?
40: 6 000 + 80 × 40 = 9 200; 9 200 ÷ 40 = 230.
30: 6 000 + 80 × 30 = 8 400; 8 400 ÷ 30 = 280.
= $230 y $280. Como ya tienes la función, probar otro número no cuesta nada.
:::

## Pasar de un cuadrado a cualquier polígono
| Figura | Lados | Giro |
| triángulo | 3 | 120° |
| cuadrado | 4 | 90° |
| hexágono | 6 | 60° |

Lados × giro siempre da 360. Entonces el giro es 360 ÷ n, y un solo programa dibuja todos.

## Probar por partes
Primero verifica cada función sola. Luego júntalas. Si algo falla al unirlas, ya sabes que el problema está **en la unión**, no adentro.

## Demasiado general
Una función con catorce parámetros que “sirve para todo” no la entiende nadie. Generaliza cuando ya viste **dos o tres** casos parecidos, no antes.

## Confusiones
- “Descomponer es hacer una lista.” También hay que decidir qué depende de qué.
- “Copiar y pegar es más rápido.” Hasta que encuentras un error y está en ocho lugares.
- `def` sin llamada: la función existe, pero no ha hecho nada.

## Plan de rescate
Escojan un problema del plantel: fugas de agua, filas en la cooperativa, basura. Hagan un árbol de por lo menos tres niveles. Pinten las hojas que se puedan resolver **esta semana**. Busquen dos ramas que se parezcan y escriban la solución general con sus parámetros.
