## «Memoria llena»

El móvil avisa y toca borrar. ¿Qué ocupa más: mil mensajes o un minuto de vídeo? Para contestar hace falta saber en qué se mide la información.

Lo más pequeño es el **bit**: un 0 o un 1. Con uno solo apenas se puede decir sí o no. Ocho juntos forman un **byte**, suficiente para una letra sin tilde.

!bits 01001101 | 64 + 8 + 4 + 1 = 77, el código de la letra M en la tabla ASCII.

## La escalera de los tamaños

| Unidad | Equivale a | Más o menos |
| 1 kB | 1000 bytes | un mensaje largo |
| 1 MB | 1000 kB | un minuto de música |
| 1 GB | 1000 MB | varios cientos de fotos |
| 1 TB | 1000 GB | cientos de películas |

Cada escalón es **mil veces** mayor. Quizá veas 1024 en algún programa: cuenta con potencias de 2 y esa unidad se llama en realidad kibibyte (KiB). Por eso un disco de «500 GB» aparece con un número menor en algunos ordenadores. No falta nada; se mide con otra regla.

::: ¿Cabe la excursión?
? Quedan 2 GB libres. Cada foto ocupa 4 MB y cada minuto de vídeo, 100 MB. Ya hay 5 minutos grabados. ¿Cuántas fotos caben?
2 GB son 2000 MB.
Los vídeos gastan 5 × 100 = 500 MB. Quedan 1500 MB.
1500 : 4 = 375
= 375 fotos
:::

## Comprimir sin perder nada

Una fila de píxeles de una bandera: RRRRRRRRYYYYRRRRRRRR (la Y viene de *yellow*, amarillo). Son 20 letras. Contando los repetidos queda **8R4Y8R**, solo 6. Al deshacerlo recuperas la fila exacta.

!pixel RRRRRRRR RRRRRRRR YYYYYYYY YYYYYYYY YYYYYYYY YYYYYYYY RRRRRRRR RRRRRRRR | Muy fácil de comprimir: ocho filas de un solo color.

Prueba ahora con RYRYRYRY. El código sería 1R1Y1R1Y1R1Y1R1Y: ¡el doble de largo! Este método gana solo cuando hay **repeticiones seguidas**. ZIP y PNG usan ideas más listas, pero también devuelven el original intacto.

## Comprimir tirando algo

JPEG y MP3 borran detalles que casi no notamos: matices de color muy parecidos, sonidos tapados por otros más fuertes. El archivo encoge muchísimo, pero lo borrado **no vuelve**.

- Un contrato, un programa, una partitura: sin pérdida.
- Fotos de vacaciones, música para el autobús: con pérdida está bien.
- Un dibujo con letras pequeñas: mejor PNG. En JPEG los bordes salen sucios.

Guardar una foto en JPEG veinte veces seguidas la estropea un poco cada vez. Conserva siempre el original.

## La extensión no es el archivo

Cambiar el nombre de *cancion.mp3* a *cancion.png* no la convierte en un dibujo. La extensión solo le dice al sistema con qué programa abrirlo. Para convertir de verdad hay que exportar.

Y cuidado con lo que no se ve: los **metadatos** de una foto pueden incluir la hora, el modelo del móvil y el lugar exacto. Antes de enviarla a un desconocido, quita la ubicación.

## Mini laboratorio

Haz una foto a una pared lisa y otra a un árbol con hojas, con el mismo móvil. Mira el tamaño de los dos archivos. ¿Cuál pesa menos? Explícalo con la palabra «repeticiones». Después comprime en ZIP un texto largo y una foto JPEG, y compara cuánto baja cada uno. Uno de los dos casi no se mueve: ya venía comprimido de fábrica.
