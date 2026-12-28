## «Almacenamiento lleno» en pleno recital
Estás filmando tu tema favorito y el celular dice basta. ¿Qué borrar? Ayuda saber cuánto ocupa cada cosa, y la diferencia es enorme.

!graph 200 1200 1_hora_de_música:60 100_fotos:400 1_hora_de_video:1200 | Tamaño aproximado en MB. La música casi no se ve al lado del video.

## La escalera del tamaño
| Unidad | Equivale a | Más o menos |
| 1 byte | 8 bits | una letra |
| 1 kB | 1000 bytes | un párrafo largo |
| 1 MB | 1000 kB | un minuto de música |
| 1 GB | 1000 MB | una hora de video |

La **ñ** y las vocales con tilde ocupan 2 bytes en UTF-8, y muchos caracteres orientales, 3. Compará:

```py
print(len("nandu"), len("nandu".encode()))
print(len("ñandú"), len("ñandú".encode()))
---
5 5
5 7
```

::: ¿Cuántas fotos entran?
? Te quedan 6 GB y cada foto ocupa 4 MB.
6 GB = 6000 MB.
6000 : 4 = 1500.
= 1500 fotos. En video de 150 MB por minuto, esos 6 GB son apenas 40 minutos.
:::

La trampa de los proveedores: la velocidad se vende en megabits y los archivos se miden en megabytes. 100 Mbit/s son 12,5 MB por segundo. Se divide por 8.

## Una letra hecha de ceros y unos
!bits 01001101 | 64 + 8 + 4 + 1 = 77: el código de la letra M.

Con 8 bits hay 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 = 256 combinaciones. Cada bit que se agrega **duplica** las posibilidades.

## Una imagen es una planilla de números
!pixel 00100 01110 11111 01010 | Blanco es 0, negro es 1. Son 4 filas de 5: 20 bits.

Comprimida por tramos, la tercera fila es **5N**. La cuarta es 1B1N1B1N1B: ¡más larga que el original! Contar tramos sirve cuando hay **mucho igual seguido**, como un cielo o una hoja escaneada.

## Con pérdida o sin pérdida
| | Sin pérdida | Con pérdida |
| al descomprimir | idéntico | parecido |
| ejemplos | ZIP, PNG | JPEG, MP3 |
| para | textos, planillas, logos | fotos, música, video |

Cada vez que una foto se reenvía por mensajería puede comprimirse de nuevo. Los memes viejos se ven lavados por eso. Para guardar una foto importante, mandala como **documento**.

## Lo que el archivo cuenta sin que preguntes
!pic ard-archivo | El lugar viaja adentro de la foto. Muchas redes lo borran; un correo, no.

Antes de publicar algo que vendés, fijate si la foto lleva la ubicación de tu casa.

Y cambiar el nombre de `foto.png` a `foto.jpg` **no convierte** nada: es cambiarle la etiqueta al frasco.

## Tres copias, dos lugares, una lejos
Un pendrive se pierde, un disco se rompe, una cuenta se bloquea. La regla **3-2-1**: tres copias, en dos soportes distintos y una fuera de casa.

## Censo de tu memoria
Entrá en los ajustes de tu celular y anotá cuánto ocupan fotos, videos, aplicaciones y mensajes. Hacé un gráfico de barras. Elegí **una** medida que libere más de 1 GB y explicá con números por qué esa y no otra.
