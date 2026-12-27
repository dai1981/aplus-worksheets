## Un ragazzo in soffitta a Pontecchio
Estate 1895, vicino a Bologna. **Guglielmo Marconi**, ventun anni, trasmette un segnale oltre la collina dei Celestini. Il fratello Alfonso, dall’altra parte, spara un colpo di fucile: ricevuto. Trent’anni prima **Maxwell** aveva previsto quelle onde con carta e penna.

## Il pezzo mancante
Maxwell raccolse le leggi note e trovò un’incoerenza. Mentre un condensatore si carica, tra le armature non passa corrente. Ma il campo magnetico intorno c’è? Dipende dalla superficie che scegli: assurdo. Aggiunse la **corrente di spostamento**: is = ε₀ · dΦ(E) : dt.

| Equazione | In parole |
| Gauss per E | le cariche sono sorgenti di E |
| Gauss per B | non esistono monopoli magnetici |
| Faraday | un B che varia crea E |
| Ampère-Maxwell | correnti **ed** E che varia creano B |

Le ultime due insieme sono una staffetta: E variabile crea B variabile, che crea E… e la perturbazione si stacca e parte.

## Il numero che cambiò tutto
c = 1 : √(ε₀ · μ₀)

Prova: ε₀ = 8,85 · 10⁻¹² e μ₀ = 1,257 · 10⁻⁶. Il prodotto è circa 1,11 · 10⁻¹⁷; la radice 3,34 · 10⁻⁹; l’inverso **3,00 · 10⁸ m/s**. La velocità della luce, da due costanti misurate con pile e bobine. Conclusione di Maxwell: la luce **è** un’onda elettromagnetica.

## Com’è fatta
!draw 330 160 ; > 20,90 316,90 K ; c R 3 "M30,90Q62,10 95,90Q127,170 160,90Q192,10 225,90Q257,170 290,90" ; c B 3 "M30,90Q50,62 95,90Q140,118 160,90Q180,62 225,90Q270,118 290,90" ; t 62 34 "E" 16 R ; t 114 124 "B" 16 B ; t 306 78 "c" 16 | E e B in fase, perpendicolari tra loro (qui B è disegnato in prospettiva) e alla direzione di propagazione.

- E = c · B in ogni istante.
- Trasversale: quindi **polarizzabile**.
- Non le serve alcun mezzo: l’«etere» fu cercato e mai trovato.

## Energia e intensità
Densità di energia: u = ε₀ · E². Metà elettrica, metà magnetica. Intensità media: I = c · ε₀ · E₀² : 2. Un’onda porta anche quantità di moto: p = U : c.

::: La luce del Sole
? Sopra l’atmosfera arrivano 1361 W/m². Quanto vale E₀?
E₀² = 2 · 1361 : (3 · 10⁸ · 8,85 · 10⁻¹²)
2722 : 0,002655, circa 1 025 000
= E₀ circa 1010 V/m; B₀ = E₀ : c, circa 3,4 μT: più piccolo del campo terrestre.
:::

::: Vela solare
? Che pressione esercita quella luce su una vela perfettamente riflettente?
Se assorbe: I : c. Se riflette: il doppio.
2 · 1361 : (3 · 10⁸)
= Circa 9 · 10⁻⁶ Pa. Con 200 m² sono 1,8 mN: pochissimo, ma gratis e per anni.
:::

## Lo spettro
| Banda | λ | Uso |
| radio | > 1 m | trasmissioni, RM |
| microonde | mm–dm | Wi-Fi, forno, radar |
| infrarosso | 0,7 μm–1 mm | telecomandi, termocamere |
| visibile | 400–700 nm | vista |
| ultravioletto | 10–400 nm | sterilizzazione, vitamina D |
| raggi X | 0,01–10 nm | radiografie |
| gamma | < 0,01 nm | radioterapia |

E(fotone) = h · f. Il confine che conta per la salute è l’energia **ionizzante**, circa 10 eV: UV estremi, X, gamma. I fotoni del Wi-Fi hanno 0,00001 eV: possono scaldare un po’, non rompere il DNA.

## Produrre e ricevere
Una carica accelerata irradia. Nell’antenna gli elettroni oscillano; un’antenna efficiente è lunga λ : 2 o λ : 4.

::: Antenna FM
? Quanto è lunga un’antenna a quarto d’onda per 100 MHz?
λ = 3 · 10⁸ : 10⁸ = 3 m
3 : 4 = 0,75
= 75 cm: la lunghezza delle vecchie antenne sul tetto delle auto.
:::

**AM**: varia l’ampiezza, arriva lontano, disturbi. **FM**: varia la frequenza, suono pulito, portata breve.

## Attenzione
- E e B sono **in fase** nel vuoto: massimi insieme, non sfasati di un quarto.
- Nei materiali f resta uguale; cambiano v e λ.
- «Le onde radio sono suoni.» Trasportano informazioni; il suono lo fa l’altoparlante.

## Verso il colloquio
Scegli un oggetto (telepass, forno a microonde, TAC) e ricostruisci in cinque passaggi il percorso dalle equazioni di Maxwell all’oggetto. Aggiungi una data e un nome per ogni passaggio.
