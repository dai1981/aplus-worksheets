# -*- coding: utf-8 -*-
"""Polish pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
German words are not declined: a Polish noun comes before them (czasownik „helfen“, po spójniku „weil“).
The Polish output avoids the words ich, im, wie and mit, which the German check of de_b1_xl would flag."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "rodzaj męski", "feminin": "rodzaj żeński", "neutral": "rodzaj nijaki", "Plural": "liczba mnoga"}
GRG = {"maskulin": "rodzaju męskiego", "feminin": "rodzaju żeńskiego", "neutral": "rodzaju nijakiego", "Plural": "w liczbie mnogiej"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "zdrowie", "Arbeit": "praca", "Einkaufen": "zakupy", "Verkehr": "komunikacja", "Freizeit": "czas wolny",
         "Ämter und Behörden": "urzędy", "Schule und Kita": "szkoła i przedszkole", "Wohnen": "mieszkanie"}
DAY = {"Montag": "w poniedziałek", "Dienstag": "we wtorek", "Mittwoch": "w środę", "Donnerstag": "w czwartek", "Freitag": "w piątek",
       "Samstag": "w sobotę", "Sonntag": "w niedzielę"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"W tekście nie jest napisane \1, tylko: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"W tekście nie jest napisane \1, tylko: „\2“"),
    (r"Im Text steht: Q$", r"W tekście jest napisane: \1"),
    (r"Im Text steht: (.+)$", r"W tekście jest napisane: „\1“"),
    (r"^Richtig ist: Q", r"Poprawnie: \1"),
    (r"^Richtig ist: (.+)$", r"Poprawnie: „\1“"),
    (r"^Richtig: Q\.? ?", r"Poprawnie: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Do wszystkich życzeń pasuje tylko ogłoszenie \1."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Każde ogłoszenie nie pasuje w jednym punkcie."),
    (r"\b([A-E]): passt nicht zu Q\.", r"Ogłoszenie \1 nie pasuje do życzenia: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 W tym celu idziesz tu: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Można to zrobić w tym sklepie: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Właściwe jest tu miejsce „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Do tego życzenia pasuje dział \1."),
    (r"^Er ist in (.+?)\.$", r"Znajduje się: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Tylko „%s“ jest %s." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s jest napisane: %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s jest otwarte do godziny %s.00." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s jest otwarte do godziny %s.%s." % (cap(DAY[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 jest wyraźnie za."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 jest wyraźnie przeciw."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 jest za."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 jest przeciw."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 podaje jedną zaletę i jedną wadę i nie podejmuje decyzji."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 mówi, że nie ma jeszcze zdania."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 pisze: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Argumenty przeciw nie są dla tej osoby tak ważne."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Argumenty za nie przekonują tej osoby."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Żadna z trzech osób nie jest wyraźnie przeciw."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Żadna z trzech osób nie jest wyraźnie za."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Pasująca odpowiedź: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Pasuje: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formalnie: \1 (forma Sie, uprzejmie, bez języka potocznego)."),
    (r"^Q gehört zum Teil Q\.", r"Zdanie \1 należy do części \2."),
    (r"^Die Antwort Q passt zu Q\.", r"Odpowiedź \1 pasuje do: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Słowa %s, %s i %s należą do tematu „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Słowo %s należy do tematu „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"Stałe wyrażenie: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Forma Partizip II czasownika \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Czasownik \1 tworzy Perfekt z czasownikiem posiłkowym \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Forma Präteritum czasownika \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Forma Präteritum czasownika \1 w \2. osobie: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Znaczenie: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"W zdaniu głównym czasownik stoi na \1. miejscu."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Gdy na początku stoi \1, podmiot stoi po czasowniku; przedrostek \2 idzie na koniec."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Gdy na początku stoi \1, podmiot stoi po czasowniku."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"W zdaniu podrzędnym po słowie \1 odmieniony czasownik stoi na końcu: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Słowo \1 podaje przyczynę; czasownik stoi na końcu zdania podrzędnego."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Słowo \1 podaje przyczynę; potem jest zwykły szyk (podmiot – czasownik)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Słowo \1 podaje skutek; zaraz potem stoi czasownik."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Słowo \1 wyraża przeciwieństwo; potem jest zwykły szyk."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Słowo \1 wyraża przeciwieństwo; zaraz potem stoi czasownik."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Słowo \1 podaje przeszkodę (mimo że); czasownik stoi na końcu."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Rzeczownik, do którego odnosi się zaimek: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Podmiot w zdaniu względnym → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Dopełnienie w bierniku (Akkusativ) w zdaniu względnym: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Przyimek %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Przynależność → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Czasownik \1 łączy się z dopełnieniem w bierniku (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Rzeczownik \1 należy do deklinacji słabej (-n): w bierniku i celowniku \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Po wyrażeniu \1 bezokolicznik stoi z \2 (przy czasownikach rozdzielnych między przedrostkiem a czasownikiem)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Po wyrażeniu \1 bezokolicznik stoi z \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Po czasownikach modalnych (oraz \1) bezokolicznik stoi bez \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Po czasowniku \1 bezokolicznik stoi na końcu."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Strona bierna z czasownikiem modalnym: czasownik modalny + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Strona bierna w czasie Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Strona bierna w czasie teraźniejszym: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Strona bierna w czasie Perfekt: sein + Partizip II + \1 (nie \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Rzeczownik %s jest %s → „%s“." % (m.group(1), GRG[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Rzeczownik %s jest %s: „%s“." % (m.group(1), GRG[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Rzeczownik %s jest %s → „%s“" % (m.group(1), GRG[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 łączy się z celownikiem (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Zaimek zwrotny w bierniku (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Zaimek zwrotny w celowniku (Dativ), bo jest już dopełnienie w bierniku: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Pytanie o rzecz przy przyimku \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Po stopniu wyższym (Komparativ) stoi \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Słowo \1 zapowiada zdanie z „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Czasownik stoi na końcu → zdanie podrzędne ze słowem \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II czasownika \1 + bezokolicznik"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt z \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt z \2"),
    (r"^Perfekt von (\w+)", r"Perfekt czasownika „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ to czasownik rozdzielny: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ to czasownik rozdzielny"),
    (r"^Q ist Plural", r"\1 to liczba mnoga"),
])

FUN = {"Sie laden jemanden ein": "Zapraszasz kogoś", "Sie nehmen eine Einladung an": "Przyjmujesz zaproszenie",
       "Sie sagen eine Einladung ab": "Odrzucasz zaproszenie", "Sie entschuldigen sich": "Przepraszasz",
       "Sie bitten jemanden um etwas": "Prosisz kogoś o coś", "Sie beschweren sich": "Składasz reklamację",
       "Sie möchten einen Termin verschieben": "Chcesz przełożyć termin", "Sie machen einen Vorschlag": "Składasz propozycję",
       "Sie sind derselben Meinung": "Masz to samo zdanie", "Sie sind anderer Meinung": "Masz inne zdanie", "Sie sagen Ihre Meinung": "Wyrażasz swoją opinię",
       "Sie haben etwas nicht verstanden": "Czegoś nie rozumiesz", "Sie bedanken sich": "Dziękujesz",
       "Sie gratulieren": "Składasz komuś gratulacje", "Sie möchten Informationen": "Chcesz uzyskać informacje"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "przed południem", "nachmittags": "po południu", "abends": "wieczorem", "am Wochenende": "w weekend"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Pasuje: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"W tekście brakuje: \1 – na przykład: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Do adresata „%s“ pisze się %s: %s." % (m.group(1), "formalnie" if m.group(2) == "formell" else "nieformalnie", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("List formalny" if m.group(1) == "Formeller" else "List nieformalny", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s łączy się tu z przypadkiem %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s łączy się z przypadkiem %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s łączy się tu z przypadkiem %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ znaczy: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ znaczy: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Tylko „%s“ odbywa się %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "obowiązek / konieczność", "Fähigkeit / Möglichkeit": "umiejętność / możliwość",
         "Erlaubnis oder Verbot (mit nicht)": "pozwolenie albo (z „nicht“) zakaz", "Wunsch / Plan": "chęć / plan",
         "Auftrag von einer anderen Person": "polecenie od innej osoby"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Znaczenie: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 znaczy: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"Stałe wyrażenie: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Porównanie przez \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 To jest „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (przeciwieństwa)."),
])

PRAES = {"Einleitung": "wprowadzenie", "Gliederung": "plan", "eigene Erfahrung": "własne doświadczenie",
         "Situation im Heimatland": "sytuacja w twoim kraju", "Vor- und Nachteile": "zalety i wady", "Schluss": "zakończenie"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "warunek", "Wunsch": "życzenie", "Folge": "skutek", "Vergangenheit": "przeszłość", "Bitte": "uprzejma prośba", "Rat": "rada", "Pflicht": "obowiązek"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Tryb rozkazujący w formie Sie: bezokolicznik + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Tryb rozkazujący w formie du: bez \1 i bez końcówki -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s łączy się %sz przypadkiem %s: %s" % (m.group(1), {"immer ": "zawsze ", "hier ": "tu ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s łączy się %sz przypadkiem %s: „%s“." % (m.group(1), {"immer ": "zawsze ", "hier ": "tu ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Poprawnie: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "Zdanie %s należy do części „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"W tekście o „\1“ jest napisane: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"W tekście jest napisane: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"W mianowniku (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Ze słowem \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"W rzeczownikach złożonych rodzajnik zależy od ostatniego słowa: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ znaczy: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Czasownik stoi na końcu → zdanie podrzędne ze spójnikiem „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Po czasowniku „möchte“ bezokolicznik stoi na końcu."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Zdanie podrzędne, podmiot „die Heizung“ → 3. osoba liczby pojedynczej"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II w czasie przeszłym: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II czasownika „können“ + bezokolicznik"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Po wyrażeniu „Lust haben“ bezokolicznik z „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Czasownik modalny w formie Konjunktiv II + bezokolicznik"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ to czasownik rozdzielny: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Forma Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Forma Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Zaimek względny, liczba mnoga, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Czasownik modalny + bezokolicznik bez „zu“"),
    ("Inhalt einer Mitteilung → dass", "Treść wiadomości → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Pytanie zależne typu tak/nie → „ob“"),
    ("Vergleich: lauter als sonst", "Porównanie: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Przyszłość → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Uprzejma prośba → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Uprzejma prośba: „würde“ + bezokolicznik"),
    ("prädikatives Adjektiv ohne Endung", "Przymiotnik po czasowniku nie ma końcówki"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, rzeczownik „Klasse“ jest rodzaju żeńskiego"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Czas przyszły: „ich werde“ + bezokolicznik"),
    ("„Monat“ ist maskulin → letzten Monat", "Rzeczownik „Monat“ jest rodzaju męskiego → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + godzina = od tej godziny"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Przyczyna + czasownik na końcu"),
    ("Nebensatz, Verb am Ende", "Zdanie podrzędne, czasownik na końcu"),
    ("Modalverb + Infinitiv", "Czasownik modalny + bezokolicznik"),
    ("Vergleich → Komparativ", "Porównanie → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Pytanie o sposób → „wie“"),
    ("Sie-Form, Präsens", "Forma Sie, czas teraźniejszy"),
    ("Inhalt → dass", "Treść → „dass“"),
    ("Bedingung → wenn", "Warunek → „wenn“"),
    ("Gegensatz → obwohl", "Przeciwieństwo → „obwohl“"),
    ("Grund → weil", "Przyczyna → „weil“"),
    ("Preis → wie viel", "Cena → „wie viel“"),
    ("Uhrzeit → „um“", "Godzina → „um“"),
    ("Uhrzeit → um", "Godzina → „um“"),
    ("Verb am Ende → weil", "Czasownik na końcu → „weil“"),
    ("Zukunft → morgen", "Przyszłość → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt z „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt z „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt z „sein“"),
    ("Perfekt von ankommen", "Perfekt czasownika „ankommen“"),
    ("Perfekt von bekommen", "Perfekt czasownika „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ to czasownik rozdzielny"),
    ("Adverb: besonders", "Przysłówek: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ to liczba mnoga"),
    ("„ich“ + Modalverb", "„ich“ + czasownik modalny"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + bezokolicznik"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = na końcu"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Co pasuje do luki (\1)?"),
    (r"Was passt in die Lücke\?", r"Co pasuje do luki?"),
    (r"Welche Wörter passen in die Lücken\?", r"Jakie słowa pasują do luk?"),
    (r"Welche Anzeige passt\?", r"Które ogłoszenie pasuje?"),
    (r"Was steht im Text\?", r"Co jest napisane w tekście?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Czego <b>nie ma</b> w tekście?"),
    (r"Was steht nicht im Text\?", r"Czego nie ma w tekście?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Które słowo nie pasuje do pozostałych?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Do jakiego tematu pasuje słowo \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Do której części prezentacji pasuje zdanie \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Które zdanie pasuje do części <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Co \1 o tym sądzi?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Jaki argument podaje \1?"),
    (r"Wer ist dagegen\?", r"Kto jest przeciw?"),
    (r"Wer ist dafür\?", r"Kto jest za?"),
    (r"Wozu benutzt man diesen Satz\?", r"Do czego służy to zdanie?"),
    (r"Was sagen oder schreiben Sie\?", r"Co mówisz albo piszesz?"),
    (r"Was antworten Sie\?", r"Co odpowiadasz?"),
    (r"Welcher Satz ist richtig\?", r"Które zdanie jest poprawne?"),
    (r"Welcher Satz passt\?", r"Które zdanie pasuje?"),
    (r"Welcher Gruß passt am Ende\?", r"Jakie zakończenie pasuje na końcu?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Które zdanie pasuje do listu <b>formalnego</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Które zdanie pasuje do <b>nieformalnego</b> e-maila do adresata „\1“?"),
    (r"Welche Anrede passt\?", r"Jaki zwrot na początek pasuje?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Którego punktu treści jeszcze brakuje?"),
    (r"^Aufgabe:", r"Zadanie:"),
    (r"Wohin gehen Sie\?", r"Dokąd idziesz?"),
    (r"In welchen Raum gehen Sie\?", r"Do którego pomieszczenia idziesz?"),
    (r"Ergänzen Sie das Perfekt:", r"Uzupełnij formą Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Uzupełnij formą Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Uzupełnij stroną bierną:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Uzupełnij formą Genitiv (właściciel: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Uzupełnij formą Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Która forma Partizip II pasuje?"),
    (r"Welches Relativpronomen passt\?", r"Który zaimek względny pasuje?"),
    (r"Welches Reflexivpronomen passt\?", r"Który zaimek zwrotny pasuje?"),
    (r"Welches Modalverb passt\?", r"Który czasownik modalny pasuje?"),
    (r"Welches Fragewort passt\?", r"Który zaimek pytający pasuje?"),
    (r"Welche Präposition passt\?", r"Który przyimek pasuje?"),
    (r"Welcher Artikel passt\?", r"Który rodzajnik pasuje?"),
    (r"Welche Endung ist richtig\?", r"Która końcówka jest poprawna?"),
    (r"Welche Form passt\?", r"Która forma pasuje?"),
    (r"Welches Verb passt\?", r"Który czasownik pasuje?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Które słowo ma (prawie) takie samo znaczenie jak \1?"),
    (r"Welches Wort passt\?", r"Które słowo pasuje?"),
    (r"Was passt\?", r"Co pasuje?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Ogłoszenie A", "Anzeige B": "Ogłoszenie B", "Anzeige C": "Ogłoszenie C", "Anzeige D": "Ogłoszenie D", "Keine Anzeige passt.": "Żadne ogłoszenie nie pasuje.",
      "niemand": "nikt", "Er ist dafür.": "Jest za.", "Er ist dagegen.": "Jest przeciw.", "Er ist noch unentschieden.": "Jeszcze nie zdecydował.",
      "Er sieht Vor- und Nachteile.": "Widzi zalety i wady.", "Sie ist dafür.": "Jest za.", "Sie ist dagegen.": "Jest przeciw.",
      "Sie ist noch unentschieden.": "Jeszcze nie zdecydowała.", "Sie sieht Vor- und Nachteile.": "Widzi zalety i wady."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "określony", "unbestimmter": "nieokreślony"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: godz. %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "Rodzajnik %s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Ten sam podmiot w obu częściach → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Różne podmioty → \1 + zdanie podrzędne."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 wyraża równość."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Znaczenie: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
