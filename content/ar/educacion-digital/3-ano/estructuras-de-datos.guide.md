## La guardia de un sábado a la noche
En una guardia hay una pila de historias clínicas, una cola de gente sentada, un tablero con las camas y un fichero por apellido. Nadie estudió programación para armarla, y sin embargo están las **cuatro** estructuras de esta unidad. Cada una resuelve una pregunta distinta.

| Pregunta | Estructura |
| ¿qué fue lo último? | pila |
| ¿a quién le toca? | cola |
| ¿qué datos tiene Pérez? | diccionario |
| ¿qué hay en la fila 2, cama 3? | matriz |

## Pila y cola
!pic ard-pilacola | En la pila hay una sola boca. En la cola, dos puntas.

```py
pila = []
pila.append("escribir")
pila.append("negrita")
pila.append("borrar")
print("deshago", pila.pop())
print("deshago", pila.pop())
print(pila)
---
deshago borrar
deshago negrita
['escribir']
```

Para una cola, Python trae `deque`: sacar del principio de una lista larga es lento, porque todos se tienen que correr.

```py
from collections import deque
cola = deque(["Rosa", "Aldo"])
cola.append("Nora")
print(cola.popleft(), cola.popleft())
print(list(cola))
---
Rosa Aldo
['Nora']
```

## ¿Y si llega un infarto?
En la guardia no se atiende por orden de llegada: se clasifica la gravedad. Es una **cola de prioridad**. Mirá cómo cambia la regla sin cambiar los datos:

```py
espera = [(3, "esguince"), (1, "dolor de pecho"), (2, "corte profundo")]
for nivel, motivo in sorted(espera):
    print(nivel, motivo)
---
1 dolor de pecho
2 corte profundo
3 esguince
```

## Paréntesis que cierran
Un uso elegante de la pila: controlar que cada paréntesis abierto se cierre.

::: ¿Está bien escrito?
? `( [ ) ]`
Abro ( y la apilo. Abro [ y la apilo.
Llega ): arriba está [. No coincide.
= Mal, aunque haya la misma cantidad de cada uno. Contar no alcanza: importa el **orden**.
:::

## Matrices: una lista de listas
!cells libre libre ocupada / ocupada libre! libre noidx | `camas[1][1]`: fila 1, columna 1, contando desde cero.

```py
camas = [["libre", "libre", "ocupada"], ["ocupada", "libre", "libre"]]
libres = 0
for fila in camas:
    libres = libres + fila.count("libre")
print("camas libres:", libres)
---
camas libres: 4
```

Trampa clásica: `[[0] * 3] * 2` crea **la misma** fila dos veces. Cambiás una y cambian las dos. Usá `[[0] * 3 for f in range(2)]`.

## Del problema a la estructura
!flow snail=definir ; tree=elegir ; paper=prototipo ; key=probar | Primero la pregunta que más se repite. Después la estructura.

Error común: elegir la estructura que uno sabe usar. Si tu programa busca por nombre mil veces y guardaste todo en una lista, no necesitás una computadora más rápida: necesitás un diccionario.

## Lo que hay que decidir con otros
¿Qué dato guardar de cada paciente y cuál no? ¿Quién lo ve? Los datos de salud son **sensibles** por ley. La estructura también puede proteger: separar el nombre del diagnóstico.

## La salita del barrio
Diseñen el sistema de turnos de un centro de salud: vacunas, controles y urgencias. Dibujen qué estructura usa cada parte. Después simulen con papelitos diez minutos de una mañana, con dos personas que faltan y una emergencia. ¿Qué se rompió? Cambien **una** decisión y repitan.
