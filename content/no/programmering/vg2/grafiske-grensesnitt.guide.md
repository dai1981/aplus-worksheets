## Hvem har styringen?
I et vanlig program bestemmer du rekkefølgen. I et vindu bestemmer *brukeren*. Programmet setter seg ned og venter.
!cycle vent_på_hendelse ; finn_håndterer ; kjør_den ; tegn_på_nytt | Hendelsesløkka. Tar håndtereren ti sekunder, fryser hele vinduet i ti sekunder.
```
import tkinter as tk
n = 0
def klikk():
    global n
    n += 1
    tekst.config(text=f"{n} fugler")
vindu = tk.Tk()
tekst = tk.Label(vindu, text="0 fugler")
tk.Button(vindu, text="Så én!", command=klikk).pack()
tekst.pack()
vindu.mainloop()
```
Skriv `command=klikk`, ikke `command=klikk()`. Parentesene ville kalt funksjonen *nå* og gitt resultatet til knappen.
## Skill modell fra visning
| Lag | Vet om | Vet ikke om |
| modell | tall og regler | knapper |
| visning | farger, tekst | regler |
| kontroll | begge, kobler dem | |
Da kan samme simulering vises i vindu, på nett eller i en graf, og modellen kan testes uten å klikke.
## Skyveknapp for parametere
En god modell inviterer til å leke. La brukeren dra i vekstrate og bæreevne, og tegn kurven med en gang. Det gir en forståelse ingen tabell kan gi. Vis enhet og gyldig område på hver knapp.
## Seks prinsipper som alltid gjelder
1. Vis hva som skjer. Jobber programmet, si det.
2. Bruk brukerens ord, ikke dine variabelnavn.
3. Gjør det mulig å angre.
4. Lik ting ser like ut.
5. Hindre feil i stedet for å skjelle ut etterpå.
6. Feilmeldinger forteller *hva du kan gjøre*.
## Universell utforming er lov
Nettsteder og apper rettet mot allmennheten i Norge må følge WCAG. Kontrast på minst 4,5 : 1, alt nåbart med tastatur, og aldri farge som eneste signal. Omtrent én av tolv menn har nedsatt fargesyn.
!graph 5 20 svart_på_hvit:20 grå_på_hvit:4 gul_på_hvit:1.1 | Omtrentlig kontrastforhold. Under 4,5 er for svakt for vanlig tekst.
## Test med fem
Gi fem personer én oppgave: «Finn når bestanden er størst.» Si ingenting, og noter hvor de nøler. Fem brukere avdekker de fleste store problemene. Endre *én* ting, og test med fem nye. Skriv ned hva du ble mest overrasket over, og hvorfor du ikke så det selv.
