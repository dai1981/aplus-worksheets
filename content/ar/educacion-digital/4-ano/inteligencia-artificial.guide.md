## Enseñarle a una máquina a reconocer una milanesa
¿Cómo le explicás con reglas qué es una milanesa? «Es marrón y chata.» También una suela. «Tiene pan rallado.» También un buñuelo. Hay cosas que sabemos reconocer y no sabemos **explicar**. Para eso sirve el aprendizaje automático: en vez de reglas, se dan ejemplos.

| Programa común | Aprendizaje automático |
| reglas + datos → respuesta | datos + respuestas → **modelo** |
| se puede leer por qué | a veces no se sabe |

## El vecino más parecido
!pic ard-vecinos | La fruta nueva recibe la etiqueta de la mayoría de sus k vecinas.

```py
frutas = [((2, 8), "limón"), ((3, 9), "limón"), ((3, 7), "limón"), ((7, 3), "naranja"), ((8, 4), "naranja"), ((6, 4), "naranja")]
def clasificar(x, y, k):
    d = sorted(((x - a) ** 2 + (y - b) ** 2, e) for (a, b), e in frutas)
    v = [e for dist, e in d[:k]]
    return max(set(v), key=v.count)

print(clasificar(4, 7, 3), clasificar(6, 5, 3))
---
limón naranja
```

¿Por qué k **impar**? Para que no haya empate entre dos clases.

## Tres maneras de aprender
- **Supervisado**: ejemplos con la respuesta puesta (fotos con etiqueta).
- **No supervisado**: sin etiquetas; agrupa lo parecido (clientes que compran igual).
- **Por refuerzo**: prueba, gana o pierde puntos, mejora (un robot que aprende a caminar).

## Medir con datos que no vio
Si estudiás con las preguntas del examen, sacarte 10 no prueba nada. Con los modelos pasa igual: se apartan datos **de prueba**. Un modelo que sabe de memoria el entrenamiento y falla con lo nuevo está **sobreajustado**.

::: 99 % de exactitud, y no sirve
? De 1000 personas, 10 tienen una enfermedad. Un modelo dice «sana» a todas. ¿Qué exactitud tiene?
Acierta en 990 de 1000.
= 99 %, y no encontró a **ninguna** de las 10. Preguntá siempre qué errores comete: un falso negativo acá es mucho peor que un falso positivo.
:::

## De dónde sale la injusticia
Un sistema entrenado con decisiones viejas aprende también las injusticias viejas. Un reconocimiento de voz entrenado con porteños entiende peor a una correntina. Eso es **sesgo**, y no hace falta que nadie lo haya querido.

Arreglos posibles: datos más variados, medir los errores **por grupo**, y que siempre haya una persona a quien reclamarle.

## Las que escriben y dibujan
Un modelo de lenguaje predice qué pedazo de palabra viene después, una y otra vez. No busca en un archivo de verdades. Por eso puede inventar una ley con número y fecha, con el mismo tono seguro.

| Sirve para | No confíes en |
| tener ideas | citas y enlaces sin abrir |
| que te expliquen de otra forma | cuentas largas |
| revisar un borrador | salud, leyes, plata |

Pedirle el trabajo entero es como mandar a otro al gimnasio.

No le des datos ajenos: ni el nombre de un compañero ni una foto.

## Voces que nadie dijo
Con unos segundos de audio se copia una voz. Una defensa casera: acordar en familia una **palabra clave** para llamadas raras.

## ¿Piensa?
Detectar cánceres en una placa, jugar al ajedrez o traducir no exige entender qué es estar enfermo, ganar o querer decir algo. La discusión sobre qué es entender sigue abierta. Lo que está claro es quién **responde** por lo que hace: las personas que la diseñan, la compran y la usan.

## Entrenar sin computadora
Dibujen 20 caritas en tarjetas: contentas y enojadas. Un grupo recibe solo ejemplos dibujados por **una** persona y escribe reglas para distinguirlas. Prueben las reglas con caritas de otra. ¿Qué exactitud lograron? Repitan mezclando dibujantes desde el principio. Expliquen la diferencia con las palabras *entrenamiento*, *prueba* y *sesgo*.
