## Una brújula al lado de un cable
Copenhague, 1820. Hans Christian Ørsted da clase. Conecta una pila y la brújula de la mesa gira. Hasta ese día, electricidad y magnetismo eran dos asignaturas. Once años después, Faraday hizo la pregunta contraria: si la corriente crea imán, ¿puede un **imán** crear corriente? Tardó en descubrir el detalle: tiene que **moverse**.

## Fuerza de Lorentz
**F** = q·(**v** × **B**). Módulo: q·v·B·sen α.

- Perpendicular a v y a B: **no hace trabajo**, no cambia la rapidez.
- Carga quieta: fuerza cero.
- v paralela a B: cero.

**Regla de la mano derecha**: dedos según v, los doblas hacia B, el pulgar marca F. Para cargas **negativas**, al revés.

::: Un protón en un ciclotrón
? Un protón entra a 2·10⁶ m/s perpendicular a B = 0,5 T. Halla el radio y el periodo. (m = 1,67·10^−27 kg)
q·v·B = m·v² : R → R = m·v : (q·B)
R = 1,67·10^−27 · 2·10⁶ : (1,6·10^−19 · 0,5) ≈ 0,0418 m
T = 2π·m : (q·B) ≈ 1,31·10^−7 s
= 4,2 cm y 0,13 µs. El periodo **no depende de la velocidad**: en eso se basa el ciclotrón.
:::

Si entra inclinada, la componente paralela no cambia: **hélice**. Así bajan las partículas del Sol por las líneas del campo terrestre hasta los polos: auroras. En mayo de 2024 se vieron desde Extremadura y Canarias.

**Selector de velocidades**: con E y B cruzados, solo pasa recto quien cumple v = E : B.

## Corrientes
Sobre un hilo: F = I·L·B·sen α. Sobre una espira, un **par** que la hace girar: el motor.

!pic es-motor | El conmutador cambia el sentido cada media vuelta para que no se pare.

| Fuente | B |
| hilo recto | μ₀·I : (2π·r) |
| centro de una espira | μ₀·I : (2R) |
| dentro de un solenoide | μ₀·N·I : L |

μ₀ = 4π·10^−7. Dos hilos con corrientes del **mismo** sentido se atraen; de sentido contrario, se repelen. Al revés que las cargas.

::: Campo nulo entre dos hilos
? Dos hilos paralelos, a 10 cm, llevan 4 A y 6 A en el mismo sentido. ¿Dónde se anula B?
Entre ellos los campos son opuestos.
4 : x = 6 : (10 − x)
40 − 4x = 6x
= x = 4 cm del de 4 A. Con sentidos contrarios, el punto estaría **fuera**.
:::

## Una diferencia de fondo
Las líneas de **B** son cerradas: no hay monopolos. Si partes un imán, tienes dos imanes. El campo eléctrico es conservativo; el magnético, no.

## Flujo e inducción
Φ = B·S·cos α (webers). ε = −N·ΔΦ : Δt.

Hay corriente si cambia **cualquiera**: B, S o el ángulo. Mucho flujo constante: nada.

**Lenz**, en tres pasos: 1) ¿hacia dónde va Φ y crece o decrece? 2) la espira crea un campo que **se opone al cambio**; 3) mano derecha.

::: Espira que se frena
? El flujo por 200 espiras pasa de 0,006 Wb a 0 en 0,02 s. ¿Qué fem aparece?
ΔΦ = −0,006
ε = 200 · 0,006 : 0,02 = 60
= 60 V, en el sentido que intenta mantener el flujo.
:::

Deja caer un imán por un tubo de cobre: baja despacio, sin tocar. Sus propias corrientes lo frenan. Así frenan algunas atracciones de caída libre: sin contacto y sin electricidad.

## Alterna
Una bobina que gira: Φ = N·B·S·cos ωt; ε = N·B·S·ω·sen ωt. Cuando el flujo es máximo, la fem es **cero**.

!fn 0 0.04 -1.2 1.2 0.01 0.4 cos(314.16*x) sin(314.16*x) | Horizontal: segundos (50 Hz). Verde, flujo; naranja, fem. Van desfasados un cuarto de vuelta.

En los enchufes, 230 V es el valor **eficaz**; el máximo es 230·√2 ≈ 325 V.

## Transformador
!pic es-trafo | Solo funciona con corriente alterna: necesita flujo variable.

V₁ : V₂ = N₁ : N₂ = I₂ : I₁. Subir el voltaje baja la intensidad, y las pérdidas dependen de I². A 400 kV se pierde muy poco: por eso cruzan España esas torres.

## No confundas
- «Un campo magnético acelera la carga y le da energía». Cambia la **dirección**.
- «Lenz se opone al flujo». Se opone al **cambio** de flujo.
- Medir el ángulo desde el plano de la espira en vez de desde su **normal**.
- Olvidar N.

## Linterna sin pilas
Enrolla 300 vueltas de hilo de cobre esmaltado en un tubo de plástico, conecta un led y mete un imán de neodimio dentro. Agita. Se enciende a destellos: explica por qué parpadea y por qué dos ledes en antiparalelo brillan alternados. (Los imanes de neodimio, lejos de niños pequeños y de marcapasos.)
