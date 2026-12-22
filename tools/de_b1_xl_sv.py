# -*- coding: utf-8 -*-
"""Swedish pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Swedish noun comes before a German word (verbet „helfen“, subjunktionen „weil“). The reader is "du".
Swedish uses ä and ö, so this pack sets its own GERMAN check (ü, ß and German words; not den, dem, man, er).
Never write "Uhr" (write "kl. 18.00")."""
import re

T = r"(\u2060\d+\u2060)"

GERMAN = re.compile(r"[üßÜ]|\b(der|die|das|des|ist|sind|nicht|und|oder|mit|steht|stehen|ein|eine|einen|einem|einer|im|zu|auf|von|"
                    r"sich|Sie|ich|wir|es|werden|wird|wurde|passt|passen|richtig|falsch|Richtig|Falsch|nach|kommt|heißt|bei|aus|als|wie|"
                    r"Satz|Nomen|Artikel|bestimmter|unbestimmter|Uhr|Stock|Subjekte?|zeigt|Nebensatz|Bedeutung|beiden|nur|auch|noch|schon|hier|dort|kann|muss|soll|haben|sein|Wort|Antwort|Thema|gehört|gehören)\b")


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "maskulinum", "feminin": "femininum", "neutral": "neutrum", "Plural": "plural"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "hälsa", "Arbeit": "arbete", "Einkaufen": "inköp", "Verkehr": "trafik", "Freizeit": "fritid",
         "Ämter und Behörden": "myndigheter", "Schule und Kita": "skola och förskola", "Wohnen": "boende"}
DAY = {"Montag": "måndag", "Dienstag": "tisdag", "Mittwoch": "onsdag", "Donnerstag": "torsdag", "Freitag": "fredag",
       "Samstag": "lördag", "Sonntag": "söndag"}
DAYN = {k: "på " + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"I texten står inte \1 utan: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"I texten står inte \1 utan: „\2“"),
    (r"Im Text steht: Q$", r"I texten står: \1"),
    (r"Im Text steht: (.+)$", r"I texten står: „\1“"),
    (r"^Richtig ist: Q", r"Rätt svar: \1"),
    (r"^Richtig ist: (.+)$", r"Rätt svar: „\1“"),
    (r"^Richtig: Q\.? ?", r"Rätt svar: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Bara annons \1 passar alla önskemål."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Varje annons stämmer inte på en punkt."),
    (r"\b([A-E]): passt nicht zu Q\.", r"Annons \1 passar inte det här önskemålet: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Då går du till: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Det går i den här butiken: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Avdelningen „\2“ ansvarar för det: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"För det här önskemålet är avdelningen \1 rätt."),
    (r"^Er ist in (.+?)\.$", r"Det finns här: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Bara „%s“ är %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s står det: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s är det öppet till kl. %s.00." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s är det öppet till kl. %s.%s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 är tydligt för."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 är tydligt emot."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 är för."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 är emot."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 nämner en fördel och en nackdel och tar inte ställning."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 säger att beslutet inte är fattat än."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 skriver: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Motargumenten väger inte tungt för den här personen."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Argumenten för övertygar inte den här personen."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Ingen av de tre personerna är tydligt emot."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Ingen av de tre personerna är tydligt för."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Ett passande svar: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Passar: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formellt: \1 (formen Sie, artigt, utan vardagsspråk)."),
    (r"^Q gehört zum Teil Q\.", r"Meningen \1 hör till delen \2."),
    (r"^Die Antwort Q passt zu Q\.", r"Svaret \1 passar till: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Orden %s, %s och %s hör till temat „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Ordet %s hör till temat „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"Det fasta uttrycket: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Perfekt particip (Partizip II) av verbet \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Verbet \1 bildar perfekt med hjälpverbet \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Preteritum av verbet \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Preteritum av verbet \1 i person \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Betydelse: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"I en huvudsats står det böjda verbet på plats \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Står \1 först kommer subjektet efter verbet; partikeln \2 hamnar sist."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Står \1 först kommer subjektet efter verbet."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"I bisatsen med \1 står det böjda verbet sist: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Ordet \1 anger ett skäl; det böjda verbet hamnar sist i bisatsen."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Ordet \1 anger ett skäl; därefter kommer vanlig ordföljd (subjekt – verb)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Ordet \1 anger en följd; direkt därefter kommer det böjda verbet."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Ordet \1 anger en motsättning; därefter kommer vanlig ordföljd."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Ordet \1 anger en motsättning; direkt därefter kommer det böjda verbet."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Ordet \1 anger ett medgivande (fast, trots att); det böjda verbet hamnar sist."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Korrelatet: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Subjekt i relativsatsen → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Objekt i ackusativ (Akkusativ) i relativsatsen: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Prepositionen %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Ägande → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Verbet \1 har ett objekt i ackusativ (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Substantivet \1 böjs med -n (svag böjning): i ackusativ och dativ \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Efter \1 kommer infinitiv med \2 (vid partikelverb mellan partikeln och verbet)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Efter \1 kommer infinitiv med \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Efter modalverb (och efter \1) kommer infinitiv utan \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Efter verbet \1 hamnar infinitiven sist."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Passiv med modalverb: modalverb + perfekt particip + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Passiv i preteritum: „\1“ + perfekt particip."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Passiv i presens: „\1“ + perfekt particip."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Passiv i perfekt: sein + perfekt particip + \1 (och inte \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Substantivet %s är %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Substantivet %s är %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Substantivet %s är %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 styr dativ (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Reflexivt pronomen i ackusativ (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Reflexivt pronomen i dativ (Dativ), eftersom det redan finns ett objekt i ackusativ: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Fråga efter en sak med prepositionen \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Efter komparativ (Komparativ) använder du \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Ordet \1 pekar fram mot satsen med „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Det böjda verbet står sist → bisats med \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II av verbet \1 + infinitiv"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → perfekt med \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → perfekt med \2"),
    (r"^Perfekt von (\w+)", r"Perfekt av verbet „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ är ett partikelverb: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ är ett partikelverb"),
    (r"^Q ist Plural", r"\1 står i plural"),
])

FUN = {"Sie laden jemanden ein": "Du bjuder in någon", "Sie nehmen eine Einladung an": "Du tackar ja till en inbjudan",
       "Sie sagen eine Einladung ab": "Du tackar nej till en inbjudan", "Sie entschuldigen sich": "Du ber om ursäkt",
       "Sie bitten jemanden um etwas": "Du ber någon om något", "Sie beschweren sich": "Du klagar",
       "Sie möchten einen Termin verschieben": "Du vill flytta en tid", "Sie machen einen Vorschlag": "Du ger ett förslag",
       "Sie sind derselben Meinung": "Du håller med", "Sie sind anderer Meinung": "Du håller inte med", "Sie sagen Ihre Meinung": "Du säger din åsikt",
       "Sie haben etwas nicht verstanden": "Du har inte förstått något", "Sie bedanken sich": "Du tackar",
       "Sie gratulieren": "Du gratulerar", "Sie möchten Informationen": "Du vill ha information"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "på förmiddagen", "nachmittags": "på eftermiddagen", "abends": "på kvällen", "am Wochenende": "på helgen"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Passar: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"I texten saknas: \1 – till exempel: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Till „%s“ skriver du %s: %s." % (m.group(1), "formellt" if m.group(2) == "formell" else "informellt", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Formellt brev" if m.group(1) == "Formeller" else "Informellt brev", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s styr här kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s styr kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s styr här kasus %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ betyder: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ betyder: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Bara „%s“ äger rum %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "plikt / nödvändighet", "Fähigkeit / Möglichkeit": "förmåga / möjlighet",
         "Erlaubnis oder Verbot (mit nicht)": "tillstånd eller (med „nicht“) förbud", "Wunsch / Plan": "önskan / plan",
         "Auftrag von einer anderen Person": "uppdrag från någon annan"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Betydelse: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 betyder: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"Det fasta uttrycket: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Jämförelse med \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Det handlar om „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (motsatser)."),
])

PRAES = {"Einleitung": "inledning", "Gliederung": "disposition", "eigene Erfahrung": "egen erfarenhet",
         "Situation im Heimatland": "situationen i ditt land", "Vor- und Nachteile": "för- och nackdelar", "Schluss": "avslutning"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "villkor", "Wunsch": "önskan", "Folge": "följd", "Vergangenheit": "det förflutna", "Bitte": "artig förfrågan", "Rat": "råd", "Pflicht": "plikt"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Imperativ med Sie: infinitiv + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Imperativ med du: utan \1 och utan ändelsen -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s styr %skasus %s: %s" % (m.group(1), {"immer ": "alltid ", "hier ": "här ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s styr %skasus %s: „%s“." % (m.group(1), {"immer ": "alltid ", "hier ": "här ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Rätt svar: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "Meningen %s hör till delen „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Om „\1“ står i texten: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"I texten står: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"I nominativ (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Med \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"I sammansättningar bestämmer det sista ordet artikeln: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ betyder: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Det böjda verbet står sist → bisats med subjunktionen „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Efter verbet „möchte“ hamnar infinitiven sist."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Bisats, subjektet „die Heizung“ → tredje person singular"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II i det förflutna: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II av verbet „können“ + infinitiv"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Efter „Lust haben“ infinitiv med „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Modalverb i Konjunktiv II + infinitiv"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ är ett partikelverb: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Formen Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Formen Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Relativpronomen, plural, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Modalverb + infinitiv utan „zu“"),
    ("Inhalt einer Mitteilung → dass", "Innehållet i ett meddelande → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Indirekt ja/nej-fråga → „ob“"),
    ("Vergleich: lauter als sonst", "Jämförelse: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Framtid → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Artig förfrågan → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Artig förfrågan: „würde“ + infinitiv"),
    ("prädikatives Adjektiv ohne Endung", "Ett adjektiv efter verbet (predikativt) får ingen ändelse"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, substantivet „Klasse“ är femininum"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinitiv"),
    ("„Monat“ ist maskulin → letzten Monat", "Substantivet „Monat“ är maskulinum → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + perfekt particip"),
    ("ab + Uhrzeit = von … an", "„ab“ + klockslag = från den tiden"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Skäl + verbet sist"),
    ("Nebensatz, Verb am Ende", "Bisats, verbet sist"),
    ("Modalverb + Infinitiv", "Modalverb + infinitiv"),
    ("Vergleich → Komparativ", "Jämförelse → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Fråga efter sättet → „wie“"),
    ("Sie-Form, Präsens", "Formen Sie, presens"),
    ("Inhalt → dass", "Innehåll → „dass“"),
    ("Bedingung → wenn", "Villkor → „wenn“"),
    ("Gegensatz → obwohl", "Motsättning → „obwohl“"),
    ("Grund → weil", "Skäl → „weil“"),
    ("Preis → wie viel", "Pris → „wie viel“"),
    ("Uhrzeit → „um“", "Klockslag → „um“"),
    ("Uhrzeit → um", "Klockslag → „um“"),
    ("Verb am Ende → weil", "Verbet sist → „weil“"),
    ("Zukunft → morgen", "Framtid → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → perfekt med „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → perfekt med „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → perfekt med „sein“"),
    ("Perfekt von ankommen", "Perfekt av verbet „ankommen“"),
    ("Perfekt von bekommen", "Perfekt av verbet „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ är ett partikelverb"),
    ("Adverb: besonders", "Adverb: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ står i plural"),
    ("„ich“ + Modalverb", "„ich“ + modalverb"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitiv"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = i slutet"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Vad passar i lucka (\1)?"),
    (r"Was passt in die Lücke\?", r"Vad passar i luckan?"),
    (r"Welche Wörter passen in die Lücken\?", r"Vilka ord passar i luckorna?"),
    (r"Welche Anzeige passt\?", r"Vilken annons passar?"),
    (r"Was steht im Text\?", r"Vad står i texten?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Vad står <b>inte</b> i texten?"),
    (r"Was steht nicht im Text\?", r"Vad står inte i texten?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Vilket ord passar inte ihop med de andra?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Till vilket tema hör ordet \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Till vilken del av en presentation hör meningen \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Vilken mening passar till delen <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Vad tycker \1 om det?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Vilket argument nämner \1?"),
    (r"Wer ist dagegen\?", r"Vem är emot?"),
    (r"Wer ist dafür\?", r"Vem är för?"),
    (r"Wozu benutzt man diesen Satz\?", r"Vad använder du den här meningen till?"),
    (r"Was sagen oder schreiben Sie\?", r"Vad säger eller skriver du?"),
    (r"Was antworten Sie\?", r"Vad svarar du?"),
    (r"Welcher Satz ist richtig\?", r"Vilken mening är rätt?"),
    (r"Welcher Satz passt\?", r"Vilken mening passar?"),
    (r"Welcher Gruß passt am Ende\?", r"Vilken avslutning passar?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Vilken mening passar i ett <b>formellt</b> brev?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Vilken mening passar i ett <b>informellt</b> mejl till „\1“?"),
    (r"Welche Anrede passt\?", r"Vilken hälsningsfras passar?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Vilken innehållspunkt saknas fortfarande?"),
    (r"^Aufgabe:", r"Uppgift:"),
    (r"Wohin gehen Sie\?", r"Vart går du?"),
    (r"In welchen Raum gehen Sie\?", r"Till vilket rum går du?"),
    (r"Ergänzen Sie das Perfekt:", r"Fyll i perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Fyll i preteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Fyll i passiv:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Fyll i genitiv (ägare: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Fyll i Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Vilket perfekt particip passar?"),
    (r"Welches Relativpronomen passt\?", r"Vilket relativpronomen passar?"),
    (r"Welches Reflexivpronomen passt\?", r"Vilket reflexivt pronomen passar?"),
    (r"Welches Modalverb passt\?", r"Vilket modalverb passar?"),
    (r"Welches Fragewort passt\?", r"Vilket frågeord passar?"),
    (r"Welche Präposition passt\?", r"Vilken preposition passar?"),
    (r"Welcher Artikel passt\?", r"Vilken artikel passar?"),
    (r"Welche Endung ist richtig\?", r"Vilken ändelse är rätt?"),
    (r"Welche Form passt\?", r"Vilken form passar?"),
    (r"Welches Verb passt\?", r"Vilket verb passar?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Vilket ord betyder (nästan) samma sak som \1?"),
    (r"Welches Wort passt\?", r"Vilket ord passar?"),
    (r"Was passt\?", r"Vad passar?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Annons A", "Anzeige B": "Annons B", "Anzeige C": "Annons C", "Anzeige D": "Annons D", "Keine Anzeige passt.": "Ingen annons passar.",
      "niemand": "ingen", "Er ist dafür.": "Han är för.", "Er ist dagegen.": "Han är emot.", "Er ist noch unentschieden.": "Han har inte bestämt sig än.",
      "Er sieht Vor- und Nachteile.": "Han ser för- och nackdelar.", "Sie ist dafür.": "Hon är för.", "Sie ist dagegen.": "Hon är emot.",
      "Sie ist noch unentschieden.": "Hon har inte bestämt sig än.", "Sie sieht Vor- und Nachteile.": "Hon ser för- och nackdelar."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "bestämd", "unbestimmter": "obestämd"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: kl. %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s artikel, %s, %s: %s." % (cap(ART[m.group(1)]), CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Samma subjekt i båda leden → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Olika subjekt → \1 + bisats."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 uttrycker likhet."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Betydelse: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → perfekt: „\2“.")])
