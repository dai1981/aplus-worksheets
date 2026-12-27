## Una cola en el cine

Estás en una cola larguísima y quieres saber qué puesto ocupas. No ves el principio. Preguntas al de delante: «¿Qué número eres?». Él tampoco lo sabe y pregunta al siguiente. La pregunta avanza hasta la primera persona, que contesta: «el 1». Entonces la respuesta vuelve hacia atrás, y cada uno **suma uno**.

Eso es la recursividad: un problema se resuelve preguntando por el mismo problema, un poco más pequeño.

## Las dos partes que no pueden faltar

```py
def puesto(delante):
    if delante == 0:
        return 1
    return 1 + puesto(delante - 1)

print(puesto(7))
---
8
```

- **Caso base**: la primera persona. Contesta sin preguntar a nadie.
- **Paso recursivo**: todos los demás. Preguntan por alguien que está más cerca de la taquilla.

Si nadie pudiera contestar directamente, la pregunta no acabaría nunca. Python corta por lo sano y muestra RecursionError.

## Bajar y volver

Las cuentas no se hacen al bajar, sino **al volver**. Mira f(4) para el factorial:

!cells f(4) / f(3) / f(2) / f(1) / f(0) noidx | Cada llamada queda esperando a la de debajo, como platos apilados.

f(0) devuelve 1. Con eso, f(1) devuelve 1; f(2), 2; f(3), 6; y f(4), 24. Los platos se quitan en orden contrario a como se pusieron. Es una **pila**, y por eso el error de no terminar se llama desbordamiento de pila.

## Cómo diseñar una sin marearse

Un consejo que cambia todo: **no sigas todas las llamadas con la cabeza**. Hazte tres preguntas.

1. ¿Cuál es el caso tan fácil que no necesita ayuda?
2. Si alguien me regalara la solución del caso un poco menor, ¿qué haría yo con ella?
3. ¿Cada llamada se acerca al caso fácil?

::: Sumar las cifras
? Diseña una función que sume las cifras de un número: para 583 debe dar 16.
Caso fácil: un número de una cifra es su propia suma.
Regalo: supongo que ya sé sumar las cifras de 58, que dan 13.
A ese 13 le añado la última cifra: 13 + 3 = 16.
La última cifra es n % 10 y el resto, n // 10.
= return n % 10 + suma(n // 10), con caso base n < 10
:::

```py
def suma(n):
    if n < 10:
        return n
    return n % 10 + suma(n // 10)

print(suma(583), suma(9071))
---
16 17
```

## ¿Mejor que un bucle?

Para el factorial, no: un for hace lo mismo y gasta menos memoria. La recursividad brilla cuando el problema **se ramifica**. ¿Cuántos archivos hay en una carpeta con subcarpetas que tienen subcarpetas? Con bucles habría que saber cuántos niveles hay. Con recursividad da igual:

```py
carpeta = ["a.txt", ["b.png", "c.png"],
           ["d.py", ["e.py"]]]

def contar(c):
    n = 0
    for x in c:
        if type(x) == list:
            n = n + contar(x)
        else:
            n = n + 1
    return n

print(contar(carpeta))
---
5
```

Los archivos se cuentan; las subcarpetas se delegan.

## Cuidado con repetir trabajo

La sucesión de Fibonacci, 1, 1, 2, 3, 5, 8…, suma los dos anteriores. Escrita con dos llamadas recursivas, para calcular el quinto término se calcula el tercero dos veces; para el trigésimo, algunos valores se repiten cientos de miles de veces. Se arregla guardando en un diccionario lo que ya se ha calculado.

## Dibuja con recursividad

En papel cuadriculado, dibuja una rama vertical de 8 cuadros. En la punta salen dos ramas de 4; en cada punta, dos de 2; y después, dos de 1. Has seguido un caso base (longitud menor que 1) y un paso recursivo (dibujar dos veces lo mismo, a la mitad). Cuenta las ramas de cada nivel y predice cuántas habría con dos niveles más. Las coliflores romanesco, los helechos y los pulmones crecen con reglas parecidas.
