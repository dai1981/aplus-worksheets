## Tre domande per ogni incidente

Le tre parole della sicurezza diventano domande.

| Principio | Domanda | Esempio di violazione |
| riservatezza | chi ha potuto leggere? | un elenco di pazienti pubblicato |
| integrità | chi ha potuto cambiare? | un voto modificato nel registro |
| disponibilità | chi non ha potuto usarlo? | il sito delle iscrizioni bloccato |

Un ransomware può colpirne più d’una: cifra i file (disponibilità) e spesso ne ruba una copia (riservatezza).

## Quattro concetti da non mescolare

- **Minaccia**: chi o che cosa può fare danni.
- **Vulnerabilità**: la debolezza, per esempio un programma non aggiornato.
- **Attacco**: la minaccia che sfrutta la debolezza.
- **Rischio**: quanto è probabile, per quanto è grave.

Un temporale è una minaccia, una finestra aperta la vulnerabilità. Non puoi fermare i temporali; puoi chiudere la finestra.

## Anatomia di un messaggio truffa

> Gentile cliente, il suo pacco è fermo in dogana. /
> Paghi 1,99 euro ==entro 2 ore== per evitare la restituzione: /
> ==consegne-poste.it.pacchi-veloci.example==

Che cosa lo tradisce?

1. La fretta: due ore, per impedirti di pensare.
2. Una cifra piccola: vogliono i dati della carta, non 1,99 euro.
3. Il dominio vero è l’ultimo, pacchi-veloci.example.
4. Nessun numero di spedizione.

La difesa non è l’occhio di falco: è una **procedura**. Non usare il collegamento; apri tu il sito o l’applicazione e controlla lì.

## Come si conservano le password

Un sito serio non conosce la tua password. Salva l’hash, che non si può invertire. Ma due utenti con la stessa password avrebbero lo stesso hash, e chi attacca ha elenchi già calcolati. Si aggiunge allora il **sale**, un testo casuale diverso per ognuno.

```py
import hashlib
def impronta(password, sale):
    return hashlib.sha256((sale + password).encode()).hexdigest()

a = impronta("melagrana", "x81")
b = impronta("melagrana", "q02")
print(a == b, a == impronta("melagrana", "x81"), len(a))
---
False True 64
```

Stessa password, impronte diverse. Nella realtà si usano funzioni volutamente **lente**, come bcrypt o Argon2: un decimo di secondo non pesa a chi entra, ma rovina chi vuole fare miliardi di prove. Se un sito ti spedisce la tua vecchia password per e-mail, la conserva in chiaro: scappa.

::: Un carattere in più
? Quanto cresce il lavoro della forza bruta passando da 8 a 12 caratteri, con 62 simboli possibili?
Ogni carattere moltiplica per 62.
Quattro caratteri in più: 62⁴
= Quasi 15 milioni di volte
:::

## Due fattori, ma diversi

Qualcosa che **sai**, qualcosa che **hai**, qualcosa che **sei**. Password e domanda segreta sono due cose che sai: è un fattore solo. Password e codice sul telefono sono due. E il codice non si detta a nessuno: chi telefona «dalla banca» per chiederlo non è la banca.

## Backup: la regola 3-2-1

Tre copie, su due supporti diversi, una lontana da casa. La copia sempre collegata al computer viene cifrata dal ransomware insieme al resto. E un backup mai **provato** è solo una speranza: ogni tanto recupera davvero un file.

La sincronizzazione non è un backup: se cancelli un file, lo cancella ovunque.

## La legge

In Italia l’accesso abusivo a un sistema informatico è reato (articolo 615-ter del codice penale), anche se la porta era aperta e non si è rubato niente. Il GDPR tutela i dati personali: in caso di violazione, chi li custodisce deve avvisare il Garante entro 72 ore da quando lo scopre, salvo che il rischio per le persone sia improbabile. Provare le proprie difese è lecito; provare quelle degli altri richiede un permesso scritto.

## Il piano della tua famiglia

Fai l’inventario: dispositivi, account importanti, foto da non perdere. Per ognuno scrivi la minaccia più probabile e una difesa che costi meno di dieci minuti. Metti le difese in ordine: prima ciò che è probabile **e** grave. Attivane tre questa settimana. Poi spiega a una persona anziana, con parole tue, come riconoscere il messaggio del pacco: insegnarlo è il miglior ripasso.
