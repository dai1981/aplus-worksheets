## Reglas o ejemplos
¿Cómo le explicas a una máquina qué es un tlacuache? Puedes escribir reglas: gris, hocico largo, cola pelona… y una rata cumple casi todas. O puedes darle cinco mil fotos con etiqueta y dejar que **encuentre** las diferencias. Lo segundo es aprendizaje automático.

| Programa tradicional | Aprendizaje automático |
| reglas + datos → respuesta | datos + respuestas → reglas |

## Dime con quién te juntas
!pic mxd-vecinos | El método de los k vecinos: la fruta nueva recibe la etiqueta de la mayoría.

::: Clasifica un aguacate
? Mides peso (g) y largo (cm). Vecinos más cercanos al nuevo: Hass, Hass, criollo, Hass, criollo. ¿Qué dice con k = 1? ¿Con k = 5?
k = 1: Hass.
k = 5: 3 Hass, 2 criollos.
= Hass en los dos casos. Con k par podría haber empate; por eso se prefiere impar.
:::

```py
datos = [((2, 8), "limón"), ((3, 7), "limón"), ((8, 3), "naranja"), ((9, 2), "naranja")]
def cerca(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
nueva = (4, 6)
orden = sorted(datos, key=lambda d: cerca(d[0], nueva))
print([e for _, e in orden[:3]])
---
['limón', 'limón', 'naranja']
```

## Exámenes con preguntas nuevas
Si evalúas al modelo con las mismas fotos con que estudió, sale 100 % y no prueba nada: las memorizó. Se aparta una parte **antes** de entrenar.

## Acertar no basta
::: Un detector perfecto… e inútil
? De 1 000 mensajes, 10 son fraude. Un programa dice siempre “no es fraude”. ¿Cuál es su exactitud?
Acierta en 990 de 1 000.
= 99 %, y no detecta **ninguno**. Hay que preguntar: de los 10 fraudes, ¿cuántos encontró?
:::

| | Era fraude | No era |
| dijo fraude | acierto | falsa alarma |
| dijo que no | se escapó | acierto |

¿Qué es peor? En un filtro de correo, la falsa alarma. En un estudio de cáncer, lo que se escapa.

## Sesgo
Un reconocimiento facial entrenado casi solo con piel clara falla más con piel morena. Un traductor con pocos textos en tseltal lo traduce mal. No hay mala intención en la máquina: hay **huecos en los datos**. En México se hablan 68 lenguas indígenas. ¿Quién graba esos ejemplos y con qué permiso?

## Los que escriben solos
Un modelo de lenguaje calcula qué palabra sigue, una por una. Por eso escribe fluido y por eso puede **inventar**: un dato falso también suena bien. No consulta la verdad; produce lo probable.

Úsalo así:

- para lluvia de ideas y para pedir otra explicación;
- con preguntas que **puedas comprobar**;
- sin meter datos personales, tuyos ni de otros;
- diciendo que lo usaste.

::: ¿Trampa o ayuda?
? a) Le pides que escriba tu ensayo. b) Le pides que te haga tres preguntas difíciles sobre tu ensayo.
En a) el trabajo de pensar lo hizo otro.
En b) sigues pensando tú, y más.
= La diferencia es quién se queda con el aprendizaje.
:::

## También cuesta
Entrenar y usar modelos grandes consume electricidad y agua. Hay además trabajo humano poco visible: miles de personas etiquetan imágenes por salarios bajos.

## Mitos
- “La IA es neutral porque es matemática.” Aprende de datos hechos por personas.
- “Entiende lo que digo.” Encuentra patrones.
- “Nos quitará todo el trabajo.” Cambiará tareas, unas más que otras.

## Entrena sin computadora
Reúnan 30 hojas de tres especies de árboles. Midan largo y ancho y marquen 24 en una gráfica, con un color por especie. Clasifiquen las otras 6 con k = 3. Calculen los aciertos. ¿Qué tercera medida ayudaría? Ahora quiten del entrenamiento una especie: ¿qué contesta el modelo cuando la ve?
