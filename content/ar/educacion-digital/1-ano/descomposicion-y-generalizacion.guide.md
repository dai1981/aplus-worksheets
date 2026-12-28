## Un mural de 40 metros cuadrados
El centro de estudiantes quiere pintar la pared del fondo. Dicho así, asusta. ¿Por dónde se empieza? Nadie pinta un mural: se elige un boceto, se mide la pared, se cuadricula, se calcula la pintura, se reparten los cuadros. Cada parte la puede hacer **alguien distinto** y se puede revisar **por separado**.

!tree Mural(Diseño(Boceto,Medir),Materiales(Látex,Rodillo),Gente(Turnos)) | Las hojas son tareas concretas. Lo de arriba solo agrupa.

## ¿Cuándo dejar de partir?
Una parte ya es chica cuando podés contestar que sí a estas tres:

- ¿Sé cómo hacerla?
- ¿Puedo comprobar que está bien **sin** las demás?
- ¿Se explica en una oración?

## Mirar qué se repite
Un cuadrado en Scratch o con un robot:

```blocks
repetir 4
  avanzar 100
  girar 90
```

Un triángulo equilátero:

```blocks
repetir 3
  avanzar 100
  girar 120
```

¿Qué cambió? La cantidad de lados y el ángulo. ¿Qué quedó igual? La **forma** del programa. Y hay algo más escondido: 4 · 90 = 360 y 3 · 120 = 360. El giro siempre es 360 : lados.

## Generalizar es ponerle nombre a lo que cambia
```py
def giro(lados):
    return 360 / lados

for n in [3, 4, 6, 8]:
    print(n, "lados:", giro(n), "grados")
---
3 lados: 120.0 grados
4 lados: 90.0 grados
6 lados: 60.0 grados
8 lados: 45.0 grados
```

`lados` es el **parámetro**. 360 no: vale siempre igual para cualquier polígono.

::: ¿Parámetro o constante?
? Función que calcula cuántos litros de látex hacen falta para una pared, si 1 litro rinde 8 m² y se dan dos manos.
Cambia de pared en pared: ancho y alto.
Puede cambiar: rendimiento y manos, si se cambia de marca.
= Ancho y alto, seguro. Para el mural: 40 · 2 : 8 = 10 litros.
:::

Un parámetro de menos la vuelve inútil para otros casos. Diez parámetros la vuelven imposible de usar. Python deja poner **valores por defecto**:

```py
def litros(ancho, alto, manos=2, rinde=8):
    return ancho * alto * manos / rinde

print(litros(10, 4))
print(litros(10, 4, manos=3))
---
10.0
15.0
```

## Probar cada pieza
Si el mural sale mal y calculaste todo junto, no sabés dónde buscar. Si `litros` ya fue probada con una pared de 1 × 1, esa parte está descartada. Descomponer también sirve para **encontrar errores**.

## Generalizar de más
«Todos los polígonos giran 90» es una generalización apurada: vio un solo caso. Antes de generalizar, juntá por lo menos **tres** ejemplos distintos.

## Copiar y pegar tiene un costo
Un cálculo copiado en seis lugares se corrige seis veces, o se corrige en cinco y el sexto queda mal. Esa es la razón práctica de las funciones.

## Tu gran proyecto en papelitos
Elegí algo grande: un torneo relámpago, una feria del plato, un viaje de estudios. Escribí una tarea por papelito hasta tener entre 10 y 15. Agrupalos en un árbol. Marcá con un color los que **no se pueden empezar** hasta que termine otro. ¿Cuáles podrían hacerse el mismo día?
