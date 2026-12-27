## La velocità sul tachimetro
Media: chilometri diviso ore. Ma il tachimetro dice la velocità **adesso**. Come si calcola in un istante, se in un istante non si percorre niente? Si prende la media su un intervallo h e si fa tendere h a 0. La derivata è questo: un rapporto {0/0} risolto.
!fn -1 4 -1 9 1 1 x^2 5*x-6 4*x-4 .P,2,4 .Q,3,9 | Secante PQ (arancio), pendenza 5. Avvicinando Q a P diventa la tangente (blu), pendenza 4.
Per x² in 2: {(2 + h)² − 4//h} = 4 + h → 4.
## Le regole, con un perché
D[xⁿ] = nxⁿ⁻¹: vale per **ogni** esponente reale. √x = x^(1/2) → {1//2√x}. {1//x²} = x⁻² → −{2//x³}. Trasforma in potenza prima di derivare.
D[eˣ] = eˣ: è l’unica funzione (a parte le costanti moltiplicative) uguale alla propria derivata. Ecco perché la base e è «naturale».
Prodotto: immagina un rettangolo f × g che cresce un po’ sui due lati. L’area nuova sono due strisce: f′g + fg′. L’angolino f′g′ è trascurabile.
## La catena
| Funzione | Fuori | Dentro | Derivata |
| (3x + 1)⁵ | t⁵ | 3x + 1 | 15(3x + 1)⁴ |
| e^(−x²) | eᵗ | −x² | −2x e^(−x²) |
| ln(cos x) | ln t | cos x | −tg x |
Regola pratica: deriva fuori **lasciando intatto** il dentro, poi moltiplica per la derivata del dentro.
::: Tutto insieme
? f(x) = x² e^(3x)
f′ = 2x · e^(3x) + x² · 3e^(3x)
Raccolgo x e^(3x)
= x(2 + 3x) e^(3x)
:::
Raccogliere alla fine non è estetica: serve per studiare il segno.
## Tangente
y − f(x₀) = f′(x₀)(x − x₀). Tre numeri: x₀, f(x₀), f′(x₀). Se la richiesta è «tangente parallela a y = 2x», la domanda diventa f′(x) = 2.
Due curve sono tangenti in x₀ se hanno lì **stesso valore e stessa derivata**: sistema di due equazioni.
## Continua sì, derivabile no
Derivabile implica continua, non il contrario.
- **Angolo**: |x| in 0, derivate −1 e +1.
- **Cuspide**: √|x| in 0, −∞ e +∞.
- **Flesso verticale**: ∛x in 0, +∞ da tutte e due le parti.
Per un raccordo a tratti: prima impone la continuità, poi l’uguaglianza delle derivate.
## Derivata della funzione inversa
Se f(a) = b, allora (f⁻¹)′(b) = {1//f′(a)}. I due grafici sono simmetrici, le pendenze reciproche. Così si trova D[ln x] = {1/x} da eˣ, e D[arctg x] = {1//1 + x²}.
## Una parola per ogni scienza
Fisica: velocità, corrente, potenza. Economia: costo marginale. Biologia: tasso di crescita. Chimica: velocità di reazione. L’unità della derivata è sempre quella di f diviso quella di x: aiuta a capire che cosa hai calcolato.
## Prova: la derivata disegnata
Disegna una curva a mano libera, senza formula. Sotto, sullo stesso asse x, disegna la sua derivata usando un righello come tangente. Scambia con un compagno: riesce a ricostruire l’originale? Che cosa gli manca?
