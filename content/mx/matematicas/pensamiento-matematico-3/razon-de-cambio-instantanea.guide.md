## Newton y el café
Un café a 85 °C en un cuarto a 25 °C. ¿Se enfría igual de rápido al principio y al final? Mídelo: los primeros minutos pierde grados a toda velocidad; después, casi nada. Newton propuso: **la rapidez de enfriamiento es proporcional a la diferencia con el ambiente**.

| Minuto | 0 | 5 | 10 | 20 | 40 |
| °C | 85 | 71 | 60 | 46 | 32 |

Entre 0 y 5: −2.8 °C/min. Entre 20 y 40: −0.7 °C/min. La derivada es negativa y se acerca a 0.

¿Leche fría ahora o al final? Si quieres que se conserve caliente, ponla **ahora**: baja la diferencia y el café perderá calor más despacio.

## Agua que sube en recipientes distintos
La llave echa lo mismo cada segundo. ¿El nivel sube parejo?

!draw 330 140 ; p L 25,20 85,20 85,110 25,110 ; p L 125,20 205,20 175,110 155,110 ; p L 262,20 282,20 312,110 232,110 ; t 55 132 "parejo" 13 K ; t 165 132 "se frena" 13 K ; t 272 132 "se acelera" 13 K | Donde es ancho, el nivel sube despacio

Rapidez del nivel = caudal ÷ área de la superficie. Un vaso cónico angosto abajo sube rápido al inicio.

## Posición, velocidad, aceleración
s(t) = −5t² + 30t + 2, un cohete de agua (metros, segundos, g ≈ 10).
- v(t) = −10t + 30. v(0) = 30 m/s.
- a(t) = −10 m/s².
- Altura máxima: v = 0 → t = 3; s(3) = −45 + 90 + 2 = 47 m.
- A los 4 s: v = −10. El signo indica que baja.

En la cima la velocidad es 0, pero la **aceleración no**: por eso no se queda flotando.

## ¿Acelera o frena?
Mira los signos de v y a: iguales, gana rapidez; distintos, frena. Un auto en reversa con v = −3 y a = −1 va cada vez más rápido… hacia atrás.

::: Costo marginal
? C(q) = 0.02q² + 12q + 900. ¿Costo de la pieza 101?
C′(q) = 0.04q + 12; C′(100) = 16.
Exacto: C(101) − C(100) = 2 316.02 − 2 300 = 16.02.
= Unos $16. La derivada casi acierta sin calcular dos totales
:::

Mientras el ingreso por una pieza más supere al costo marginal, conviene producirla.

## Razones relacionadas
Un globo esférico recibe 100 cm³ de aire por segundo. ¿Qué tan rápido crece el radio cuando r = 5? V = {4/3}πr³. Con la cadena: V′ = 4πr² · r′. Entonces r′ = 100 ÷ (4π × 25) ≈ 0.32 cm/s. Cuando r = 10, solo 0.08. El mismo aire, repartido en más superficie.

## Unidades: tu mejor revisor
| f | x | f′ |
| litros | min | L/min |
| pesos | piezas | pesos por pieza |
| m/s | s | m/s² |

Si las unidades no concuerdan con la pregunta, derivaste lo que no era.

## Alto no quiere decir rápido
Una ciudad con muchos habitantes puede estar creciendo lento; un pueblo chico, a gran ritmo. “Mucho” habla de f; “rápido”, de f′. Las noticias los mezclan.

## Curva de enfriamiento propia
Con un termómetro de cocina y supervisión, midan agua caliente cada dos minutos durante media hora, y la temperatura del cuarto. Grafiquen. Calculen la rapidez promedio en cada tramo y grafíquenla contra la diferencia de temperatura con el ambiente. ¿Sale casi una recta por el origen? Si es así, comprobaron la ley de Newton. Repitan con una taza tapada: ¿qué cambió en la pendiente?
