## Dal quaderno alla timbratrice

Immagina di gestire i biglietti di un traghetto con variabili sparse: `posti1`, `posti2`, `prezzo1`… Dopo tre traghetti ti sei già perso. La programmazione a oggetti mette insieme **i dati e le azioni che li riguardano**: il traghetto sa quanti posti ha e sa come venderne uno.

## Una classe completa

```py
class Traghetto:
    def __init__(self, nome, posti):
        self.nome = nome
        self.liberi = posti

    def vendi(self, n):
        if n > self.liberi:
            return False
        self.liberi = self.liberi - n
        return True

a = Traghetto("Aurora", 5)
b = Traghetto("Brezza", 80)
print(a.vendi(3), a.vendi(4))
print(a.liberi, b.liberi)
---
True False
2 80
```

La seconda vendita è rifiutata: restavano due posti. E Brezza non si è accorta di nulla: ogni oggetto ha i **propri** valori.

## Che cos’è self, davvero

Quando scrivi `a.vendi(3)`, Python esegue `Traghetto.vendi(a, 3)`. L’oggetto prima del punto diventa self. Perciò:

- nella definizione self si scrive, nella chiamata no;
- `self.liberi` è un attributo e resta; `liberi` senza self è una variabile locale e sparisce.

Se dimentichi self, l’errore dice «takes 1 positional argument but 2 were given». Sembra misterioso, ma ora sai chi è l’argomento in più: l’oggetto.

## Incapsulamento: niente mani in cassa

Qualcuno potrebbe scrivere `a.liberi = 500`. Per segnalare «non toccare» si usa un trattino basso davanti al nome, `_liberi`, e si lascia cambiare il valore solo ai metodi. Così i controlli stanno in **un posto solo**. In altri linguaggi il divieto è imposto; in Python è un accordo tra persone educate.

## Ereditarietà: «è un»

```py
class Mezzo:
    def __init__(self, km):
        self.km = km
    def costo(self):
        return 0.10 * self.km

class Bici(Mezzo):
    def costo(self):
        return 0

class Taxi(Mezzo):
    def costo(self):
        return 4 + 1.5 * self.km

for m in [Mezzo(20), Bici(20), Taxi(20)]:
    print(type(m).__name__, m.costo())
---
Mezzo 2.0
Bici 0
Taxi 34.0
```

Il ciclo non chiede «di che tipo sei?». Dice «dimmi il costo» e ognuno risponde a modo suo: è il **polimorfismo**. Se domani aggiungi Treno, il ciclo non cambia.

La prova per decidere: un taxi **è un** mezzo? Sì, eredità. Un taxi **è un** motore? No, **ha un** motore: allora il motore è un attributo.

## Riusare la madre: super

Se la sottoclasse ha un attributo in più, chiama prima il costruttore della madre: `super().__init__(km)`. Dimenticarlo è un errore frequente: l’attributo km non nasce e il primo metodo che lo usa si ferma.

::: Uno stesso oggetto, due nomi
? Dopo x = Traghetto("Elba", 10) e y = x si esegue y.vendi(4). Quanto vale x.liberi?
y = x non crea un secondo traghetto.
I due nomi indicano lo stesso oggetto.
= 6
:::

## Dai nomi alle classi

Per progettare, sottolinea il testo del problema: i **nomi** suggeriscono classi e attributi, i **verbi** i metodi. «Un *socio* della palestra ha una *scadenza* e **rinnova** l’abbonamento»: classe Socio, attributo scadenza, metodo rinnova.

## Il tuo zoo digitale

Progetta su carta, prima del codice, una classe Animale con nome e peso e un metodo `razione()` che restituisce il 3% del peso. Crea due sottoclassi con regole diverse e una classe Zoo che contiene una lista di animali e calcola la razione totale. Disegna i riquadri delle classi con le frecce «è un» e «ha un». Poi programma e confronta: hai dovuto cambiare il disegno?
