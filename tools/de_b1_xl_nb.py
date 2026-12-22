# -*- coding: utf-8 -*-
"""Norwegian (Bokmål) pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Norwegian noun comes before a German word (verbet „helfen“, subjunksjonen „weil“). The reader is "du".
This pack sets its own GERMAN check (ü, ß and German words; not den, dem, man, er), as the Swedish one.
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


GR = {"maskulin": "hankjønn", "feminin": "hunkjønn", "neutral": "intetkjønn", "Plural": "flertall"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "helse", "Arbeit": "arbeid", "Einkaufen": "innkjøp", "Verkehr": "trafikk", "Freizeit": "fritid",
         "Ämter und Behörden": "offentlige etater", "Schule und Kita": "skole og barnehage", "Wohnen": "bolig"}
DAY = {"Montag": "mandag", "Dienstag": "tirsdag", "Mittwoch": "onsdag", "Donnerstag": "torsdag", "Freitag": "fredag",
       "Samstag": "lørdag", "Sonntag": "søndag"}
DAYN = {k: "på " + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", "I teksten står det ikke \\1, men: \\2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", "I teksten står det ikke \\1, men: „\\2“"),
    (r"Im Text steht: Q$", "I teksten står det: \\1"),
    (r"Im Text steht: (.+)$", "I teksten står det: „\\1“"),
    (r"^Richtig ist: Q", "Riktig svar: \\1"),
    (r"^Richtig ist: (.+)$", "Riktig svar: „\\1“"),
    (r"^Richtig: Q\.? ?", "Riktig svar: \\1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", "Bare annonse \\1 passer til alle ønskene."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", "Hver annonse stemmer ikke på ett punkt."),
    (r"\b([A-E]): passt nicht zu Q\.", "Annonse \\1 passer ikke til dette ønsket: \\2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", "\\1 Da går du til: \\2 („\\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", "\\1 Det kan du gjøre i denne butikken: „\\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", "\\1 Avdelingen „\\2“ har ansvar for det: „\\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", "For dette ønsket er avdelingen \\1 riktig."),
    (r"^Er ist in (.+?)\.$", "Det finnes her: „\\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Bare „%s“ er %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s står det: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s er det åpent til kl. %s.00." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s er det åpent til kl. %s.%s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", "\\1 er tydelig for."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", "\\1 er tydelig imot."),
    (r"^([A-Z][a-z]+) ist dafür\.", "\\1 er for."),
    (r"^([A-Z][a-z]+) ist dagegen\.", "\\1 er imot."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", "\\1 nevner en fordel og en ulempe og tar ikke stilling."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", "\\1 sier at avgjørelsen ikke er tatt ennå."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 skriver: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", "Motargumentene veier ikke tungt for denne personen."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", "Argumentene for overtyder ikke denne personen."),
    (r"^Keine der drei Personen ist klar dagegen\.", "Ingen av de tre personene er tydelig imot."),
    (r"^Keine der drei Personen ist klar dafür\.", "Ingen av de tre personene er tydelig for."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", "Et passende svar: \\1"),
    (r"^Passend: Q \((.+?)\)\.", "Passer: \\1 („\\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", "Formelt: \\1 (formen Sie, høflig, uten hverdagsspråk)."),
    (r"^Q gehört zum Teil Q\.", "Setningen \\1 hører til delen \\2."),
    (r"^Die Antwort Q passt zu Q\.", "Svaret \\1 passer til: \\2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Ordene %s, %s og %s hører til temaet „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Ordet %s hører til temaet „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", "Det faste uttrykket: \\1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", "Perfektum partisipp (Partizip II) av verbet \\1: \\2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", "Verbet \\1 danner perfektum med hjelpeverbet \\2: „\\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Preteritum av verbet \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Preteritum av verbet \1 i \2. person: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", "Betydning: \\1: „\\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", "I en helsetning står det bøyde verbet på plass \\1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", "Står \\1 først, kommer subjektet etter verbet; partikkelen \\2 havner sist."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", "Står \\1 først, kommer subjektet etter verbet."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", "I leddsetningen med \\1 står det bøyde verbet sist: „\\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", "Ordet \\1 angir en grunn; det bøyde verbet havner sist i leddsetningen."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", "Ordet \\1 angir en grunn; deretter kommer vanlig ordstilling (subjekt – verb)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", "Ordet \\1 angir en konsekvens; rett deretter kommer det bøyde verbet."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", "Ordet \\1 angir en motsetning; deretter kommer vanlig ordstilling."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", "Ordet \\1 angir en motsetning; rett deretter kommer det bøyde verbet."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", "Ordet \\1 angir en innrømmelse (selv om); det bøyde verbet havner sist."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Ordet det viser til: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", "Subjektet i relativsetningen → Nominativ: „\\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Objekt i akkusativ (Akkusativ) i relativsetningen: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Preposisjonen %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Eierforhold → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", "Verbet \\1 har et objekt i akkusativ (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", "Substantivet \\1 bøyes med -n (svak bøyning): i akkusativ og dativ \\2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", "Etter \\1 kommer infinitiv med \\2 (ved partikkelverb mellom partikkelen og verbet)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", "Etter \\1 kommer infinitiv med \\2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", "Etter modalverb (og etter \\1) kommer infinitiv uten \\2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", "Etter verbet \\1 havner infinitiven sist."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Passiv med modalverb: modalverb + perfektum partisipp + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", "Passiv i preteritum: „\\1“ + perfektum partisipp."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", "Passiv i presens: „\\1“ + perfektum partisipp."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", "Passiv i perfektum: sein + perfektum partisipp + \\1 (og ikke \\2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Substantivet %s er %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Substantivet %s er %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Substantivet %s er %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", "\\1 styrer dativ (Dativ): „\\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", "Refleksivt pronomen i akkusativ (Akkusativ): „\\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", "Refleksivt pronomen i dativ (Dativ), fordi det allerede finnes et objekt i akkusativ: „\\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", "Spørsmål etter en ting med preposisjonen \\1 → \\2."),
    (r"^Nach dem Komparativ steht Q\.", "Etter komparativ (Komparativ) bruker du \\1."),
    (r"^Q verweist auf den dass-Satz → Q\.", "Ordet \\1 peker fram mot leddsetningen med „dass“ → \\2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", "Det bøyde verbet står sist → leddsetning med \\1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II av verbet \1 + infinitiv"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → perfektum: „\2“."),
    (r"^Q → Perfekt mit Q", "\\1 → perfektum med \\2"),
    (r"^(\w+) → Perfekt mit Q", "„\\1“ → perfektum med \\2"),
    (r"^Perfekt von (\w+)", "Perfektum av verbet „\\1“"),
    (r"^(\w+) ist trennbar: (.+)$", "„\\1“ er et partikkelverb: „\\2“"),
    (r"^(\w+) ist trennbar", "„\\1“ er et partikkelverb"),
    (r"^Q ist Plural", r"\1 står i flertall"),
])

FUN = {"Sie laden jemanden ein": "Du inviterer noen", "Sie nehmen eine Einladung an": "Du takker ja til en invitasjon",
       "Sie sagen eine Einladung ab": "Du takker nei til en invitasjon", "Sie entschuldigen sich": "Du ber om unnskyldning",
       "Sie bitten jemanden um etwas": "Du ber noen om noe.", "Sie beschweren sich": "Du klager",
       "Sie möchten einen Termin verschieben": "Du vil flytte en tid", "Sie machen einen Vorschlag": "Du gir et forslag",
       "Sie sind derselben Meinung": "Du er enig", "Sie sind anderer Meinung": "Du er uenig", "Sie sagen Ihre Meinung": "Du sier din mening",
       "Sie haben etwas nicht verstanden": "Du har ikke forstått noe.", "Sie bedanken sich": "Du takker",
       "Sie gratulieren": "Du gratulerer", "Sie möchten Informationen": "Du vil ha informasjon"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "på formiddagen", "nachmittags": "på ettermiddagen", "abends": "på kvelden", "am Wochenende": "på helgen"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Passer: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", "I teksten mangler: \\1 – for eksempel: \\2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Til „%s“ skriver du %s: %s." % (m.group(1), "formelt" if m.group(2) == "formell" else "uformelt", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Formelt brev" if m.group(1) == "Formeller" else "Uformelt brev", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s styrer her kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s styrer kasus %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s styrer her kasus %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", "„\\1 \\2“ betyr: \\3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", "„\\1 \\2“ betyr: „\\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Bare „%s“ forekommer %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "plikt / nødvendighet", "Fähigkeit / Möglichkeit": "evne / mulighet",
         "Erlaubnis oder Verbot (mit nicht)": "tillatelse eller (med „nicht“) forbud", "Wunsch / Plan": "ønske / plan",
         "Auftrag von einer anderen Person": "oppdrag fra noen annen"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Betydning: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", "\\1 betyr: „\\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", "Det faste uttrykket: \\1 (= „\\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", "Sammenligning med \\1 → Komparativ: „\\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", "\\1 Det handler om „\\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (motsetninger)."),
])

PRAES = {"Einleitung": "innledning", "Gliederung": "disposisjon", "eigene Erfahrung": "egen erfaring",
         "Situation im Heimatland": "situasjonen i ditt land", "Vor- und Nachteile": "fordeler og ulemper", "Schluss": "avslutning"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "vilkår", "Wunsch": "ønske", "Folge": "følge", "Vergangenheit": "fortid", "Bitte": "høflig forespørsel", "Rat": "råd", "Pflicht": "plikt"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Imperativ med Sie: infinitiv + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", "Imperativ med du: uten \\1 og uten endelsen -st: \\2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s styrer %skasus %s: %s" % (m.group(1), {"immer ": "alltid ", "hier ": "her ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s styrer %skasus %s: „%s“." % (m.group(1), {"immer ": "alltid ", "hier ": "her ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", "Riktig svar: „\\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "Setningen %s hører til delen „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", "Om „\\1“ står det i teksten: \\2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", "I teksten står det: „\\1:“ \\2"),
    (r"^Im Nominativ: (.+?)\.$", r"I nominativ (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Med \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", "I sammensetninger bestemmer det siste ordet artikkelen: „\\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", "„\\1 \\2“ betyr: „\\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Det bøyde verbet står sist → leddsetning med subjunksjonen „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Etter verbet „möchte“ havner infinitiven sist."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Leddsetning, subjektet „die Heizung“ → tredje person entall"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II i fortid: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II av verbet „können“ + infinitiv"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Etter „Lust haben“ infinitiv med „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Modalverb i Konjunktiv II + infinitiv"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ er et partikkelverb: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Formen Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Formen Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Relativpronomen, flertall, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Modalverb + infinitiv uten „zu“"),
    ("Inhalt einer Mitteilung → dass", "Innholdet i en beskjed → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Indirekte ja/nei-spørsmål → „ob“"),
    ("Vergleich: lauter als sonst", "Sammenligning: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Framtid → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Høflig forespørsel → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Høflig forespørsel: „würde“ + infinitiv"),
    ("prädikatives Adjektiv ohne Endung", "Et adjektiv etter verbet (predikativt) får ingen endelse"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, substantivet „Klasse“ er femininum"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinitiv"),
    ("„Monat“ ist maskulin → letzten Monat", "Substantivet „Monat“ er maskulinum → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfektum: „haben“ + perfektum partisipp"),
    ("ab + Uhrzeit = von … an", "„ab“ + klokkeslett = fra den tiden"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Grunn + verbet sist"),
    ("Nebensatz, Verb am Ende", "Leddsetning, verbet sist"),
    ("Modalverb + Infinitiv", "Modalverb + infinitiv"),
    ("Vergleich → Komparativ", "Sammenligning → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Spørsmål etter måten → „wie“"),
    ("Sie-Form, Präsens", "Formen Sie, presens"),
    ("Inhalt → dass", "Innhold → „dass“"),
    ("Bedingung → wenn", "Vilkår → „wenn“"),
    ("Gegensatz → obwohl", "Motsetning → „obwohl“"),
    ("Grund → weil", "Grunn → „weil“"),
    ("Preis → wie viel", "Pris → „wie viel“"),
    ("Uhrzeit → „um“", "Klokkeslett → „um“"),
    ("Uhrzeit → um", "Klokkeslett → „um“"),
    ("Verb am Ende → weil", "Verbet sist → „weil“"),
    ("Zukunft → morgen", "Framtid → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → perfektum med „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → perfektum med „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → perfektum med „sein“"),
    ("Perfekt von ankommen", "Perfektum av verbet „ankommen“"),
    ("Perfekt von bekommen", "Perfektum av verbet „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ er et partikkelverb"),
    ("Adverb: besonders", "Adverb: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ står i flertall"),
    ("„ich“ + Modalverb", "„ich“ + modalverb"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitiv"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = på slutten"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", "Hva passer i luke (\\1)?"),
    (r"Was passt in die Lücke\?", "Hva passer i luken?"),
    (r"Welche Wörter passen in die Lücken\?", "Hvilke ord passer i lukene?"),
    (r"Welche Anzeige passt\?", "Hvilken annonse passer?"),
    (r"Was steht im Text\?", "Hva står i teksten?"),
    (r"Was steht <b>nicht</b> im Text\?", "Hva står <b>ikke</b> i teksten?"),
    (r"Was steht nicht im Text\?", "Hva står ikke i teksten?"),
    (r"Welches Wort passt nicht zu den anderen\?", "Hvilket ord passer ikke sammen med de andre?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", "Til hvilket tema hører ordet \\1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", "Til hvilken del av en presentasjon hører setningen \\1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Hvilken setning passer til delen <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", "Hva mener \\1 om det?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", "Hvilket argument nevner \\1?"),
    (r"Wer ist dagegen\?", "Hvem er imot?"),
    (r"Wer ist dafür\?", "Hvem er for?"),
    (r"Wozu benutzt man diesen Satz\?", "Hva bruker du denne setningen til?"),
    (r"Was sagen oder schreiben Sie\?", "Hva sier eller skriver du?"),
    (r"Was antworten Sie\?", "Hva svarer du?"),
    (r"Welcher Satz ist richtig\?", "Hvilken setning er riktig?"),
    (r"Welcher Satz passt\?", "Hvilken setning passer?"),
    (r"Welcher Gruß passt am Ende\?", "Hvilken avslutning passer?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", "Hvilken setning passer i et <b>formelt</b> brev?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", "Hvilken setning passer i en <b>uformell</b> e-post til „\\1“?"),
    (r"Welche Anrede passt\?", "Hvilken tiltale passer?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", "Hvilket innholdspunkt mangler fortsatt?"),
    (r"^Aufgabe:", "Oppgave:"),
    (r"Wohin gehen Sie\?", "Hvor går du?"),
    (r"In welchen Raum gehen Sie\?", "Til hvilket rom går du?"),
    (r"Ergänzen Sie das Perfekt:", "Fyll inn perfektum:"),
    (r"Ergänzen Sie das Präteritum:", "Fyll inn preteritum:"),
    (r"Ergänzen Sie das Passiv:", "Fyll inn passiv:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", "Fyll inn genitiv (eier: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Fyll inn Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", "Hvilket perfektum partisipp passer?"),
    (r"Welches Relativpronomen passt\?", "Hvilket relativpronomen passer?"),
    (r"Welches Reflexivpronomen passt\?", "Hvilket refleksivt pronomen passer?"),
    (r"Welches Modalverb passt\?", "Hvilket modalverb passer?"),
    (r"Welches Fragewort passt\?", "Hvilket spørsmålord passer?"),
    (r"Welche Präposition passt\?", "Hvilken preposisjon passer?"),
    (r"Welcher Artikel passt\?", "Hvilken artikkel passer?"),
    (r"Welche Endung ist richtig\?", "Hvilken endelse er riktig?"),
    (r"Welche Form passt\?", "Hvilken form passer?"),
    (r"Welches Verb passt\?", "Hvilket verb passer?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", "Hvilket ord betyr (nesten) samme ting som \\1?"),
    (r"Welches Wort passt\?", "Hvilket ord passer?"),
    (r"Was passt\?", "Hva passer?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Annonse A", "Anzeige B": "Annonse B", "Anzeige C": "Annonse C", "Anzeige D": "Annonse D", "Keine Anzeige passt.": "Ingen annonse passer.",
      "niemand": "ingen", "Er ist dafür.": "Han er for.", "Er ist dagegen.": "Han er imot.", "Er ist noch unentschieden.": "Han har ikke bestemt seg ennå.",
      "Er sieht Vor- und Nachteile.": "Han ser fordeler og ulemper.", "Sie ist dafür.": "Hun er for.", "Sie ist dagegen.": "Hun er imot.",
      "Sie ist noch unentschieden.": "Hun har ikke bestemt seg ennå.", "Sie sieht Vor- und Nachteile.": "Hun ser fordeler og ulemper."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "bestemt", "unbestimmter": "ubestemt"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: kl. %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s artikkel, %s, %s: %s." % (cap(ART[m.group(1)]), CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", "Samme subjekt i begge leddene → \\1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", "Forskjellige subjekter → \\1 + leddsetning."),
    (r"^Q / Q zeigt Gleichheit\.$", "\\1 / \\2 uttrykker likhet."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", "Betydning: \\1: „\\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → perfektum: „\2“.")])
