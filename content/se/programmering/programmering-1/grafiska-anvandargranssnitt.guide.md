## Programmet som väntar
Ett textprogram frågar i sin egen ordning. Ett fönster gör tvärtom: det ritar upp allt och väntar sedan på dig. Du kan klicka på vad som helst, när som helst. Därför skriver man inte ”först detta, sedan detta” utan ”om det här händer, gör så här”.

!cycle händelse ; händelseloop ; händelsehanterare ; skärmen uppdateras | Loopen snurrar tills fönstret stängs.

## Delarna i fönstret
!pic sed-fonster ti,la,ch,bu | Varje del kallas en widget.
| Widget | Bra till |
| Label | text som användaren bara läser |
| Entry | kort inmatning |
| Checkbutton | ja eller nej, flera kan väljas |
| Radiobutton | precis ett av flera |
| Button | en handling |

## Ett minimalt fönster
```py norun
import tkinter as tk

def hej():
    svar.config(text="Hej " + falt.get() + "!")

f = tk.Tk()
falt = tk.Entry(f)
knapp = tk.Button(f, text="Säg hej", command=hej)
svar = tk.Label(f, text="")
for w in (falt, knapp, svar):
    w.pack()
f.mainloop()
```
Se på command=hej utan parenteser. Du lämnar över själva funktionen så att knappen kan anropa den senare. Med hej() körs den direkt, och knappen får resultatet None.

## Varför hänger det sig?
Räknar en händelsehanterare i tio sekunder kan loopen inte rita om fönstret eller ta emot klick. Allt fryser. Dela upp långa jobb eller lägg dem i en egen tråd.

::: Vad är rätt widget?
? Användaren ska välja en av fyra pizzor och ett valfritt antal av sex tillbehör.
En pizza: alternativen utesluter varandra.
Tillbehören: vilka som helst går att kombinera.
= Radioknappar för pizzan och kryssrutor för tillbehören.
:::

## Så att alla kan använda det
Tillräckligt stor text, god kontrast och knappar som säger vad de gör: ”Spara ändringar” i stället för ”OK”. Visa aldrig information bara med färg, eftersom många har svårt att skilja rött från grönt. Prova att styra hela programmet med tabbtangenten.

## Testa med riktiga människor
Ge någon en uppgift och var tyst. Säg inte ”klicka där”. Varje gång personen tvekar har gränssnittet ett problem, inte personen. Tre testare räcker långt för att hitta de värsta felen.

## Övning: skissa före kod
Rita ett fönster för att boka tvättstugan. Lista alla händelser och skriv en mening om vad varje hanterare ska göra. Vad ska hända om tiden redan är tagen?
