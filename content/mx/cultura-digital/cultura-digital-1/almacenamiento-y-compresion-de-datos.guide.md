## “Almacenamiento lleno”
Justo cuando sale la quinceañera a bailar. ¿Qué ocupa tanto? Casi nunca son los mensajes: son los videos.

!graph 50 150 1_página:0 1_foto:3 1_canción:4 1_min_video:130 | Tamaño aproximado en MB. Una página de texto ocupa tan poco que la barra no se ve.

Mil páginas de texto caben en el espacio de una sola foto.

## Del foco al video
Un **bit** es un sí o un no. Ocho bits hacen un **byte**, que alcanza para una letra. De ahí se sube de mil en mil.

!bits 01001101 | La letra M: 64 + 8 + 4 + 1 = 77.

::: ¿Cuántas fotos caben?
? Quedan 6 GB libres y cada foto pesa 4 MB.
6 GB = 6 000 MB.
6 000 ÷ 4 = 1 500.
= 1 500 fotos.
:::

::: Bits y bytes no son lo mismo
? Tu contrato dice 40 Mbit/s. ¿Cuánto tarda en bajar un archivo de 200 MB?
200 MB × 8 = 1 600 Mbit.
1 600 ÷ 40 = 40 s.
= 40 segundos, no 5. La velocidad va en **bits**; el tamaño, en **bytes**.
:::

## Cómo se comprime sin perder nada
Se aprovecha lo que se repite. Observa este renglón de un bordado de punto de cruz:

!pixel 11110000 00011000 11111111 | Tres renglones. ¿Cuál se comprime mejor?

Se cuenta: `4N 4B`, `3B 2N 3B`, `8N`. El tercero pasó de 8 datos a uno.

```py
def comprime(s):
    r, n = "", 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            n = n + 1
        else:
            r = r + str(n) + s[i - 1]
            n = 1
    return r
print(comprime("NNNNBBBB"))
print(comprime("NBNBNBNB"))
---
4N4B
1N1B1N1B1N1B1N1B
```

El segundo quedó **más grande**. Sin repeticiones, este método no ayuda.

## Perder a propósito
JPEG y MP3 quitan detalles que casi no notamos. Son ideales para compartir. Pero si guardas un JPEG una y otra vez, se degrada, como fotocopia de fotocopia.

| Archivo | Formato que conviene |
| radiografía | sin pérdida |
| logotipo | PNG |
| foto para el chat | JPEG |
| contrato | PDF, ZIP |

## Metadatos: lo que la foto dice de más
!pic mxd-archivo | Las coordenadas pueden revelar dónde vives.

Muchas redes los borran al publicar; el correo, no. Desactiva la ubicación de la cámara o quítalos antes de enviar.

## Precisiones
- “Cambié .png por .jpg y ya pesa menos.” Solo cambiaste la etiqueta; hay que exportarla.
- “Comprimir dos veces reduce el doble.” La segunda vez ya no hay repeticiones.
- “En la nube no ocupa espacio.” Ocupa el disco de otra persona.

## Dieta de archivos
Abre la sección de almacenamiento de tu celular. Anota las tres categorías más pesadas. Sin borrar recuerdos, libera el **10 %**: duplicados, capturas viejas, videos del grupo. Calcula cuántos MB ganaste y a cuántos minutos de video equivalen. Antes de borrar, respalda lo que importe en dos lugares.
