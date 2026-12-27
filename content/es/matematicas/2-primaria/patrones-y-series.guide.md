## Detectives de reglas
Una serie esconde una **regla**. Tu trabajo es descubrirla. La mejor pista: mira cuánto cambia de un número al siguiente.

!line 340 420 10 350 365 380 395 410 | 350, 365, 380, 395, 410. Todos los saltos miden 15.

Un solo salto no basta para saber la regla. Comprueba **dos o tres** saltos antes de decir «ya lo tengo».

## Hacia delante y hacia atrás
| Serie | Regla | Sigue |
| 204, 208, 212… | sumar 4 | 216 |
| 900, 800, 700… | restar 100 | 600 |
| 95, 90, 85… | restar 5 | 80 |
| 1, 2, 4, 8… | el doble | 16 |

Mira la última. No se suma siempre lo mismo: 1, luego 2, luego 4. Cada número es **el doble** del anterior. ¡También es una regla!

## El hueco del medio
::: 430, 420, ___, 400
? ¿Qué número falta?
De 430 a 420 se restan 10.
420 − 10 = 410
Compruebo con el de después: 410 − 10 = 400. Encaja.
= 410
:::

Si el hueco está **al principio**, camina al revés. En ___, 65, 70, 75 la regla es sumar 5. Hacia atrás, resto 5: 60.

## Figuras que crecen
Con palillos hago cuadrados en fila, pegados unos a otros:

!draw 360 80 ; c #8a5a32 5 "M20 20H60V60H20Z" ; c #8a5a32 5 "M100 20H180V60H100ZM140 20V60" ; c #8a5a32 5 "M220 20H340V60H220ZM260 20V60M300 20V60" | 1 cuadrado, 4 palillos. 2 cuadrados, 7. 3 cuadrados, 10.

¿Por qué suben de 3 en 3 y no de 4 en 4? Porque cada cuadrado nuevo **aprovecha un palillo** del anterior. Con 4 cuadrados harán falta 13.

## El igual es una balanza
!balance 12+3 10+5 = | En los dos platos hay 15.

- ¿Es verdad 30 + 18 = 39 + 9? Calculo cada lado: 48 y 48. **Sí**.
- ¿Es verdad 25 + 5 = 5 + 20? <!--wrong-->

En la segunda salen 30 y 25. **No** es verdad: se escribe 25 + 5 ≠ 5 + 20.

En 8 + 7 = 10 + ___ mucha gente escribe 15. Pero 10 + 15 son 25, y a la izquierda solo hay 15. El hueco es **5**.

A veces ni siquiera hace falta calcular. En 49 + 26 = 50 + ___, he pasado una unidad de un número al otro. Entonces el hueco es 25.

## Errores de detective novato
- Mirar solo el primer salto: 2, 4… ¿Sumar 2 o el doble? Todavía no se sabe. Hace falta ver el tercero.
- Olvidar si la serie sube o baja.
- Copiar el último número en vez de dar el salto.

## Escribe un mensaje en clave
Inventa una regla con dos pasos: *sumo 10, resto 1, sumo 10, resto 1…* Empieza en 20: 20, 30, 29, 39, 38… Da a tu compañero los cinco primeros números. ¿Encuentra la regla?
