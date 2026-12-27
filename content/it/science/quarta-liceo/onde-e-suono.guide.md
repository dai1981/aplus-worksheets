## Il ponte che ballava
Nel 2000 a Londra fu inaugurato il Millennium Bridge. Migliaia di persone ci salirono e il ponte cominciò a oscillare di lato. La gente, per non cadere, allineava il passo all’oscillazione e la **rinforzava**. Fu chiuso dopo due giorni. Era un caso di risonanza: una forza piccola, al ritmo giusto.

## L’equazione dell’onda
y(x, t) = A · sen(2π · (x : λ − t : T))

Fissa t e hai una **fotografia**: la distanza tra due creste è λ. Fissa x e hai il **film** di un punto: il tempo tra due creste è T. Confondere i due grafici è l’errore più comune.

!pic it-onda | Una fotografia: in orizzontale c’è lo spazio.

::: Leggere un’equazione
? y = 0,02 · sen(4π · x − 100π · t), in unità SI. Trova A, λ, f, v.
A = 0,02 m
2π : λ = 4π, quindi λ = 0,5 m
2π · f = 100π, quindi f = 50 Hz
v = 0,5 · 50 = 25
= 25 m/s, nel verso delle x positive (segni opposti).
:::

Su una corda v = √(F : μ), con F tensione e μ massa per metro. Per questo tirando la corda la nota sale, e per questo le corde basse sono più grosse.

## Sommare onde
**Interferenza**: costruttiva se la differenza di cammino è n · λ, distruttiva se è un numero dispari di mezze lunghezze d’onda. Le cuffie a cancellazione attiva producono l’onda opposta al rumore.

Se due note vicine suonano insieme si sente un pulsare: i **battimenti**, con frequenza |f₁ − f₂|. L’accordatore di pianoforte li fa sparire.

## Onde stazionarie: la chitarra
!draw 330 175 ; c R 3 "M30,35Q165,-5 300,35" ; c R 1.5 "M30,35Q165,75 300,35" ; c B 3 "M30,95Q97,55 165,95Q232,135 300,95" ; c B 1.5 "M30,95Q97,135 165,95Q232,55 300,95" ; c G 3 "M30,150Q75,115 120,150Q165,185 210,150Q255,115 300,150" ; - 30,8 30,172 K 4 ; - 300,8 300,172 K 4 ; t 165 40 "n = 1" 13 ; t 165 84 "n = 2" 13 ; t 165 144 "n = 3" 13 | Agli estremi la corda è ferma: ci deve stare un numero intero di mezze onde.

λ = 2L : n, quindi f = n · v : (2L). Premendo al dodicesimo tasto dimezzi L e la nota sale di un’**ottava**.

Il **timbro** nasce dalle armoniche: stessa fondamentale, miscela diversa. Un tubo chiuso da un lato ha solo armoniche dispari.

::: La canna d’organo
? Un tubo aperto alle due estremità è lungo 85 cm. Che nota fondamentale emette (v = 340 m/s)?
λ = 2 · 0,85 = 1,7 m
340 : 1,7 = 200
= 200 Hz. Chiudendone un’estremità λ diventa 4 · 0,85 = 3,4 m e la nota scende a 100 Hz.
:::

## Decibel
β = 10 · log(I : I₀), con I₀ = 10⁻¹² W/m².

- Intensità × 10 → +10 dB
- Intensità × 2 → circa +3 dB
- Distanza × 2 (campo aperto) → I diventa 1/4, circa −6 dB

::: Due motorini
? Un motorino produce 80 dB. Due motorini insieme ne producono 160?
L’intensità raddoppia: +3 dB.
= 83 dB. Per arrivare a 90 ne servirebbero dieci.
:::

## Doppler
f′ = f · v : (v ∓ v_sorgente). Meno se si avvicina. Un’ambulanza a 700 Hz che arriva a 25 m/s si sente a 700 · 340 : 315, circa 756 Hz; quando si allontana circa 652. Lo stesso effetto misura la velocità del sangue con l’ecografo e l’allontanarsi delle galassie.

Se la sorgente supera v nasce il cono di **Mach**: il boato non avviene «quando» si supera il muro del suono, ma accompagna l’aereo per tutto il volo supersonico.

## Da ricordare all’interrogazione
- La velocità dipende dal **mezzo**, non dalla frequenza. Cambiando mezzo cambia λ, non f.
- Nodi: punti fermi. Ventri: massima oscillazione. Distanza nodo–nodo: λ : 2.
- Suono in aria: longitudinale, compressioni e rarefazioni; la sinusoide che si disegna è la **pressione**.

## Misura v
Tubo di plastica immerso in un cilindro d’acqua, diapason da 440 Hz sopra l’apertura. Alza il tubo finché il suono si rinforza: la colonna d’aria è circa λ : 4. Ricava v e confronta con 331 + 0,6 · t.
