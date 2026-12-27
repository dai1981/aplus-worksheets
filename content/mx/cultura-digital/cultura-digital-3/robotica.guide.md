## Seis brazos y una pelota
Equipos de bachillerato de Sonora, Coahuila o Puebla construyen cada año robots de más de 50 kg para torneos internacionales. Ninguno empezó por el robot grande. Empezaron por un LED que parpadea.

## Percibir, decidir, actuar
| Tú | Robot |
| ojos, piel | sensores |
| cerebro | controlador |
| músculos | actuadores |

!pic mxd-robot | ¿Cuáles perciben y cuáles actúan?

El ciclo no termina: mide, decide, actúa, **vuelve a medir**. Muchas veces por segundo.

## La placa
Las entradas digitales contestan sí o no: ¿está oprimido el botón? Las **analógicas** dan una escala, en muchas placas de 0 a 1 023.

::: De número a voltaje
? Una placa de 5 V lee 614 en una entrada de 0 a 1 023. ¿Cuántos volts son?
614 ÷ 1 023 ≈ 0.60.
0.60 × 5 = 3.
= Unos 3 V.
:::

## Medir con eco
Un sensor de ultrasonido grita y espera el eco, como los murciélagos.

::: ¿A qué distancia está la pared?
? El eco tarda 0.002 s. El sonido viaja a 340 m/s.
Camino total: 340 × 0.002 = 0.68 m.
Fue y regresó: 0.68 ÷ 2 = 0.34 m.
= 34 cm. Olvidar el “÷ 2” es el error clásico.
:::

## Un esquivador de obstáculos
```py
lecturas = [80, 45, 18, 60]
for cm in lecturas:
    if cm < 20:
        print(cm, "girar")
    elif cm < 50:
        print(cm, "despacio")
    else:
        print(cm, "avanzar")
---
80 avanzar
45 despacio
18 girar
60 avanzar
```

!robot 6 4 1,4,U F3 TR F3 TR F1 goal=4,2 wall=2,3 | Con giros: arriba 3, derecha 3, abajo 1.

## Frenar a tiempo
::: ¿Choca?
? Va a 50 cm/s, detecta el muro a 20 cm y tarda 0.3 s en reaccionar y parar.
50 × 0.3 = 15 cm.
Quedan 20 − 15 = 5 cm.
= No choca, pero a 70 cm/s recorre 21 cm y sí. La velocidad máxima depende de la distancia de detección.
:::

## Un robot no es exacto
El mundo tiene llantas que patinan, pilas que bajan y pisos chuecos. “Avanza 2 segundos” no da siempre la misma distancia. Por eso conviene usar un sensor: **sigue hasta** ver la línea. Se llama lazo cerrado.

El termostato del refrigerador lo hace. Si el límite fuera uno solo, 4 °C, prendería y apagaría sin parar. Se usan **dos**: enciende a 6 y apaga a 3.

## Ciclo de un proyecto
!flow paper=problema ; bulb=prototipo ; magnet=probar ; key=ajustar | Empieza por la versión más fea que funcione.

Prueba cada pieza **por separado**: primero el sensor, luego el motor, al final juntos.

## Seguridad y ética
Desconecta antes de mover cables. Lentes al cortar. Y una pregunta que no es técnica: si un robot se equivoca y lastima, ¿quién responde?

## Errores frecuentes
- Invertir polos: LED apagado o placa dañada.
- Alimentar un motor desde un pin de la placa: pide más corriente de la que da.
- Copiar el programa y no poder explicar una línea.

## Robot humano
Uno es el robot, con los ojos vendados. Otro es el sensor: solo dice “cerca”, “lejos” o “línea”. Un tercero escribió **antes** las reglas en una tarjeta. Recorran una pista con tres obstáculos. ¿Qué regla faltó? Corrijan la tarjeta, no al robot.
