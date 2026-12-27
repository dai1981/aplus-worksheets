## El mismo signo, dos resultados

Escribe esto en Python y mira qué sale.

```py
print(28 + 1)
print("28" + "1")
---
29
281
```

El primer programa **suma números**. El segundo **pega textos**. El signo es el mismo; lo que cambia es el tipo de los datos. Por eso, antes de operar, hay que saber qué tenemos entre manos.

## Cuatro cajas para casi todo

| Tipo | En Python | Ejemplo real |
| número entero | int | alumnos de una clase |
| número real | float | altura en metros |
| texto | str | matrícula de un coche |
| valor lógico | bool | ¿hay examen hoy? |

Dos detalles que despistan:

- En Python el decimal se escribe con **punto**: 1.65. En clase de Matemáticas escribimos 1,65.
- Los valores lógicos se escriben con mayúscula inicial: True y False.

## ¿Un código postal es un número?

El de Barcelona centro es 08001. Si lo guardas como entero, el cero de delante desaparece y queda 8001, que no existe. Lo mismo ocurre con un teléfono o con el DNI, que además lleva letra.

La pregunta útil es: **¿voy a hacer cuentas con él?** Nadie suma dos códigos postales ni calcula la media de dos teléfonos. Aunque solo tengan cifras, son textos.

## Entrada, proceso, salida

Todo programa se puede dibujar con tres casillas.

!flow lo que recibe ; lo que hace ; lo que entrega | Antes de escribir código, rellena las tres.

Prueba con una báscula de frutería:

- **Entradas**: el peso y el precio por kilo.
- **Proceso**: multiplicar.
- **Salidas**: el importe y la etiqueta impresa.

El teclado, el micrófono o un lector de códigos son dispositivos de entrada. La pantalla, el altavoz o la impresora son de salida. ¿Y una pantalla táctil? Las dos cosas: muestra y recibe.

## input siempre da un texto

Aquí falla casi todo el mundo la primera semana.

```py
# input: 13
edad = int(input())
print("Tendrás", edad + 1)
---
Tendrás 14
```

Sin int, la variable edad valdría "13", con comillas, y Python se negaría a sumarle 1. Con int la convertimos. Para números con decimales se usa float.

::: La entrada del cine
? Un programa pide cuántas entradas quieres. Cada una cuesta 6,50 € y hay que mostrar el total. ¿Qué tipo tiene cada dato?
El número de entradas se cuenta de una en una: entero.
El precio lleva decimales: real.
El total también puede llevarlos: real.
= entradas: int · precio: float · total: float
:::

## Cuando dudes, pregúntale a Python

```py
print(type(7).__name__)
print(type(7.0).__name__)
print(type("7").__name__)
print(type(7 > 3).__name__)
---
int
float
str
bool
```

Fíjate en la última línea: una comparación también produce un dato, y ese dato es lógico.

## Investiga en casa

Elige una máquina: el microondas, el cajero, la lavadora, el torno del metro. Haz una lista con sus entradas y sus salidas, y escribe al lado de cada una su tipo. Cuando encuentres un dato de cada tipo, has terminado. Pista: el lógico suele estar escondido en una puerta abierta o cerrada.
