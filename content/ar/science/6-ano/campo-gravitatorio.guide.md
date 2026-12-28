## SAOCOM: caerse sin parar
Los dos satélites argentinos **SAOCOM** miden la humedad del suelo con radar desde 620 km. Van a 7,5 km/s y dan casi 15 vueltas por día. ¿Qué motor los mantiene arriba? Ninguno. **Se están cayendo** todo el tiempo, pero avanzan tan rápido que la Tierra se curva debajo de ellos.

## Fuerza, campo, energía, potencial
| Magnitud | Fórmula | Tipo | Baja con |
| fuerza F | G · M · m : r² | vector | r² |
| campo g | G · M : r² | vector | r² |
| energía Ep | −G · M · m : r | escalar | r |
| potencial V | −G · M : r | escalar | r |

Las dos primeras tienen **r²**; las otras dos, **r**. F y Ep dependen de la masa m que ponés ahí; g y V, no: son propiedades del lugar. Con esa grilla no hay que memorizar cuatro fórmulas.

r se mide desde el **centro** del planeta: r = R + h. Olvidar R es el error estrella.

::: g en la órbita del SAOCOM
? R = 6370 km, h = 620 km, g en superficie 9,8. ¿Cuánto vale allá?
r : R = 6990 : 6370 ≈ 1,097.
g = 9,8 : 1,097².
= 8,1 m/s², el 83 %. No «hay gravedad cero»: hay caída libre.
:::

!fn 1 6 0 10 1 2 9.8/x^2@1:6 .A,2,2.45 .B,3,1.09 | Horizontal: distancia al centro, en radios terrestres. Vertical: g en m/s².

## Por qué la energía es negativa
El cero se pone en el infinito. Acercarse es **bajar** del cero: negativo. Energía total negativa: atrapado. Cero o positiva: se escapa.

En órbita circular: Ec = G · M · m : (2r), y Em = −G · M · m : (2r). Curiosidad: un satélite frenado por el aire **baja y va más rápido**.

mgh es una aproximación para alturas chicas frente a R. Para un satélite, no sirve.

## Orbitar
La gravedad **es** la centrípeta: G · M · m : r² = m · v² : r → v = √(G · M : r). No depende de m.

::: Verificar el SAOCOM
? G · M de la Tierra = 3,99 · 10¹⁴. r = 6,99 · 10⁶ m.
v² = 3,99 · 10¹⁴ : 6,99 · 10⁶ ≈ 5,71 · 10⁷.
v ≈ 7560 m/s.
T = 2π · r : v ≈ 5810 s.
= 7,56 km/s y unos 97 minutos por vuelta.
:::

## Kepler
1. Órbitas **elípticas** con el Sol en un foco.
2. Áreas iguales en tiempos iguales: más cerca, más rápido. En julio la Tierra está más **lejos** del Sol; las estaciones no son por la distancia.
3. T² : r³ es constante para todo lo que gira alrededor del **mismo** cuerpo.

::: Pesar el Sol desde la cocina
? La Tierra: r = 1,5 · 10¹¹ m, T = 3,16 · 10⁷ s. ¿Masa del Sol?
M = 4π² · r³ : (G · T²).
Numerador: 39,5 · 3,375 · 10³³. Denominador: 6,67 · 10⁻¹¹ · 9,99 · 10¹⁴.
= 2 · 10³⁰ kg.
:::

## Líneas y superficies
Las líneas de campo apuntan hacia la masa y nunca se cruzan. Las **equipotenciales** son perpendiculares: moverse por ellas no cuesta trabajo. Un mapa de **curvas de nivel** del Aconcagua es un mapa de equipotenciales.

Dentro de un planeta homogéneo, g baja linealmente hasta cero en el centro.

## Mareas
La Luna tira más del lado cercano que del lejano: se forman dos bultos, y hay dos pleamares por día. En **Río Gallegos** y en San Julián la diferencia supera los 9 metros por la forma de la costa.

## Más allá de Newton
Mercurio se corre 43 segundos de arco por siglo más de lo previsto. Einstein lo explicó: la masa **curva** el espacio-tiempo. El GPS del celular corrige 38 microsegundos por día; sin eso erraría kilómetros.

Las estrellas de los bordes de las galaxias giran demasiado rápido para la materia que se ve: esa es la pista de la **materia oscura**.

## Tres para pensar
1. Si la Tierra se encogiera a la mitad sin cambiar de masa, ¿cuánto pesarías? (Cuatro veces.)
2. ¿Y la Luna, cambiaría su órbita? (No.)
3. ¿Dónde se anula el campo entre la Tierra y la Luna? (Más cerca de la Luna.)

## Medir g con un péndulo
Un hilo de 1 m y una tuerca. T = 2π · √(L : g). Cronometrá 20 oscilaciones chicas, tres veces. Despejá g. ¿Por qué 20 y no una? ¿Cambia si ponés dos tuercas?
