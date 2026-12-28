## Recorrer la ciudad sin repetir calle
En 1736 la gente de Königsberg se preguntaba si se podía pasear por sus siete puentes sin repetir ninguno. Euler contestó que no, y para demostrarlo **tiró el mapa**: borró distancias, curvas y edificios, y dejó solo puntos y líneas. Había inventado los grafos.

Miremos nuestro mapa con esos ojos.

!pic ard-subte | OB: 9 de Julio, Carlos Pellegrini y Diagonal Norte. PM: Perú, Catedral y Bolívar. AM: Avenida de Mayo y Lima. IN: Independencia.

En el subte hay estaciones con nombres distintos unidas por pasillos. Para cambiar de línea, son **un solo vértice**.

## Contar grados
| Vértice | Aristas que llegan | Grado |
| OB | D, C | 2 |
| PM | A, D, E | 3 |
| AM | A, C, C | 3 |
| IN | C, E | 2 |

2 + 3 + 3 + 2 = 10, el doble de 5 aristas. Siempre da par: cada arista tiene dos puntas.

::: ¿Existe ese grupo?
? En una reunión de 7 personas, cada una dice haber saludado exactamente a 3. ¿Es posible?
Suma de grados: 7 · 3 = 21.
21 es impar.
= Imposible. Alguien contó mal, y no hizo falta estar ahí.
:::

## El truco de Euler
Se puede dibujar un grafo **sin levantar el lápiz ni repetir línea** solo si tiene 0 o 2 vértices de grado impar.

En el subte dibujado hay dos impares: PM y AM. Entonces se puede, pero hay que **empezar en uno y terminar en el otro**. Probá: PM, OB, AM, PM, IN, AM.

Las cuadrillas que barren calles y los camiones de basura usan esta idea para no pasar dos veces por la misma cuadra.

## Guardarlo en la computadora
Un diccionario: cada vértice con la lista de sus vecinos.

```py
subte = {"OB": ["PM", "AM"], "PM": ["OB", "AM", "IN"], "AM": ["OB", "PM", "IN"], "IN": ["AM", "PM"]}
for v in subte:
    print(v, "grado", len(subte[v]))
---
OB grado 2
PM grado 3
AM grado 3
IN grado 2
```

## Buscar por capas
**En anchura**: primero los vecinos, después los vecinos de los vecinos. Como una piedra en la laguna.

!net S=40,85,Vos A=130,35 B=130,135 C=220,35 D=220,135 E=310,85 S-A S-B A-C B-D C-E D-E 350x170 | Capa 1: A y B. Capa 2: C y D. Capa 3: E. El número de capa es la cantidad mínima de aristas.

Así una red social calcula «amigo de un amigo» y un mapa encuentra el viaje con menos combinaciones. Menos combinaciones **no** siempre es menos tiempo: para eso las aristas llevan un **peso** en minutos.

## Muchos o pocos caminos
Si al sacar una arista el grafo se parte en dos, esa arista es un **puente**. Un pueblo unido al resto por una sola ruta tiene un puente: cuando el río corta la ruta, queda aislado.

## Errores al dibujar
- Creer que dos dibujos distintos son grafos distintos. Mové los puntos: si las uniones son las mismas, es **el mismo**.
- Contar un cruce de líneas como vértice. Solo es vértice si está marcado.

## Tu barrio en puntos y líneas
Elegí diez esquinas y dibujá el grafo de las calles. Escribí el grado de cada una. ¿Podés recorrer todas las cuadras sin repetir? Si no, ¿cuántos vértices impares hay? ¿Qué cuadra es un puente? Marcala: es la que habría que asfaltar primero.
