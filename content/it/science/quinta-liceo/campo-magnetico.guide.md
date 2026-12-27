## L’aurora in laboratorio
A Tromsø, a inizio Novecento, **Birkeland** mise una sfera magnetizzata (la *terrella*) dentro una scatola a vuoto e ci sparò contro elettroni. Attorno ai poli della sfera si accesero due anelli di luce. Aveva riprodotto l’aurora boreale: cariche del Sole incanalate dal campo della Terra. Per capirla serve una sola formula.

## Lorentz
F = q · v · B · sen α. Modulo massimo se v ⟂ B, zero se parallela. Direzione: regola della mano destra; per cariche **negative** il verso si inverte.

La forza è sempre perpendicolare alla velocità. Quindi il lavoro è zero e l’energia cinetica **non cambia**: il campo magnetico fa girare, non accelera in modulo.

## Raggio e periodo, ricavati
Se v ⟂ B, la forza di Lorentz è centripeta: q · v · B = m · v² : r. Dividi per v:

r = m · v : (q · B)

T = 2πr : v = 2π · m : (q · B)

**Nel periodo v non compare.** Particelle lente fanno cerchi piccoli, veloci cerchi grandi, ma nello stesso tempo. È l’idea del **ciclotrone**. ∎

!draw 330 170 ; o 40 30 2.5 M ; o 40 85 2.5 M ; o 40 140 2.5 M ; o 100 30 2.5 M ; o 100 85 2.5 M ; o 100 140 2.5 M ; o 160 30 2.5 M ; o 160 85 2.5 M ; o 160 140 2.5 M ; o 220 30 2.5 M ; o 220 85 2.5 M ; o 220 140 2.5 M ; c B 2.5 "M130,25A60,60 0 1 1 129.9,25" ; o 130 25 8 R ; > 138,25 196,25 G ; > 130,33 130,72 R ; t 204 22 "v" 15 G ; t 144 66 "F" 15 R ; t 285 60 "B esce" 13 ; t 285 76 "dal foglio" 13 | Carica positiva, campo uscente (puntini): gira in senso orario.

::: Un protone nel laboratorio
? Un protone (m = 1,67 · 10⁻²⁷ kg) entra a 2,0 · 10⁶ m/s, perpendicolarmente, in B = 0,50 T. Che raggio ha la traiettoria?
m · v = 3,34 · 10⁻²¹
q · B = 1,6 · 10⁻¹⁹ · 0,50 = 8,0 · 10⁻²⁰
r = 3,34 · 10⁻²¹ : (8,0 · 10⁻²⁰)
= Circa 0,042 m: 4 cm. Un elettrone alla stessa velocità farebbe un cerchio 1836 volte più piccolo.
:::

Se la velocità è obliqua, la componente parallela non risente del campo: traiettoria a **elica**. Così le cariche solari seguono le linee fino ai poli.

## Tre strumenti, stessa fisica
| Strumento | Idea |
| selettore di velocità | E e B incrociati: passa solo v = E : B |
| spettrometro di massa | r dipende da m: separa gli isotopi |
| effetto Hall | tensione laterale: misura B e il segno dei portatori |

## Correnti che creano campi
- Filo rettilineo (Biot-Savart): B = μ₀ · I : (2πr)
- Spira al centro: B = μ₀ · I : (2R)
- Solenoide: B = μ₀ · N · I : L, uniforme all’interno

**Ampère**: la circuitazione di B lungo una linea chiusa è μ₀ · I concatenata. Per il filo: B · 2πr = μ₀ · I, e la prima formula è dimostrata.

**Gauss per B**: il flusso attraverso una superficie chiusa è sempre **zero**. Le linee non hanno inizio né fine: niente monopoli.

## Forza tra due fili
Il primo crea B = μ₀ · I₁ : (2πd); il secondo subisce F = B · I₂ · L. Quindi F : L = μ₀ · I₁ · I₂ : (2πd). Correnti concordi si **attraggono**.

::: Cavi dell’alta tensione
? Due cavi paralleli a 40 cm portano 500 A ciascuno, nello stesso verso. Forza per metro? (μ₀ = 4π · 10⁻⁷)
F : L = 2 · 10⁻⁷ · 500 · 500 : 0,40
= 0,125
= 0,125 N/m, attrattiva: poco più del peso di una lettera.
:::

Una spira in un campo sente un **momento** M = I · S · B · sen α: gira. Con un commutatore che inverte la corrente ogni mezzo giro nasce il motore.

## Materia
Diamagnetici (acqua, rame): appena respinti. Paramagnetici (alluminio, ossigeno): appena attratti. **Ferromagnetici**: domini che si allineano, e restano allineati (isteresi) fino alla temperatura di Curie, 770 °C per il ferro.

## Errori d’esame
- Dare per scontato α = 90°.
- Scambiare la regola per B creato (pollice lungo I) con quella per F.
- «La forza magnetica fa lavoro nel motore.» Il lavoro lo fornisce il generatore; il campo devia.

## Collegamento per il colloquio
Prepara tre minuti: *Aurora boreale, da Birkeland alle tempeste solari*. Inserisci una formula, un esperimento, una ricaduta sulla vita quotidiana (GPS, reti elettriche).
