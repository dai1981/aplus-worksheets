## Kepler contra ocho minutos de arco
Kepler probó durante años con círculos. El mejor fallaba en 8 minutos de arco: la cuarta parte de la Luna llena. Cualquiera lo habría dado por bueno. Él se fió de los datos de Tycho y tiró su modelo a la basura. Salieron **elipses**. Setenta años después, Newton explicó por qué.

## Tres leyes, una causa
1. Elipse con el Sol en un foco.
2. Áreas iguales en tiempos iguales → **se conserva el momento angular**: L = m·r·v·sen α.
3. T² : r³ constante para todo lo que gira en torno al mismo cuerpo.

::: Demostrar la tercera (órbita circular)
? Deduce T² = 4π²·r³ : (G·M).
G·M·m : r² = m·v² : r → v² = G·M : r
v = 2π·r : T → 4π²·r² : T² = G·M : r
= T² = (4π² : G·M)·r³. La masa del que gira no aparece. Esta demostración cae casi cada año.
:::

En los ápsides: r_p·v_p = r_a·v_a. Más cerca, más rápido.

## Campo: el espacio alterado
**g** = −G·M : r² **u**ᵣ (N/kg o m/s²). Es un vector: se **suma por componentes**.

::: El punto donde nada tira
? ¿A qué distancia de la Tierra se anula el campo entre la Tierra y la Luna? (M_T = 81·M_L; d = 384 000 km)
81 : x² = 1 : (d − x)²
Raíz: 9 : x = 1 : (d − x)
9d − 9x = x → x = 0,9·d
= 345 600 km de la Tierra. Fuera de la línea que las une nunca se anula.
:::

El **potencial**, en cambio, es un número: V = −G·M : r. Se suma sin vectores. Donde el campo es cero, el potencial **no** lo es.

## Dentro de la Tierra
!fn 0 4 0 12 1 2 9.8*x@0:1 9.8/(x*x)@1:4 | g frente a r (en radios terrestres), con densidad uniforme. Crece hasta la superficie y después cae como 1 : r².

En el centro, g = 0: todo tira por igual en todas direcciones. (La Tierra real, con núcleo denso, no sigue exactamente la recta.)

## Energía con signo menos
Ep = −G·M·m : r. Cero en el infinito; más abajo, más negativa. Ep = m·g·h solo vale **cerca del suelo**.

Órbita circular: Ec = G·M·m : (2r); **Em = −G·M·m : (2r)**, la mitad de Ep.

| Em | Trayectoria |
| < 0 | cerrada: circunferencia, elipse |
| = 0 | parábola: escapa justo |
| > 0 | hipérbola: escapa y le sobra |

## Tres velocidades
- **Orbital**: √(G·M : r). A ras de suelo, 7,9 km/s.
- **Escape**: √(2·G·M : R). Tierra: 11,2 km/s. Es √2 veces la orbital y no depende de la masa del cohete.
- Si la de escape llega a c, **agujero negro**. Con la masa del Sol, un radio de 3 km.

::: El Hispasat
? Halla el radio de la órbita geoestacionaria. (g₀ = 9,8; R = 6,37·10⁶ m; T = 86 164 s)
r³ = g₀·R²·T² : (4π²)
9,8 · (6,37·10⁶)² ≈ 3,98·10^14
· 86 164² ≈ 2,95·10^24
: 39,48 ≈ 7,48·10^22
r ≈ 4,21·10⁷ m
= 42 100 km del centro, unos 35 800 de altura. **Tiene que estar sobre el ecuador**: no puede quedarse quieto encima de Madrid.
:::

El truco G·M = g₀·R² evita usar G y M.

## Mover un satélite
Trabajo para pasar de r₁ a r₂: ΔEm = (G·M·m : 2)·(1 : r₁ − 1 : r₂). Para subir hay que dar energía... y el satélite acaba yendo **más despacio**: gana Ep el doble de lo que pierde Ec.

El roce con la atmósfera hace lo contrario: baja y se **acelera**. Parece una paradoja; las cuentas la explican.

## Un recordatorio de España
La estación de **Robledo de Chavela** (Madrid) es una de las tres de la red de espacio profundo de la NASA. Cuando la Voyager, a más de 20 000 millones de km, habla, a ratos la escuchan allí.

## Frases de cero puntos
- «Los astronautas flotan porque g = 0». A 400 km, g ≈ 8,7 m/s².
- «La Luna no cae». Cae todo el tiempo, alrededor.
- «El peso a altura h es m·G·M : h²». La distancia es **R + h**.
- Poner Ep positiva y escribir Em = Ec + m·g·h para un satélite.

## Pesar Júpiter desde el balcón
Con unos prismáticos apoyados en un trípode se ven cuatro lunas de Júpiter. Anota su posición diez noches. Calisto tarda 16,7 días y su órbita mide 1,88 millones de km. Con la tercera ley calcula la masa de Júpiter. ¿Cuántas Tierras son? (Unas 318.)
