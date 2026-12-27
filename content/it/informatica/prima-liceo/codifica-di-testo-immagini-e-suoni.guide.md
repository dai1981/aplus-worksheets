## Un messaggio pieno di strani simboli

Ti arriva «perchÃ©» al posto di «perché». Non è un virus. Chi ha scritto ha salvato con una codifica, chi legge ne ha usata un’altra. I bit sono arrivati perfetti; è cambiato il **dizionario** con cui si leggono.

Questa è l’idea centrale: i bit da soli non significano niente. 01000001 può essere la lettera A, il numero 65 o un grigio scuro.

## Dal carattere al byte

Unicode dà un numero a ogni carattere di quasi tutte le scritture. UTF-8 dice come trasformare quel numero in byte.

| Carattere | Byte in UTF-8 |
| a, 7, ? | 1 |
| è, ù, ñ | 2 |
| €, 漢 | 3 |
| molti simboli recenti | 4 |

::: Quanto pesa una parola?
? Quanti byte occupa «caffè» in UTF-8?
c, a, f, f: quattro caratteri semplici, 4 byte.
è: 2 byte.
4 + 2 = 6
= 6 byte per 5 caratteri
:::

```py
s = "caffè"
print(len(s), len(s.encode("utf-8")))
---
5 6
```

`len` conta i caratteri; per contare i byte bisogna prima codificare.

## Un’immagine è una tabella di numeri

Ecco una piccola freccia con 1 bit per pixel: 0 bianco, 1 nero.

!pixel 00100 01110 11111 00100 00100 | 5 righe da 5 pixel: 25 bit in tutto.

Con più bit per pixel si hanno più colori: 1 bit ne dà 2, 4 bit ne danno 16, 8 bit 256, 24 bit oltre 16 milioni.

::: Una foto del telefono
? Una foto è di 4000 × 3000 pixel, 3 byte per pixel. Quanto occupa senza compressione?
4000 × 3000 = 12 000 000 di pixel: ecco i «12 megapixel».
12 milioni × 3 byte
= 36 MB
:::

Eppure il file ne occupa 3 o 4. Il resto lo fa la compressione.

## Risoluzione: non è la dimensione

Gli stessi 1200 pixel possono occupare 10 cm sulla carta o due metri su un manifesto. Se li allarghi, i quadretti si vedono. Un logo si salva perciò in formato **vettoriale**: contiene le istruzioni del disegno, che si rifanno ogni volta alla misura giusta. Una foto invece non ha forme da descrivere: resta bitmap.

## Il suono: misurare un’onda

Il microfono misura la pressione dell’aria molte volte al secondo. Due scelte decidono la qualità.

- **Frequenza di campionamento**: quante misure al secondo. Un CD ne fa 44 100.
- **Profondità**: con quanti bit si scrive ogni misura.

Perché 44 100? L’orecchio sente fino a circa 20 000 oscillazioni al secondo e servono almeno due misure per oscillazione.

## Comprimere senza e con perdite

**Senza perdite**: si riscrive in modo più breve. La riga BBBBBBNN diventa 6B 2N. Tornando indietro si riottiene tutto.

**Con perdite**: si butta ciò che si nota poco, come una nota debolissima coperta da un tamburo. Non si torna indietro.

| Devo salvare | Scelgo | Perché |
| il testo di un contratto | ZIP | non deve mancare una lettera |
| una foto delle vacanze | JPEG | sfumature: la perdita non si vede |
| uno schema con scritte | PNG | con JPEG i bordi si sporcano |

Salvare un JPEG dieci volte di fila lo peggiora a ogni salvataggio. Conserva sempre l’originale.

## Disegna e detta

Su un foglio a quadretti disegna una figura 8 × 8 in bianco e nero. Scrivi i codici delle righe, prima bit per bit, poi compressi come 3B 2N 3B. Detta la versione compressa a un compagno: rifà il tuo disegno? Conta quanti simboli hai risparmiato, poi prova con una scacchiera. Sorpresa: lì il codice «compresso» è più lungo.
