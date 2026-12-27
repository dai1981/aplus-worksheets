## Partir los datos en cuatro
Ordena. La mediana corta en dos mitades. La mediana de cada mitad son Q₁ y Q₃.

::: 2, 3, 5, 6, 8, 9, 12, 15, 20
? Nueve datos.
Mediana: el quinto, 8
Mitad baja: 2, 3, 5, 6 → Q₁ = 4
Mitad alta: 9, 12, 15, 20 → Q₃ = 13,5
= Rango intercuartílico: 9,5
:::

Según el libro o el programa, los cuartiles se calculan con reglas algo distintas. No te asustes si una hoja de cálculo da 5 y 12. Lo importante es usar **siempre la misma**.

## La caja y los bigotes
!draw 340 120 ; - 40,60 75,60 K 3 ; - 40,45 40,75 K 3 ; r 75 35 135 50 #cfe3f5 ; - 130,35 130,85 R 4 ; - 210,60 310,60 K 3 ; - 310,45 310,75 K 3 ; t 40 102 "2" 15 K ; t 75 102 "4" 15 K ; t 130 102 "8" 15 R ; t 210 102 "13,5" 15 K ; t 310 102 "20" 15 K | En cada uno de los cuatro tramos está el 25 % de los datos.

Un tramo largo **no** tiene más datos: los tiene más separados. Es la confusión número uno.

Dos cajas, una encima de otra, son la mejor manera de comparar dos grupos.

## Desviación típica: la distancia «normal»
Puntos de dos equipos escolares en cuatro partidos:

| Equipo | Puntos | Media | σ |
| Regular | 48, 50, 50, 52 | 50 | 1,4 |
| Loco | 20, 45, 55, 80 | 50 | 21,5 |

σ dice cuánto se separan los datos de la media. Se elevan al cuadrado las diferencias para que las negativas no anulen a las positivas; al final, la raíz devuelve las **unidades** originales.

Un atajo para calcular: varianza = media de los cuadrados menos cuadrado de la media.

## ¿Quién destaca más?
Marta saca un 8 en una clase de media 6 y σ = 1. Hugo, un 9 en una de media 8 y σ = 2. Marta está a **2** desviaciones; Hugo, a media. En su grupo, destaca más Marta.

## Coeficiente de variación
Los elefantes pesan 5000 kg con σ = 500; los gatos, 4 kg con σ = 1. ¿Quién varía más? CV: 500 : 5000 = 10 % y 1 : 4 = **25 %**. Los gatos. σ sola no sirve para comparar magnitudes distintas.

## Lo que cambia y lo que no
Si sumas 1 punto a todas las notas, la media sube 1 y σ **no cambia**: todos se mueven juntos. Si multiplicas todas por 2, las dos se doblan.

## Datos raros
Un dato muy alejado (más de una vez y media el rango intercuartílico por encima de Q₃ o por debajo de Q₁) se marca aparte. ¿Se borra? Primero **investiga**: puede ser un error al teclear… o lo más interesante de todo el estudio.

## Tu pulso
Mide el pulso de la clase en reposo y después de un minuto saltando. Haz los dos diagramas de caja en la misma escala. Compara medianas, rangos intercuartílicos y coeficientes de variación. Escribe tres frases de conclusión que alguien que no sepa estadística pueda entender.
