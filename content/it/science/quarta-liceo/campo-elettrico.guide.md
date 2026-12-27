## La scintilla sulla maniglia
Cammini sulla moquette, tocchi la maniglia: *tac*. Tra dito e metallo c’erano forse 5000 volt. Non sei morto perché la carica era minuscola, meno di un milionesimo di coulomb. Una presa ha solo 230 V ma può fornire carica di continuo. **Tensione** e **carica** sono cose diverse: questo capitolo serve a tenerle separate.

## Coulomb
F = k · q₁ · q₂ : r², con k = 8,99 · 10⁹ N·m²/C².

Stessa forma della gravitazione, ma due differenze enormi: può **respingere**, ed è mostruosamente più intensa. Tra due protoni la repulsione elettrica supera l’attrazione gravitazionale di circa 10³⁶ volte. Non ce ne accorgiamo perché la materia è neutra.

::: Due palline
? Due palline con cariche da 2,0 μC sono a 30 cm. Quale forza?
q₁ · q₂ = 4,0 · 10⁻¹² C²; r² = 0,09 m²
F = 9 · 10⁹ · 4 · 10⁻¹² : 0,09 = 0,4
= 0,4 N, repulsiva. In un mezzo si divide per εr: in acqua diventa 80 volte più debole. Per questo il sale si scioglie.
:::

## Il campo: chi c’è prima
E = F : q. Il campo è una proprietà dello **spazio**: esiste anche se nessuno lo misura. Carica puntiforme: E = k · Q : r².

!draw 330 150 ; > 70,75 26,75 R ; > 70,75 38,40 R ; > 70,75 38,110 R ; > 70,75 70,26 R ; > 70,75 70,126 R ; c R 2.5 "M80,64Q165,10 250,64" ; - 84,75 246,75 R 2.5 ; c R 2.5 "M80,86Q165,140 250,86" ; > 304,75 266,75 B ; > 292,40 268,64 B ; > 292,110 268,86 B ; o 70 75 15 R ; o 258 75 15 B ; t 70 80 "+" 20 W ; t 258 80 "−" 20 W ; t 165 32 "" 1 | Le linee escono dal positivo ed entrano nel negativo. Non si incrociano mai: in un punto il campo ha una sola direzione.

## Gauss
Flusso di E attraverso una superficie **chiusa** = Q interna : ε₀.

**Dimostrazione per la sfera.** Carica Q al centro, raggio r. E è uguale in ogni punto e perpendicolare alla superficie. Flusso = E · 4πr² = (Q : (4πε₀r²)) · 4πr² = Q : ε₀. Il raggio sparisce: è la prova che la legge 1 : r² e la geometria della sfera si compensano esattamente. ∎

Conseguenze rapide:
- Lamina infinita: E = σ : (2ε₀), non dipende dalla distanza.
- Condensatore piano: E = σ : ε₀, uniforme.
- **Dentro un conduttore** in equilibrio E = 0. Gabbia di Faraday: in auto durante un temporale sei al sicuro (con i finestrini chiusi, senza toccare parti metalliche).

## Potenziale
V = U : q. Il lavoro per spostare q è L = q · (V_A − V_B).

| | Vettore: campo E | Scalare: potenziale V |
| carica puntiforme | k · Q : r² | k · Q : r |
| più cariche | somma vettoriale | somma algebrica |
| nel campo uniforme | costante | cala di E · d |

::: Dove si annulla?
? +4 μC in x = 0 e +1 μC in x = 30 cm. In quale punto tra le due E = 0?
Uguaglio i moduli: 4 : x² = 1 : (30 − x)²
Radice: 2 : x = 1 : (30 − x)
60 − 2x = x, x = 20
= A 20 cm dalla prima. Lì però V **non** è zero: E e V sono informazioni diverse.
:::

Le superfici equipotenziali sono come le curve di livello sulla carta: E punta «in discesa» e le taglia ad angolo retto.

## Condensatori
C = Q : V. Condensatore piano: C = ε₀ · εr · S : d. Energia: ½ · C · V².

In parallelo le capacità si **sommano**; in serie si sommano gli inversi. Il contrario delle resistenze!

::: Il defibrillatore
? C = 150 μF caricato a 2000 V. Quanta energia rilascia? Con quale potenza media, in 5 ms?
½ · 150 · 10⁻⁶ · 4 · 10⁶ = 300 J
300 : 0,005 = 60 000
= 300 J a 60 kW. Conta la velocità con cui li cede.
:::

## Sviste
- Mettere il segno delle cariche nei **moduli** di F: usalo solo per il verso.
- Sommare campi come numeri.
- Pensare che E = 0 implichi V = 0, o viceversa.

## Sperimenta
Strofina una riga di plastica e avvicinala a un filo d’acqua: si piega. L’acqua è neutra: perché è attratta? Spiega con la polarizzazione, disegnando almeno tre molecole.
