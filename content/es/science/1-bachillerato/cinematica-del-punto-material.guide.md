## Dos monedas y un solo golpe
Lanza una moneda en horizontal desde la mesa y, a la vez, deja caer otra. Suenan **a la vez**. La que avanza no tarda más. Galileo lo entendió hace cuatro siglos: el movimiento horizontal y el vertical **no se enteran** el uno del otro. Con esa idea se resuelven todos los tiros.

## Pensar con vectores
**r** = x·**i** + y·**j**. Derivando: velocidad; derivando otra vez: aceleración.

::: Derivar una trayectoria
? r(t) = 3t **i** + (4t − t²) **j** (m). Halla la velocidad y su módulo en t = 0, y la aceleración.
v = 3 **i** + (4 − 2t) **j**
En t = 0: v = (3, 4); módulo √(9 + 16) = 5 m/s
a = −2 **j**
= 5 m/s, y a = 2 m/s² hacia abajo, constante.
:::

La velocidad siempre es **tangente** a la trayectoria. La aceleración, no.

## Dos aceleraciones con oficios distintos
| | Tangencial | Normal |
| cambia | la rapidez | la dirección |
| vale | dv : dt | v² : R |
| es cero si | la rapidez es constante | la trayectoria es recta |

El módulo total es √(aₜ² + aₙ²). MRU: las dos cero. MCU: solo normal.

## Tiro oblicuo, organizado
| Eje x (MRU) | Eje y (MRUA) |
| x = v₀·cos α·t | y = y₀ + v₀·sen α·t − ½·g·t² |
| vₓ no cambia | v_y = v₀·sen α − g·t |

!fn 0 42 0 16 6 2 x*tan(1.0472)-9.8*x*x/(2*400*cos(1.0472)**2)@0:35.3 x*tan(0.7854)-9.8*x*x/(2*400*cos(0.7854)**2)@0:40.8 x*tan(0.5236)-9.8*x*x/(2*400*cos(0.5236)**2)@0:35.3 | Tres tiros a 20 m/s. Verde, 60°; naranja, 45°; azul, 30°. Los de 30° y 60° caen en el mismo punto.

Los ángulos **complementarios** dan el mismo alcance. El de 45° es el mayor... si se cae a la misma altura de la que se salió. Un lanzador de peso, que suelta a 2 m de altura, busca unos 40°.

::: ¿Pasa por encima de la valla?
? Se lanza un balón a 18 m/s con 40° desde el suelo. A 20 m hay una valla de 4 m. ¿La salva? (cos 40° = 0,766; sen 40° = 0,643)
vₓ = 13,8 m/s; tarda 20 : 13,8 ≈ 1,45 s
y = 18 · 0,643 · 1,45 − 4,9 · 1,45² ≈ 16,8 − 10,3
≈ 6,5 m
= Sí, con unos 2,5 m de sobra.
:::

Una sola variable enlaza los dos ejes: **el tiempo**. Si te atascas, búscalo.

En el punto más alto, v_y = 0, pero la velocidad **no** es cero: queda vₓ.

## Tiro horizontal
Es el oblicuo con α = 0. El tiempo solo depende de la **altura**: t = √(2h : g). Un avión de ayuda humanitaria que vuela a 180 m tiene que soltar la carga unos 6 s antes; a 50 m/s, 300 m antes del blanco.

## Movimiento circular
| Lineal | Angular | Relación |
| s | φ (rad) | s = φ·R |
| v | ω | v = ω·R |
| aₜ | α | aₜ = α·R |

**MCUA** copia las fórmulas del MRUA: ω = ω₀ + α·t; φ = φ₀ + ω₀·t + ½·α·t².

::: La lavadora
? Un tambor de 0,25 m de radio centrifuga a 1200 rpm. ¿Qué aceleración sufre la ropa?
ω = 1200 · 2π : 60 = 125,7 rad/s
aₙ = ω² · R = 15 800 · 0,25
≈ 3950 m/s²
= Unas 400 veces g.
:::

Pasa siempre las rpm a **rad/s**. Las fórmulas con R no funcionan en grados.

## Movimiento armónico
Un péndulo o un muelle: x = A · sen(ωt + φ₀). Pasa más rápido por el centro (ahí a = 0) y se para en los extremos (ahí a es máxima). La aceleración apunta siempre al centro: a = −ω²·x.

## Relatividad de Galileo
La velocidad depende del sistema. En una barca que va a 3 m/s hacia la otra orilla, con corriente de 4 m/s, la rapidez respecto a la tierra es 5 m/s. Pero el **tiempo** de cruzar solo depende de los 3. La corriente te lleva río abajo, no te retrasa.

## Averías frecuentes
- Sustituir v₀ entera en un solo eje, sin seno ni coseno.
- Poner g positiva con el eje hacia arriba.
- Calculadora en radianes cuando el ángulo está en grados.
- Dar «dos tiempos» sin decir cuál tiene sentido físico.

## Analiza un tiro libre
Graba un lanzamiento a canasta de perfil, con el móvil fijo. En *Tracker* (gratuito) marca el balón en cada fotograma. Ajusta una recta a x(t) y una parábola a y(t). ¿Cuánto te sale g? Si da 9 en vez de 9,8, revisa la escala: ¿has medido bien algo en el plano del balón?
