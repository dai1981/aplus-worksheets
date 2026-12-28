## Qué pasa en el medio segundo del «bip»
Subís al colectivo, apoyás la tarjeta, suena un bip y en la pantalla aparece el saldo nuevo. En ese medio segundo el lector hizo lo mismo que cualquier programa: **recibió** datos, los **procesó** y **mostró** un resultado.

!pic ard-sube | Una entrada (la tarjeta), un procesador y tres salidas: pantalla, luz y sonido.

Hay tres salidas para el mismo resultado. No es un lujo: quien no ve la pantalla escucha el sonido, y quien no oye mira la luz.

## Primero la tabla, después el código
Antes de programar nada, llená esto:

| Entrada | Proceso | Salida |
| saldo, precio del boleto | restar | saldo nuevo |
| peso, precio por kilo | multiplicar | lo que se paga |
| dos fechas | contar los días | cuánto falta |

Si no podés completar la columna del medio **a mano**, la computadora tampoco va a poder.

## Cuatro tipos, cuatro comportamientos
| Tipo | En Python | Qué se puede hacer |
| entero | `int` | contar |
| real | `float` | medir |
| texto | `str` | unir, buscar letras |
| lógico | `bool` | decidir |

El mismo símbolo cambia de trabajo según el tipo:

```py
print(4 + 4)
print("4" + "4")
print("ja" * 3)
---
8
44
jajaja
```

## El número que no es un número
¿Un número de teléfono es un entero? Probá sumarle 1 o sacarle el promedio con el de tu mamá. No significa nada. Además, el código de área 011 empieza con cero, y como entero ese cero se pierde.

Regla: si no vas a **hacer cuentas** con eso, es texto. Van como texto el teléfono, el código postal, la patente y el CUIL.

## En Python el punto manda
En el cuaderno escribimos 2,5. En Python se escribe `2.5`. Si ponés una coma, Python entiende **dos** números sueltos y no avisa:

```py
altura = 1,62
print(altura)
---
(1, 62)
```

## input siempre entrega texto
```py
# input: 13
edad = int(input("¿Cuántos años tenés? "))
print("El año que viene:", edad + 1)
---
El año que viene: 14
```

Sin `int( )`, la línea `edad + 1` da un error de tipo: Python no sabe sumar un texto y un número.

## Verdadero o falso
Una comparación es un dato lógico. Se puede guardar.

::: ¿Alcanza para el boleto?
? `saldo = 850` y `boleto = 900`. ¿Qué valor tiene `saldo >= boleto`?
850 no es mayor ni igual que 900.
= `False`. El lector lo usa para elegir entre luz verde y luz roja.
:::

El `>=` es a propósito: con `>` no dejaría viajar a quien tiene la plata **justa**.

## Tres tropiezos
- `=` guarda; `==` pregunta.
- `"True"` con comillas es un texto, no un valor lógico.
- `10 / 2` da `5.0`, con punto: la división siempre entrega un real.

## Detectives de máquinas
Elegí un aparato de tu casa: microondas, ascensor, lavarropas o portero eléctrico. Hacé la tabla de tres columnas y anotá el **tipo** de cada entrada. Después inventale una salida nueva para alguien que no ve o no oye.
