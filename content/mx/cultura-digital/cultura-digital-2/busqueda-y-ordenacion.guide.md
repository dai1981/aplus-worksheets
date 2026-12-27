## Adivina entre 1 y 100
“¿Es 50?” “Más.” “¿75?” “Menos.” En siete preguntas, a lo más, lo encuentras. Quien pregunta 1, 2, 3… puede necesitar cien. La diferencia es que cada pregunta tuya tira **la mitad** de las posibilidades.

## Dos maneras de buscar
| | Secuencial | Binaria |
| necesita orden | no | **sí** |
| 1 000 datos | hasta 1 000 | hasta 10 |
| 1 000 000 | hasta 1 000 000 | hasta 20 |

::: ¿Por qué 20?
? ¿Cuántas veces partes un millón a la mitad hasta quedarte con uno?
2¹⁰ = 1 024, casi mil.
2²⁰ es casi mil veces mil.
= Unas 20. En el padrón electoral, con cerca de 100 millones de nombres, bastarían 27.
:::

```py
def busca(lista, x):
    a, b, pasos = 0, len(lista) - 1, 0
    while a <= b:
        m = (a + b) // 2
        pasos = pasos + 1
        if lista[m] == x:
            return m, pasos
        if lista[m] < x:
            a = m + 1
        else:
            b = m - 1
    return -1, pasos
folios = [103, 118, 126, 140, 155, 171, 188, 190, 204]
print(busca(folios, 171))
print(busca(folios, 150))
---
(5, 3)
(-1, 4)
```

El −1 significa “no está”. Saberlo rápido también es útil.

## Tres maneras de ordenar la lotería
Tienes las cartas 7, 3, 9, 1.

**Selección**: busca la menor y llévala al principio.

!cells inicio: 7 3 9 1* / 1: 1* 3 9 7 / 2: 1* 3* 9 7 / 3: 1* 3* 7* 9* noidx | En verde, lo que ya no se mueve.

**Inserción**: como acomodas las cartas en la mano. Tomas la siguiente y la metes en su lugar.

**Burbuja**: comparas vecinas; si están al revés, las cambias.

::: Una pasada de burbuja
? ¿Cómo queda 7, 3, 9, 1 después de **una** pasada?
7 y 3: cambian → 3, 7, 9, 1.
7 y 9: bien.
9 y 1: cambian → 3, 7, 1, 9.
= 3, 7, 1, 9. El mayor ya llegó al final; los demás, quizá no.
:::

## ¿Cuánto trabajo?
!fn 0 10 0 50 1 10 x^2/2-x/2@1:10 x@0:10 | Comparaciones según el número de cartas: ordenar con burbuja (verde) y buscar una por una (naranja).

Si duplicas las cartas, ordenar así cuesta unas **cuatro** veces más. Por eso Python usa un método más listo cuando escribes `sorted(lista)`.

## ¿Vale la pena ordenar?
::: Decide
? Tienes 1 000 fichas revueltas. Solo buscarás una vez. ¿Ordenas primero?
Buscar una por una: a lo más, 1 000 comparaciones.
Ordenar con burbuja: cerca de 500 000.
= No. Ordena si vas a buscar **muchas** veces.
:::

## Descuidos
- Usar la binaria en una lista revuelta: puede decir “no está” y sí está.
- Olvidar `+ 1` en `a = m + 1`: el ciclo no termina.
- Ordenar textos: “10” queda antes que “9”, porque compara letra por letra. Las mayúsculas y los acentos también cambian el orden.

## Carrera con reloj
Impriman 32 nombres en tarjetas. Equipo A: revueltas. Equipo B: ordenadas. El docente dice un nombre y ambos cuentan **cuántas tarjetas voltean**, diez veces. Calculen el promedio. Luego midan cuánto tardó el equipo B en ordenar. ¿Después de cuántas búsquedas le convino?
