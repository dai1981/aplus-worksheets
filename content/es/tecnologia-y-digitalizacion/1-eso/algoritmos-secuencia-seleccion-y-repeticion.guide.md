## La máquina que no adivina

Pídele a alguien que haga un bocadillo siguiendo solo tus palabras. Si dices «pon el jamón en el pan» sin haberlo abierto, el jamón acaba encima de la corteza. Una persona corrige sola; un ordenador, no. Un **algoritmo** es una lista de pasos tan clara que funciona aunque quien la siga no entienda para qué sirve.

Ha de cumplir tres condiciones: cada paso es **preciso**, el orden **importa** y la lista **termina**.

## Primera pieza: la secuencia

Uno detrás de otro, de arriba abajo. Parece poca cosa, pero cambiar dos líneas de sitio lo cambia todo.

```py
n = 5
n = n + 2
n = n * 10
print(n)
---
70
```

Si multiplicas antes de sumar, sale 52. Compruébalo a mano, línea a línea.

## Segunda pieza: la selección

El programa llega a un cruce y elige. Solo recorre **un** camino.

!chart Inicio ; /leer_temperatura ; ?menos_de_18_grados => encender_calefacción => apagar_calefacción ; Fin | El rombo pregunta; los rectángulos hacen.

Con más de dos opciones se usa elif. Aquí hay una trampa: Python lee las condiciones **por orden** y se queda con la primera que sea verdadera.

```py
nota = 9
if nota >= 5:
    print("Aprobado")
elif nota >= 9:
    print("Sobresaliente")
else:
    print("Suspenso")
---
Aprobado
```

¿Un 9 y solo «Aprobado»? La primera condición ya era cierta. Hay que preguntar primero por la más exigente.

## Tercera pieza: la repetición

Dos bucles, dos situaciones.

| Bucle | Úsalo cuando… |
| for | sabes cuántas vueltas dará |
| while | depende de algo que pasará |

Repartir una carta a cada uno de 6 jugadores: for. Remover la bechamel mientras tenga grumos: while.

```py
agua = 0
vasos = 0
while agua < 1000:
    agua = agua + 300
    vasos = vasos + 1
print(vasos)
---
4
```

Hacen falta 4 vasos de 300 ml para llegar a un litro, aunque sobre un poco. Un for no lo habría sabido de antemano.

## El peligro del while

Si la condición no cambia nunca, el programa da vueltas para siempre. Antes de ejecutar un while, busca la línea de dentro que lo acerca al final. En el ejemplo es la que suma 300.

::: Contar vueltas
? ¿Cuántas veces se escribe «eco» con for i in range(2, 7)?
Empieza en 2 y se para antes de llegar a 7.
Valores: 2, 3, 4, 5, 6.
= 5 veces
:::

## Las tres piezas juntas

Este robot aspirador combina todo: repite, pregunta y actúa.

```blocks
repetir 20
  si hay pared delante entonces
    girar a la derecha
  si no
    avanzar
detener motores
```

El giro y el avance están **dentro** del bucle, y «detener motores», fuera. Lo indica el dibujo de los bloques; en Python lo indican los espacios del principio.

## Tu turno: el algoritmo del semáforo

Escribe con palabras lo que hace un peatón en un semáforo con pulsador. Debe aparecer al menos una pregunta y al menos una espera. Dáselo a un compañero y que lo siga **al pie de la letra** en el pasillo. Cada vez que se quede parado o cruce mal, habrás encontrado un paso que faltaba.
