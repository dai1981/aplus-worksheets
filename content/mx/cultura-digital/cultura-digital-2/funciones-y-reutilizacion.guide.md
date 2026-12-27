## Una máquina de tortillas
Entra masa, sale tortilla. No necesitas ver los engranes para usarla. Una **función** es eso: le pones un nombre a un trabajo, le das material y te entrega un resultado.

!pic mxd-funcion | Definir no es ejecutar. La función trabaja hasta que alguien la llama.

## return contra print
Es la duda número uno. `print` le **enseña** algo a la persona; `return` le **entrega** algo al programa.

```py
def con_iva(precio):
    return precio * 1.16
total = con_iva(100) + con_iva(50)
print(round(total, 2))
---
174.0
```

Si en lugar de `return` hubiera `print`, no habría nada que sumar: cada llamada valdría `None`.

::: Encuentra la falla
? `def doble(x): print(2 * x)` y luego `y = doble(4) + 1`. ¿Qué ocurre?
Muestra 8.
doble(4) entrega None.
None + 1 no se puede.
= Error de tipo. Cambia `print` por `return`.
:::

Después de un `return`, la función termina. Las líneas de abajo no se ejecutan.

## Parámetros y argumentos
**Parámetro** es el nombre del hueco (`precio`); **argumento**, lo que metes (100). Importa el orden:

```py
def descuento(precio, porcentaje):
    return precio - precio * porcentaje / 100
print(descuento(200, 25))
print(descuento(25, 200))
---
150.0
-25.0
```

El segundo no da error… y es absurdo. Puedes escribir los nombres: `descuento(porcentaje=25, precio=200)`.

## Valor por omisión
```py
def saludo(nombre, lengua="es"):
    if lengua == "nah":
        return "Pialli, " + nombre
    return "Hola, " + nombre
print(saludo("Citlali"))
print(saludo("Citlali", "nah"))
---
Hola, Citlali
Pialli, Citlali
```

## Lo que pasa adentro se queda adentro
Una variable creada en la función desaparece al terminar. Es una ventaja: puedes usar `total` en diez funciones sin que se estorben.

## Bibliotecas: funciones de otros
```py
import math
print(math.sqrt(144))
print(math.ceil(130 / 24))
---
12.0
6
```

`ceil` redondea hacia arriba. Sirve para “¿cuántas cajas necesito?”.

## Combinar
::: Funciones dentro de funciones
? Con `con_iva` y `descuento`, ¿cuánto pagas por algo de $500 con 10 % de descuento y después el IVA?
descuento(500, 10) = 450.
con_iva(450) = 450 × 1.16 = 522.
= $522. ¿Y si primero va el IVA? 500 × 1.16 = 580; menos 10 %, 522. Da igual, porque ambas multiplican.
:::

## Cómo nombrarlas
Un verbo o un resultado claro: `area`, `es_par`, `calcula_iva`. Evita `f2` y `cosas`. Si el nombre necesita una “y” (`lee_y_suma_y_guarda`), son tres funciones.

## Prueba tu función
Tres casos: uno normal, uno en el borde y uno raro. Para `es_par`: 8, 0 y −3.

## Caja de herramientas
Escriban entre todos una biblioteca del grupo: cada equipo aporta **dos** funciones útiles (convertir pesos a otra moneda, promedio, área de un terreno) con su descripción y tres pruebas. Intercambien y usen una función ajena **sin leer cómo está hecha**. ¿Alcanzó con la descripción?
