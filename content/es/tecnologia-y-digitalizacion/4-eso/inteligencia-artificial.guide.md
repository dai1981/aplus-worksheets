## Aceitunas sin instrucciones

¿Cómo le explicas a una máquina qué es una aceituna picada? «Tiene una mancha oscura». ¿De qué tamaño?, ¿y si es una sombra? Escribir todas las reglas es imposible. Hay otro camino: enseñarle miles de fotos ya clasificadas y que **encuentre ella** las diferencias. Eso es el aprendizaje automático, y en las almazaras y las plantas de envasado se usan máquinas que trabajan así.

!flow ejemplos con etiqueta ; entrenamiento ; modelo ; predicción | Las reglas no las escribe nadie: salen de los datos.

## El método del vecindario

El algoritmo de los **k vecinos más cercanos** es de los más sencillos: para clasificar algo nuevo, mira qué son los k ejemplos más parecidos y vota.

```py
fruta = [(150, "naranja"), (90, "limón"),
         (160, "naranja"), (100, "limón"),
         (170, "naranja")]
nuevo = 110

def lejos(f):
    return abs(f[0] - nuevo)

cerca = sorted(fruta, key=lejos)
for peso, tipo in cerca[:3]:
    print(peso, tipo)
---
100 limón
90 limón
150 naranja
```

Con k = 3 gana limón por dos votos a uno. ¿Y con k = 5? Naranja, tres a dos: ¡votan hasta los que están lejísimos! Elegir k es parte del trabajo. Suele ser impar para evitar empates.

## Examinar al modelo

Nadie se fía de un alumno que ha visto las preguntas del examen. Por eso se guardan algunos ejemplos **sin enseñárselos** y se usan al final para poner nota.

::: Un 95 % que engaña
? De 100 radiografías, 5 muestran una enfermedad. Un programa contesta siempre «sano». ¿Cuál es su exactitud? ¿Sirve?
Acierta las 95 sanas: 95 %.
De las 5 enfermas no detecta ninguna.
= 95 % de exactitud y no sirve para nada
:::

Moraleja: pregunta siempre **en qué se equivoca** y qué consecuencias tiene cada error. Dejar pasar una enfermedad y dar un susto innecesario no cuestan lo mismo.

## Datos torcidos, decisiones torcidas

Si entrenas con los contratos de una empresa que durante treinta años apenas contrató a mujeres, el modelo aprenderá esa costumbre como si fuera una norma. No tiene mala intención: **no tiene ninguna**. Repite lo que hay en los datos.

- ¿Quién falta en los ejemplos?
- ¿Quién puso las etiquetas?
- ¿Se puede reclamar si se equivoca?

## Las que escriben y dibujan

Un modelo de lenguaje se ha entrenado con cantidades enormes de texto para predecir qué palabra encaja a continuación. Lo hace tan bien que puede resumir, traducir o explicar. Pero «encajar» no es lo mismo que «ser verdad», y a veces **alucina**: inventa un libro, una fecha o una cita con total seguridad.

| Pídele | No le confíes sin comprobar |
| ideas para empezar | datos y fechas |
| otra explicación | citas y bibliografía |
| preguntas para repasar | decisiones de salud o legales |

No le escribas datos personales, ni tuyos ni de otros. Y si la usas en un trabajo, dilo.

## Lo que dice la ley

La Unión Europea tiene desde 2024 un **Reglamento de Inteligencia Artificial**. La idea central: cuanto más daño puede hacer un sistema, más exigencias. Algunos usos están prohibidos, como puntuar a los ciudadanos por su comportamiento; otros, como los que intervienen en exámenes o contrataciones, deben cumplir controles estrictos. También obliga a avisar de que hablas con una máquina.

## Entrena a tu compañero

Prepara veinte tarjetas con dibujos de dos «especies» inventadas que se distingan por algo sutil. Enseña doce con su nombre, sin explicar la regla. Examina con las otras ocho y calcula la exactitud. Ahora repite con otra persona, pero dale un entrenamiento **sesgado**: todas las de una especie, en rojo. En el examen, cambia los colores. ¿Qué ha aprendido en realidad?
