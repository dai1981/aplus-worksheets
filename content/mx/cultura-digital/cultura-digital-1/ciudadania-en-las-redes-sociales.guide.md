## Frida Sofía, la niña que no existía
Después del sismo del 19 de septiembre de 2017, millones de personas siguieron el rescate de “Frida Sofía” bajo los escombros de una escuela en la capital. Televisión y redes repitieron detalles durante horas. La niña nunca existió. No hubo un villano con un plan: hubo prisa, miedo, esperanza y nadie que se detuviera a preguntar *¿quién la vio?*

Ese mismo día, un grupo de voluntarios creó **Verificado 19S**: confirmaban cada petición de ayuda con alguien en el lugar antes de compartirla. Así los víveres llegaron adonde hacían falta. Misma red, dos maneras de usarla.

## Método de cuatro pasos
| Paso | Pregunta |
| Para | ¿qué emoción me provocó? |
| Fuente | ¿quién lo dice y cómo lo sabe? |
| Busca | ¿lo cuentan otros? |
| Origen | ¿de dónde salió la foto o la frase? |

!pic mxd-noticia | Señales para sospechar. Una sola no prueba que sea falsa; varias juntas, sí deben frenarte.

## ¿Qué tan rápido crece un rumor?
::: Cadena familiar
? Una persona reenvía un audio a 5 contactos. Cada uno lo manda a otros 5, y así. ¿Cuántas personas lo reciben en la cuarta ronda?
Ronda 1: 5. Ronda 2: 25. Ronda 3: 125.
Ronda 4: 125 × 5 = 625.
= 625. Y si en la primera ronda dos personas no lo reenvían, en la cuarta serán 375.
:::

```py
personas = 1
for ronda in range(1, 5):
    personas = personas * 5
    print(ronda, personas)
---
1 5
2 25
3 125
4 625
```

No compartir **sí** tiene efecto.

## La burbuja
La red te muestra lo que probablemente te gustará, porque así te quedas. Si solo ves gente que piensa como tú, parecerá que “todo mundo” opina igual. Prueba: busca el mismo tema en el celular de alguien de otra edad y comparen los primeros cinco resultados.

## Discutir sin destruir
> “Eso es una tontería.” /
> ==“¿Me pasas de dónde lo sacaste? Encontré un dato distinto.”==

La segunda no te obliga a estar de acuerdo. Critica la **idea** y deja a la **persona** en paz.

## Ciberacoso
Es repetido, busca lastimar y hay desequilibrio de poder. Quien mira también decide.

- No lo reenvíes ni “solo para que veas”.
- Guarda capturas con fecha y nombre de usuario.
- Escríbele a quien lo sufre: “Vi lo que pasó. No estás solo.”
- Avisa a una persona adulta de confianza. También puedes llamar al 088, de la Guardia Nacional, o a la Línea de la Vida, 800 911 2000, si alguien está pasándola muy mal.

## Afirmaciones a prueba
- “Tiene 50 mil compartidos, algo de cierto ha de tener.” Lo falso y sorprendente suele correr más.
- “Me lo mandó mi tía, que es maestra.” Confías en ella; ¿y en quien se lo mandó a ella?
- “Puse *no sé si sea cierto* y lo compartí.” Lo compartiste.

## Reto Verificado
Elijan tres publicaciones que hayan circulado esta semana en sus chats. Apliquen los cuatro pasos y redacten para cada una un veredicto de dos líneas: *verdadero, falso, engañoso* o *no se puede saber*, con enlace a su prueba. Hagan un cartel para la entrada del plantel.
