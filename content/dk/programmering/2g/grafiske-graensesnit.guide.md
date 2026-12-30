## Programmet venter
Et tekstprogram *spørger*. Et grafisk program *lytter*.
!cycle vent ; klik ; kør_funktion ; tegn_igen | Hændelsesløkken. Den ligger inde i mainloop().
```py norun
import tkinter as tk
antal = 0
def læg_til():
    global antal
    antal += 1
    tekst.config(text=f"{antal} kopper")

vindue = tk.Tk()
tekst = tk.Label(vindue, text="0 kopper")
tk.Button(vindue, text="Kaffe", command=læg_til).pack()
tekst.pack()
vindue.mainloop()
```
Læg mærke til `command=læg_til` *uden* parenteser. Med parenteser kører funktionen straks, og knappen får ingenting.
## Når vinduet fryser
Regner din funktion i ti sekunder, kan løkken ikke svare. Vinduet ser dødt ud. Del arbejdet i små bidder, eller læg det i en tråd.
## Design med mennesker
I informatik begynder et system med *brugeren*, ikke med koden:
!steps undersøg ; skitse ; prototype ; test ; forbedr | En iterativ proces. Papir er en fin første prototype.
Lad tre personer løse en opgave i din skitse, mens du tier stille. Tier du ikke, tester du din egen forklaring. Fem brugere finder de fleste problemer.
## Gestaltlove
| Lov | Brug den |
| nærhed | sæt etiketten tæt på feltet |
| lighed | ens knapper gør ens ting |
| lukkethed | ram det ind, der hører sammen |
## Alle skal kunne være med
Cirka hver tolvte mand har svært ved at skelne rød og grøn. Brug også ikon eller tekst. Sørg for kontrast, store trykflader og tab-tast. Offentlige danske hjemmesider *skal* følge lov om webtilgængelighed.
## Hold kode og udseende adskilt
Læg beregningen i sin egen funktion uden tkinter. Så kan du teste den uden at klikke, og du kan bruge den igen på en hjemmeside.
## Mørke mønstre
Et »nej tak« i lysegråt på hvidt, eller et flueben sat på forhånd. Grænsefladen skubber dig med vilje. Find ét eksempel, og tegn en ærlig udgave.
