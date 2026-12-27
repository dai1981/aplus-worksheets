## Un segreto vecchio di duemila anni

Svetonio racconta che Giulio Cesare spostava le lettere di tre posti nei messaggi riservati. Oggi lo stesso bisogno protegge i pagamenti e le chat. Sono cambiati i metodi e, soprattutto, il principio: **il metodo è pubblico, solo la chiave è segreta**. Un sistema che regge solo finché nessuno sa come funziona non è sicuro.

## Rompere Cesare in due modi

**Forza bruta.** Con 26 lettere ci sono solo 25 spostamenti utili. Si provano tutti.

```py
def cesare(s, k):
    r = ""
    for c in s:
        r = r + chr((ord(c) - 65 + k) % 26 + 65)
    return r

for k in range(4, 8):
    print(k, cesare("TLSH", -k))
---
4 PHOD
5 OGNC
6 NFMB
7 MELA
```

**Frequenze.** In italiano le lettere più usate sono E, A, I e O. Se in un testo lungo la lettera più comune è H, probabilmente H sta per E. Per questo anche un alfabeto rimescolato a caso, con un numero enorme di chiavi, cade facilmente.

Il `% 26` serve a tornare all’inizio: dopo la Z viene la A.

## XOR: il mattone di oggi

Applicare due volte lo stesso XOR riporta al punto di partenza.

!cells noidx messaggio: 1 0 1 1 0 / chiave: 0 1 1 0 1 / cifrato: 1* 1* 0* 1* 1* / chiave: 0 1 1 0 1 / messaggio: 1 0 1 1 0 | Con la stessa chiave si cifra e si decifra.

Se la chiave è casuale, lunga quanto il messaggio e usata **una volta sola**, il cifrario è inviolabile. Il problema: come far arrivare una chiave così lunga? I cifrari simmetrici reali, come AES, usano chiavi corte e molti passaggi di mescolamento.

## Il lucchetto aperto

Vuoi ricevere pacchi segreti da sconosciuti. Distribuisci a tutti dei **lucchetti aperti** e tieni in tasca l’unica chiave. Chiunque può chiudere una scatola, solo tu puoi aprirla. Il lucchetto è la chiave pubblica.

| | Simmetrica | Asimmetrica |
| chiavi | una, condivisa | due, legate tra loro |
| velocità | alta | bassa |
| difficoltà | scambiarsi la chiave | sapere di chi è la chiave pubblica |

HTTPS le usa **insieme**: l’asimmetrica per accordarsi su una chiave, la simmetrica per tutto il resto.

## RSA con numeri minuscoli

Scegliamo i primi 3 e 11: n = 33. La chiave pubblica è (3, 33), la privata (7, 33). Per cifrare m = 4 si calcola il resto di 4³ diviso 33.

```py
m = 4
c = pow(m, 3, 33)
print(c, pow(c, 7, 33))
---
31 4
```

Il messaggio torna. Con 33 chiunque ritrova 3 e 11; con numeri di centinaia di cifre nessuno conosce un metodo abbastanza veloce per scomporli. La sicurezza poggia su questa fatica.

## Firmare: le chiavi al contrario

Per firmare si usa la **propria chiave privata**; tutti controllano con quella pubblica. In pratica si firma l’hash, cioè un’impronta breve del documento.

1. Calcolo l’impronta del testo.
2. La trasformo con la mia chiave privata: è la firma.
3. Chi riceve ricalcola l’impronta e la confronta.

Se anche una virgola è cambiata, l’impronta è diversa. La firma dice **chi** e **che niente è cambiato**; non nasconde il contenuto.

::: Quale chiave uso?
? Lia vuole mandare a Teo un contratto che solo lui possa leggere e che sia di sicuro di Lia.
Firma: chiave privata di Lia.
Segretezza: chiave pubblica di Teo.
= Prima firma con la sua privata, poi cifra con la pubblica di Teo
:::

## Password: contano le possibilità

Otto lettere minuscole danno 26⁸ combinazioni, circa 209 miliardi: poche, per una macchina dedicata. Quattro parole scelte **a caso** da un elenco di 7776 ne danno molte di più e si ricordano. «A caso» è il punto: la data di nascita e il nome del cane non lo sono.

## Il cifrario di classe

A coppie inventate un metodo più forte di Cesare: per esempio la chiave è una parola e ogni sua lettera indica uno spostamento diverso (è l’idea di Vigenère). Scrivete un messaggio di quaranta lettere e passatelo, **con la descrizione del metodo ma senza la chiave**, a un’altra coppia. Quanto resiste? Che cosa li ha aiutati: una parola prevedibile, una ripetizione, la chiave troppo corta?
