## Un nombre que viene de lejos
“Algoritmo” viene de Al-Juarismi, matemático de Bagdad del siglo IX. Pero la idea es más vieja que él: una receta de tamales, un patrón de telar de cintura y el conteo de los días mayas son listas de pasos que siempre dan lo mismo.

Un buen algoritmo es **claro**, tiene **fin** y sirve para cualquiera que lo siga.

## Tres piezas
| Pieza | Receta | Python |
| secuencia | muele, mezcla, envuelve | una línea tras otra |
| selección | si la masa flota, ya está | `if` … `else` |
| repetición | bate hasta que esponje | `for`, `while` |

En 1966 se demostró que con estas tres alcanza para **cualquier** cálculo.

## Decidir
!chart Inicio ; /Leer_edad ; ?edad_≥_60 => Pasa_gratis => Paga_$5 ; Fin | El acceso a un transporte con apoyo a personas mayores.

```py
edad = 63
if edad >= 60:
    print("Pasa gratis")
else:
    print("Son $5")
---
Pasa gratis
```

::: Tres caminos
? Un estacionamiento cobra $20 hasta 1 h, $45 hasta 3 h y $90 si es más. ¿Cuánto paga quien estuvo 3 h exactas?
h ≤ 1 es falso.
h ≤ 3 es verdadero.
= $45. Los **bordes** (1 y 3) son los que hay que probar siempre.
:::

El orden importa. Si preguntas primero `h <= 3`, quien estuvo media hora pagaría $45.

## Repetir un número conocido de veces
```py
total = 0
for semana in range(1, 5):
    total = total + 50
    print("Semana", semana, "ahorro", total)
---
Semana 1 ahorro 50
Semana 2 ahorro 100
Semana 3 ahorro 150
Semana 4 ahorro 200
```

`range(1, 5)` da 1, 2, 3, 4. El 5 es la barda: no se toca.

## Repetir hasta que algo pase
```py
ahorro = 0
semanas = 0
while ahorro < 330:
    ahorro = ahorro + 50
    semanas = semanas + 1
print(semanas, ahorro)
---
7 350
```

`for` cuando sabes **cuántas**; `while` cuando sabes **hasta cuándo**.

!robot 6 4 1,4,R F2 TL F2 TR F2 goal=5,2 | Avanza 2, gira a la izquierda, avanza 2, gira a la derecha, avanza 2.

## Ciclo infinito
Si dentro del `while` nada cambia la condición, nunca acaba. Pregúntate: ¿qué línea **acerca** al final?

## Sangría
Los espacios mandan en Python.

::: ¿Cuántas veces dice “fin”?
? `for i in range(3):` y debajo, con sangría, `print("va")`; luego, sin sangría, `print("fin")`.
Solo se repite lo que lleva sangría.
= “va” tres veces y “fin” una.
:::

## Revisa estos detalles
- `=` guarda; `==` compara.
- “Sal al gusto” no es un paso: ¿cuánto?
- Que funcione con un ejemplo no prueba que funcione con todos.

## Instrucciones al pie de la letra
Escribe el algoritmo para doblar un barco de papel o hacer un nudo. Un compañero lo sigue **exactamente**, sin que hables. Anota dónde se atoró y reescribe. ¿Cuántas versiones necesitaste? Marca con tres colores la secuencia, las decisiones y las repeticiones.
