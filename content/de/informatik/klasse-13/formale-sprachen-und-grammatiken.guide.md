## Ein Satz, zwei Bedeutungen

„Der Mann sah die Frau mit dem Fernrohr.“ Wer hat das Fernrohr? Im Deutschen darf das offenbleiben. Eine Programmiersprache kann sich so etwas nicht leisten: Zu jedem Programmtext darf es nur **eine** Struktur geben. Darum beschreibt man sie mit Grammatiken und nicht mit Beispielen.

Formal besteht eine Grammatik aus vier Teilen: G = (N, T, P, S), also Nichtterminale, Terminale, Produktionen und Startsymbol. Gib in Klausuren immer alle vier an.

## Ableitungsbaum statt Pfeilkette

Bei den Regeln E → E + T | T und T → T · F | F und F → a | (E) entsteht für a + a · a dieser Baum:

!tree E(E(T(F(a))),+,T(T(F(a)),·,F(a))) | Das Malzeichen sitzt tiefer. Es bindet also stärker, ganz ohne zusätzliche Regel.

Die Priorität „Punkt vor Strich“ steckt damit in der Grammatik selbst. Schriebe man nur E → E + E | E · E | a, gäbe es zwei verschiedene Bäume für denselben Term. Eine solche Grammatik heißt **mehrdeutig**.

## Grammatiken konstruieren

::: Drei typische Muster
? Gib Regeln an für: a) mindestens ein a, danach beliebig viele b, b) gleich viele a wie danach b, c) Palindrome aus a und b.
a) S → aS | aB und B → bB | ε
b) S → aSb | ε
c) S → aSa | bSb | a | b | ε
= a) ist regulär, b) und c) sind nur kontextfrei
:::

Das Muster von b) und c): Links und rechts wächst **gleichzeitig** etwas, der Kern sitzt in der Mitte. Bei regulären Grammatiken wächst nur eine Seite.

## Die Chomsky-Hierarchie

| Typ | Regelform | Maschine |
| 3 | A → aB oder A → a | endlicher Automat |
| 2 | A → beliebig | Kellerautomat |
| 1 | rechts nie kürzer | Turingmaschine mit begrenztem Band |
| 0 | keine Einschränkung | Turingmaschine |

Typ 3 heißt regulär, Typ 2 kontextfrei, Typ 1 kontextsensitiv. Jede reguläre Sprache ist auch kontextfrei. Ob eine Sprache regulär ist, entscheidet nicht deine erste Grammatik, sondern ob es **irgendeine** reguläre dafür gibt.

## Reguläre Ausdrücke in der Praxis

```py
import re
muster = r"[A-ZÄÖÜ]{1,3}-[A-Z]{1,2} [1-9][0-9]{0,3}"
for k in ["M-AB 123", "HH-X 7", "B-ABC 12", "KA-LM 0815"]:
    print(k, bool(re.fullmatch(muster, k)))
---
M-AB 123 True
HH-X 7 True
B-ABC 12 False
KA-LM 0815 False
```

Der Ausdruck beschreibt ungefähr deutsche Autokennzeichen. Ob es das Kürzel wirklich gibt, prüft er nicht. Form und Bedeutung bleiben zweierlei.

## EBNF und Syntaxdiagramm

In der EBNF stehen geschweifte Klammern für beliebig oft und eckige für höchstens einmal:

> Zahl = ["-"] Ziffer &#123; Ziffer &#125; ["," Ziffer &#123; Ziffer &#125;] .

Im Syntaxdiagramm wird daraus eine Gleisanlage: Eine Schleife zurück bedeutet Wiederholung, eine Umfahrung bedeutet, dass man das Teil weglassen darf. Zum Prüfen fährst du mit dem Finger entlang.

## Beweisen, dass es nicht geht

Warum ist aⁿbⁿ nicht regulär? Angenommen, ein DEA mit k Zuständen erkennt sie. Nach a, aa, aaa … muss er spätestens beim (k + 1)-ten Wort in einem Zustand sein, in dem er schon war. Dann kann er zwei verschiedene Anzahlen von a nicht mehr unterscheiden und akzeptiert mit den passenden b auch ein falsches Wort. Dieses Schubfachargument ist der Kern des Pumping-Lemmas.

## Fallstricke

- „ε gehört zu jeder Sprache.“ Nur, wenn es sich ableiten lässt. <!--wrong-->
- Bei S → aSb | ab glauben, die Sprache enthalte das leere Wort. Das kürzeste ist ab. <!--wrong-->
- Einzelne Wörter testen und daraus schließen, dass die Grammatik stimmt. Du musst zeigen: alle gewünschten **und keine** anderen. <!--wrong-->
