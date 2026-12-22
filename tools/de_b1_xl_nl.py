# -*- coding: utf-8 -*-
"""Dutch pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Dutch noun comes before a German word (het werkwoord „helfen“, het voegwoord „weil“). The reader is "je".
Dutch shares some short words with German (die, er, als, wie, hier, man): ALLOW lets them through. Never write "Uhr" (write "om 18.00")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "mannelijk", "feminin": "vrouwelijk", "neutral": "onzijdig", "Plural": "meervoud"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "gezondheid", "Arbeit": "werk", "Einkaufen": "boodschappen", "Verkehr": "vervoer", "Freizeit": "vrije tijd",
         "Ämter und Behörden": "instanties", "Schule und Kita": "school en kinderopvang", "Wohnen": "wonen"}
DAY = {"Montag": "maandag", "Dienstag": "dinsdag", "Mittwoch": "woensdag", "Donnerstag": "donderdag", "Freitag": "vrijdag",
       "Samstag": "zaterdag", "Sonntag": "zondag"}
DAYN = {k: "op " + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"In de tekst staat niet \1, maar: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"In de tekst staat niet \1, maar: „\2“"),
    (r"Im Text steht: Q$", r"In de tekst staat: \1"),
    (r"Im Text steht: (.+)$", r"In de tekst staat: „\1“"),
    (r"^Richtig ist: Q", r"Het juiste antwoord: \1"),
    (r"^Richtig ist: (.+)$", r"Het juiste antwoord: „\1“"),
    (r"^Richtig: Q\.? ?", r"Het juiste antwoord: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Alleen advertentie \1 past bij alle wensen."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Elke advertentie klopt op één punt niet."),
    (r"\b([A-E]): passt nicht zu Q\.", r"Advertentie \1 past niet bij deze wens: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Daarvoor ga je naar: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Dat kan in deze winkel: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 De afdeling „\2“ is verantwoordelijk: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Voor deze wens is de afdeling \1 juist."),
    (r"^Er ist in (.+?)\.$", r"Het is te vinden in: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Alleen „%s“ is %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s staat er: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s is het open tot %s.00." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s is het open tot %s.%s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 is duidelijk voor."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 is duidelijk tegen."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 is voor."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 is tegen."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 noemt een voordeel en een nadeel en kiest niet."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 zegt nog niet besloten te hebben."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 schrijft: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"De tegenargumenten wegen voor deze persoon niet zwaar."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"De argumenten voor overtuigen deze persoon niet."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Geen van de drie personen is duidelijk tegen."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Geen van de drie personen is duidelijk voor."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Een passend antwoord: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Passend: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formeel: \1 (vorm Sie, beleefd, zonder spreektaal)."),
    (r"^Q gehört zum Teil Q\.", r"De zin \1 hoort bij het deel \2."),
    (r"^Die Antwort Q passt zu Q\.", r"Het antwoord \1 past bij: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "De woorden %s, %s en %s horen bij het thema „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Het woord %s hoort bij het thema „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"De vaste verbinding: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Het Partizip II van het werkwoord \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Het werkwoord \1 vormt het Perfekt met het hulpwerkwoord \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum van het werkwoord \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Het Präteritum van het werkwoord \1 in persoon \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Betekenis: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"In de hoofdzin staat de persoonsvorm op plaats \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Staat \1 vooraan, dan komt het onderwerp na de persoonsvorm; het voorvoegsel \2 gaat naar het eind."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Staat \1 vooraan, dan komt het onderwerp na de persoonsvorm."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"In de bijzin met \1 staat de persoonsvorm aan het eind: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Het woord \1 geeft een reden; de persoonsvorm gaat naar het eind van de bijzin."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Het woord \1 geeft een reden; daarna komt de gewone volgorde (onderwerp – persoonsvorm)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Het woord \1 geeft een gevolg; direct daarna komt de persoonsvorm."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Het woord \1 geeft een tegenstelling; daarna komt de gewone volgorde."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Het woord \1 geeft een tegenstelling; direct daarna komt de persoonsvorm."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Het woord \1 geeft een toegeving (hoewel); de persoonsvorm gaat naar het eind."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Het antecedent: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Onderwerp van de betrekkelijke bijzin → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Lijdend voorwerp in de accusatief (Akkusativ) in de betrekkelijke bijzin: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Voorzetsel %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Bezit → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Het werkwoord \1 heeft een lijdend voorwerp in de accusatief (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Het zelfstandig naamwoord \1 hoort bij de zwakke verbuiging (-n): in de accusatief en de datief \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Na \1 komt de infinitief met \2 (bij scheidbare werkwoorden tussen het voorvoegsel en het werkwoord)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Na \1 komt de infinitief met \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Na modale werkwoorden (en na \1) komt de infinitief zonder \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Na het werkwoord \1 gaat de infinitief naar het eind."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Lijdende vorm met een modaal werkwoord: modaal werkwoord + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Lijdende vorm in het Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Lijdende vorm in de tegenwoordige tijd: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Lijdende vorm in het Perfekt: sein + Partizip II + \1 (en niet \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Het zelfstandig naamwoord %s is %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Het zelfstandig naamwoord %s is %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Het zelfstandig naamwoord %s is %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 krijgt de datief (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Wederkerend voornaamwoord in de accusatief (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Wederkerend voornaamwoord in de datief (Dativ), omdat er al een lijdend voorwerp in de accusatief is: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Vraag naar een zaak met het voorzetsel \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Na de vergrotende trap (Komparativ) gebruik je \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Het woord \1 verwijst vooruit naar de zin met „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"De persoonsvorm staat aan het eind → bijzin met \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II van het werkwoord \1 + infinitief"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt met \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt met \2"),
    (r"^Perfekt von (\w+)", r"Perfekt van het werkwoord „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ is een scheidbaar werkwoord: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ is een scheidbaar werkwoord"),
    (r"^Q ist Plural", r"\1 staat in het meervoud"),
])

FUN = {"Sie laden jemanden ein": "Je nodigt iemand uit", "Sie nehmen eine Einladung an": "Je neemt een uitnodiging aan",
       "Sie sagen eine Einladung ab": "Je slaat een uitnodiging af", "Sie entschuldigen sich": "Je biedt je excuses aan",
       "Sie bitten jemanden um etwas": "Je vraagt iemand om iets", "Sie beschweren sich": "Je klaagt",
       "Sie möchten einen Termin verschieben": "Je wilt een afspraak verzetten", "Sie machen einen Vorschlag": "Je doet een voorstel",
       "Sie sind derselben Meinung": "Je bent het eens", "Sie sind anderer Meinung": "Je bent het niet eens", "Sie sagen Ihre Meinung": "Je geeft je mening",
       "Sie haben etwas nicht verstanden": "Je hebt iets niet begrepen", "Sie bedanken sich": "Je bedankt",
       "Sie gratulieren": "Je feliciteert", "Sie möchten Informationen": "Je wilt informatie"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "’s ochtends", "nachmittags": "’s middags", "abends": "’s avonds", "am Wochenende": "in het weekend"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Passend: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"In de tekst ontbreekt: \1 – bijvoorbeeld: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Aan „%s“ schrijf je %s: %s." % (m.group(1), "formeel" if m.group(2) == "formell" else "informeel", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Formele brief" if m.group(1) == "Formeller" else "Informele brief", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s krijgt hier de naamval %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s krijgt de naamval %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s krijgt hier de naamval %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ betekent: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ betekent: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Alleen „%s“ vindt %s plaats." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "plicht / noodzaak", "Fähigkeit / Möglichkeit": "vermogen / mogelijkheid",
         "Erlaubnis oder Verbot (mit nicht)": "toestemming of (met „nicht“) verbod", "Wunsch / Plan": "wens / plan",
         "Auftrag von einer anderen Person": "opdracht van iemand anders"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Betekenis: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 betekent: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"De vaste verbinding: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Vergelijking met \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Het gaat om „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (tegenstellingen)."),
])

PRAES = {"Einleitung": "inleiding", "Gliederung": "opbouw", "eigene Erfahrung": "eigen ervaring",
         "Situation im Heimatland": "situatie in je land", "Vor- und Nachteile": "voor- en nadelen", "Schluss": "slot"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden|die|er|als|wie|hier|man)\b")
KONJ = {"Bedingung": "voorwaarde", "Wunsch": "wens", "Folge": "gevolg", "Vergangenheit": "verleden", "Bitte": "beleefd verzoek", "Rat": "advies", "Pflicht": "plicht"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Gebiedende wijs met Sie: infinitief + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Gebiedende wijs met du: zonder \1 en zonder de uitgang -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s krijgt %sde naamval %s: %s" % (m.group(1), {"immer ": "altijd ", "hier ": "hier ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s krijgt %sde naamval %s: „%s“." % (m.group(1), {"immer ": "altijd ", "hier ": "hier ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Het juiste antwoord: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "De zin %s hoort bij het deel „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Over „\1“ staat in de tekst: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"In de tekst staat: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"In de nominatief (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Met \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Bij samenstellingen bepaalt het laatste woord het lidwoord: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ betekent: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "De persoonsvorm staat aan het eind → bijzin met het voegwoord „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Na het werkwoord „möchte“ gaat de infinitief naar het eind."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Bijzin, onderwerp „die Heizung“ → derde persoon enkelvoud"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II in het verleden: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II van het werkwoord „können“ + infinitief"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Na „Lust haben“ een infinitief met „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Modaal werkwoord in de Konjunktiv II + infinitief"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ is een scheidbaar werkwoord: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Vorm Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Vorm Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Betrekkelijk voornaamwoord, meervoud, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Modaal werkwoord + infinitief zonder „zu“"),
    ("Inhalt einer Mitteilung → dass", "Inhoud van een bericht → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Indirecte ja/nee-vraag → „ob“"),
    ("Vergleich: lauter als sonst", "Vergelijking: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Toekomst → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Beleefd verzoek → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Beleefd verzoek: „würde“ + infinitief"),
    ("prädikatives Adjektiv ohne Endung", "Een bijvoeglijk naamwoord na het werkwoord (predicatief) krijgt geen uitgang"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, het zelfstandig naamwoord „Klasse“ is vrouwelijk"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinitief"),
    ("„Monat“ ist maskulin → letzten Monat", "Het zelfstandig naamwoord „Monat“ is mannelijk → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + tijdstip = vanaf dat tijdstip"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Reden + persoonsvorm aan het eind"),
    ("Nebensatz, Verb am Ende", "Bijzin, persoonsvorm aan het eind"),
    ("Modalverb + Infinitiv", "Modaal werkwoord + infinitief"),
    ("Vergleich → Komparativ", "Vergelijking → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Vraag naar de manier → „wie“"),
    ("Sie-Form, Präsens", "Vorm Sie, tegenwoordige tijd"),
    ("Inhalt → dass", "Inhoud → „dass“"),
    ("Bedingung → wenn", "Voorwaarde → „wenn“"),
    ("Gegensatz → obwohl", "Tegenstelling → „obwohl“"),
    ("Grund → weil", "Reden → „weil“"),
    ("Preis → wie viel", "Prijs → „wie viel“"),
    ("Uhrzeit → „um“", "Tijdstip → „um“"),
    ("Uhrzeit → um", "Tijdstip → „um“"),
    ("Verb am Ende → weil", "Persoonsvorm aan het eind → „weil“"),
    ("Zukunft → morgen", "Toekomst → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt met „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt met „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt met „sein“"),
    ("Perfekt von ankommen", "Perfekt van het werkwoord „ankommen“"),
    ("Perfekt von bekommen", "Perfekt van het werkwoord „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ is een scheidbaar werkwoord"),
    ("Adverb: besonders", "Bijwoord: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ staat in het meervoud"),
    ("„ich“ + Modalverb", "„ich“ + modaal werkwoord"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitief"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = aan het eind"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Wat past in gat (\1)?"),
    (r"Was passt in die Lücke\?", r"Wat past in het gat?"),
    (r"Welche Wörter passen in die Lücken\?", r"Welke woorden passen in de gaten?"),
    (r"Welche Anzeige passt\?", r"Welke advertentie past?"),
    (r"Was steht im Text\?", r"Wat staat er in de tekst?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Wat staat <b>niet</b> in de tekst?"),
    (r"Was steht nicht im Text\?", r"Wat staat niet in de tekst?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Welk woord past niet bij de andere?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Bij welk thema hoort het woord \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Bij welk deel van een presentatie hoort de zin \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Welke zin past bij het deel <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Wat vindt \1 daarvan?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Welk argument noemt \1?"),
    (r"Wer ist dagegen\?", r"Wie is tegen?"),
    (r"Wer ist dafür\?", r"Wie is voor?"),
    (r"Wozu benutzt man diesen Satz\?", r"Waarvoor gebruik je deze zin?"),
    (r"Was sagen oder schreiben Sie\?", r"Wat zeg of schrijf je?"),
    (r"Was antworten Sie\?", r"Wat antwoord je?"),
    (r"Welcher Satz ist richtig\?", r"Welke zin is juist?"),
    (r"Welcher Satz passt\?", r"Welke zin past?"),
    (r"Welcher Gruß passt am Ende\?", r"Welke afsluiting past?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Welke zin past in een <b>formele</b> brief?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Welke zin past in een <b>informele</b> e-mail aan „\1“?"),
    (r"Welche Anrede passt\?", r"Welke aanhef past?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Welk inhoudspunt ontbreekt nog?"),
    (r"^Aufgabe:", r"Opdracht:"),
    (r"Wohin gehen Sie\?", r"Waar ga je naartoe?"),
    (r"In welchen Raum gehen Sie\?", r"Naar welke ruimte ga je?"),
    (r"Ergänzen Sie das Perfekt:", r"Vul aan in het Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Vul aan in het Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Vul aan in de lijdende vorm:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Vul aan in de Genitiv (bezitter: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Vul aan in de Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Welk Partizip II past?"),
    (r"Welches Relativpronomen passt\?", r"Welk betrekkelijk voornaamwoord past?"),
    (r"Welches Reflexivpronomen passt\?", r"Welk wederkerend voornaamwoord past?"),
    (r"Welches Modalverb passt\?", r"Welk modaal werkwoord past?"),
    (r"Welches Fragewort passt\?", r"Welk vraagwoord past?"),
    (r"Welche Präposition passt\?", r"Welk voorzetsel past?"),
    (r"Welcher Artikel passt\?", r"Welk lidwoord past?"),
    (r"Welche Endung ist richtig\?", r"Welke uitgang is juist?"),
    (r"Welche Form passt\?", r"Welke vorm past?"),
    (r"Welches Verb passt\?", r"Welk werkwoord past?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Welk woord betekent (bijna) hetzelfde als \1?"),
    (r"Welches Wort passt\?", r"Welk woord past?"),
    (r"Was passt\?", r"Wat past?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Advertentie A", "Anzeige B": "Advertentie B", "Anzeige C": "Advertentie C", "Anzeige D": "Advertentie D", "Keine Anzeige passt.": "Geen advertentie past.",
      "niemand": "niemand", "Er ist dafür.": "Hij is voor.", "Er ist dagegen.": "Hij is tegen.", "Er ist noch unentschieden.": "Hij heeft nog niet besloten.",
      "Er sieht Vor- und Nachteile.": "Hij ziet voor- en nadelen.", "Sie ist dafür.": "Zij is voor.", "Sie ist dagegen.": "Zij is tegen.",
      "Sie ist noch unentschieden.": "Zij heeft nog niet besloten.", "Sie sieht Vor- und Nachteile.": "Zij ziet voor- en nadelen."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "bepaald", "unbestimmter": "onbepaald"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: %s uur." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s lidwoord, %s, %s: %s." % (cap(ART[m.group(1)]), CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Hetzelfde onderwerp in beide delen → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Verschillende onderwerpen → \1 + bijzin."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 drukt gelijkheid uit."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Betekenis: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
