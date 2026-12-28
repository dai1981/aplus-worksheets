## Dos colectivos
La línea A tarda 30 minutos en promedio y la B también. ¿Da lo mismo? Datos de 5 viajes:

- A: 28, 30, 31, 29, 32
- B: 15, 45, 22, 50, 18

Si tenés que rendir un examen a las 8, tomás la A. Lo que diferencia a las dos es la **dispersión**.

## El desvío estándar, construido
Queremos saber cuánto se alejan los datos de la media, en promedio. Sumar las diferencias da siempre 0: las negativas compensan a las positivas. Por eso se elevan al cuadrado.

::: Línea A
? Media 30.
Diferencias: −2, 0, 1, −1, 2
Cuadrados: 4, 0, 1, 1, 4. Suma: 10
Varianza: 10 : 5 = 2
Desvío: √2
= σ ≈ 1,41 min
:::

En la B, σ ≈ 14,6 minutos. Diez veces más irregular. La raíz final devuelve la unidad original: minutos, no minutos al cuadrado. Olvidarla es el descuido más común. <!--wrong-->

## Caja y bigotes
Datos ordenados: 3, 5, 6, 8, 9, 11, 14, 20, 21.

| Medida | Valor |
| mínimo | 3 |
| Q₁ | 5,5 |
| mediana | 9 |
| Q₃ | 17 |
| máximo | 21 |

!draw 320 110 ; - 40,85 295,85 K 2 ; - 49,45 72,45 K 3 ; r 72 25 134 40 L ; - 113,25 113,65 R 4 ; - 206,45 252,45 K 3 ; - 49,35 49,55 K 3 ; - 252,35 252,55 K 3 ; t 49 103 "3" 13 K ; t 72 103 "5,5" 13 K ; t 113 103 "9" 13 K ; t 206 103 "17" 13 K ; t 252 103 "21" 13 K | La caja guarda la mitad central de los datos

Una caja con la mediana corrida hacia la izquierda y un brazo derecho largo: hay valores altos que se alejan. Cada tramo tiene **la misma cantidad** de datos, un cuarto, aunque se vean de distinto largo.

## Valores atípicos
Una regla usual: es atípico el que está a más de 1,5 veces el rango intercuartílico de la caja. Aquí Q₃ − Q₁ = 11,5; límite superior 17 + 17,25 = 34,25. El 21 no lo es. Un atípico puede ser un error de carga o el dato más interesante: no se borra sin investigar.

## Comparar cosas de distinta escala
Elefantes: media 5000 kg, σ 400. Ratones: media 20 g, σ 4. ¿Cuáles varían más? *Coeficiente de variación:* 400 : 5000 = 8 % y 4 : 20 = 20 %. Los ratones, en términos relativos.

## Sumar o multiplicar a todos
Si a todos les suben 1 punto, la media sube 1 y σ no cambia. Si las notas se multiplican por 1,1, las dos se multiplican por 1,1.

## Un cuidado con las calculadoras
Hay dos teclas: σ (divide por N) y s (divide por N − 1). La segunda se usa cuando los datos son una muestra y se quiere estimar la población. Averiguá cuál usa tu planilla.

## Reflejos
Una persona sostiene una regla de 30 cm por arriba y la suelta sin avisar. La otra la atrapa entre los dedos. Anotá los centímetros en 15 intentos con cada mano. Calculá media y desvío, y dibujá las dos cajas una arriba de la otra. ¿Cuál mano es más rápida? ¿Cuál es más *constante*? ¿Mejoraste con la práctica? Separá los primeros 5 intentos de los últimos 5.
