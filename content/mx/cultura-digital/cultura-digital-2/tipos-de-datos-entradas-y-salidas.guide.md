## La tiendita necesita un programa
Doña Meche quiere cobrar más rápido. Antes de escribir una línea hay que contestar: ¿qué **entra**, qué se **hace** y qué **sale**?

!flow apple=productos_y_pago ; key=sumar_y_restar ; paper=total_y_cambio | Todo problema cabe en este molde.

| Dato | Ejemplo | Tipo en Python |
| nombre del producto | "leche" | str |
| piezas | 3 | int |
| precio | 27.50 | float |
| ¿es cliente frecuente? | True | bool |

## Un código postal no es un número
El centro de la Ciudad de México es 06000. Si lo guardas como entero, se pierde el cero.

```py
cp = "06000"
print(cp)
print(int(cp))
---
06000
6000
```

Regla práctica: si **no vas a hacer cuentas** con él, es texto. Aplica al teléfono, la CURP y la matrícula.

## input siempre entrega texto
```py
# input: 5
# input: 7
a = input()
b = input()
print(a + b)
print(int(a) + int(b))
---
57
12
```

El signo `+` hace cosas distintas según el tipo: **pega** textos y **suma** números.

::: Predice
? ¿Qué muestra `print("3" * 4)`? ¿Y `print(3 * 4)`?
El texto se repite cuatro veces.
El número se multiplica.
= `3333` y `12`.
:::

## El programa de doña Meche
```py
precio = 27.50
piezas = 3
pago = 100
total = precio * piezas
print("Total:", total)
print("Cambio:", pago - total)
---
Total: 82.5
Cambio: 17.5
```

## Cociente y residuo
`//` dice cuántas veces cabe; `%`, cuánto sobra.

::: Cajas de aguacate
? Hay 130 aguacates y en cada caja caben 24. ¿Cuántas cajas se llenan y cuántos quedan sueltos?
El 24 cabe 5 veces: 24 × 5 = 120.
Sobran 130 − 120 = 10.
En Python, `130 // 24` da 5 y `130 % 24` da 10.
= 5 cajas y 10 sueltos.
:::

Con `% 2` se sabe si un número es par: el residuo es 0.

## Decimales con sorpresa
```py
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
---
0.30000000000000004
0.3
```

La computadora guarda en binario, y ahí 0.1 no cabe exacto, como a nosotros no nos cabe {1/3}. En programas de dinero se redondea o se trabaja en centavos enteros.

## Entradas en la vida diaria
En un cajero automático: entran la tarjeta, el NIP y el monto. Salen los billetes, el comprobante y el nuevo saldo. El **saldo anterior** no lo tecleas tú: viene de otra máquina, pero también es una entrada.

## Fallas típicas
- `edad = input()` y después `edad >= 18`: compara texto con número y truena.
- Escribir 1,250 en Python: la coma separa **dos** valores.
- `"True"` con comillas es texto, no valor lógico.

## Tu ficha técnica
Escoge un aparato: elevador, microondas, cobro del camión. Haz una tabla con cinco datos: nombre, tipo, si es entrada o salida y un valor **imposible** (−3 pisos). Escribe la comprobación que evitaría cada uno. ¿Qué dato puso más problemas para decidir su tipo?
