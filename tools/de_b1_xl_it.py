# -*- coding: utf-8 -*-
"""Italian pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
An Italian noun comes before a German word (il verbo „helfen“, la congiunzione „weil“).
Write ’ for apostrophes. Avoid Italian words that are also in the German check of de_b1_xl (for example "Uhr": write "alle 10")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "maschile", "feminin": "femminile", "neutral": "neutro", "Plural": "plurale"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "salute", "Arbeit": "lavoro", "Einkaufen": "acquisti", "Verkehr": "trasporti", "Freizeit": "tempo libero",
         "Ämter und Behörden": "uffici pubblici", "Schule und Kita": "scuola e asilo nido", "Wohnen": "casa"}
DAY = {"Montag": "il lunedì", "Dienstag": "il martedì", "Mittwoch": "il mercoledì", "Donnerstag": "il giovedì", "Freitag": "il venerdì",
       "Samstag": "il sabato", "Sonntag": "la domenica"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"Il testo non dice \1, ma: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"Il testo non dice \1, ma: „\2“"),
    (r"Im Text steht: Q$", r"Il testo dice: \1"),
    (r"Im Text steht: (.+)$", r"Il testo dice: „\1“"),
    (r"^Richtig ist: Q", r"La risposta giusta: \1"),
    (r"^Richtig ist: (.+)$", r"La risposta giusta: „\1“"),
    (r"^Richtig: Q\.? ?", r"La risposta giusta: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Solo l’annuncio \1 corrisponde a tutti i desideri."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Ogni annuncio non va bene in un punto."),
    (r"\b([A-E]): passt nicht zu Q\.", r"L’annuncio \1 non corrisponde a questo desiderio: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Per questo vai a: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 È possibile in questo negozio: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 L’ufficio competente è „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Per questo desiderio il reparto giusto è \1."),
    (r"^Er ist in (.+?)\.$", r"Si trova: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Solo „%s“ c’è %s." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "Per %s si legge: %s." % (DAY[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s è aperto fino alle %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s è aperto fino alle %s:%s." % (cap(DAY[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 è chiaramente a favore."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 è chiaramente contro."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 è a favore."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 è contro."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 cita un vantaggio e uno svantaggio e non decide."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 dice di non avere ancora deciso."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 scrive: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Gli argomenti contrari non contano molto per questa persona."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Gli argomenti a favore non convincono questa persona."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Nessuna delle tre persone è chiaramente contro."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Nessuna delle tre persone è chiaramente a favore."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Una risposta adatta: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Va bene: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formale: \1 (forma Sie, cortese, senza linguaggio colloquiale)."),
    (r"^Q gehört zum Teil Q\.", r"La frase \1 appartiene alla parte \2."),
    (r"^Die Antwort Q passt zu Q\.", r"La risposta \1 corrisponde a: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Le parole %s, %s e %s appartengono al tema „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "La parola %s appartiene al tema „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"L’espressione fissa: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Il Partizip II del verbo \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Il verbo \1 forma il Perfekt con l’ausiliare \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum del verbo \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Il Präteritum del verbo \1 alla persona \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Significato: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Nella principale il verbo sta in posizione \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Quando \1 è all’inizio, il soggetto viene dopo il verbo; il prefisso \2 va alla fine."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Quando \1 è all’inizio, il soggetto viene dopo il verbo."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"Nella subordinata introdotta da \1 il verbo coniugato va alla fine: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"La parola \1 esprime una causa; il verbo va alla fine della subordinata."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"La parola \1 esprime una causa; dopo viene l’ordine normale (soggetto – verbo)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"La parola \1 esprime una conseguenza; subito dopo viene il verbo."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"La parola \1 esprime un’opposizione; dopo viene l’ordine normale."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"La parola \1 esprime un’opposizione; subito dopo viene il verbo."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"La parola \1 esprime una concessione (benché); il verbo va alla fine."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Il nome a cui si riferisce: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Soggetto della relativa → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Complemento all’accusativo (Akkusativ) nella relativa: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Preposizione %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Possesso → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Il verbo \1 ha un complemento all’accusativo (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Il nome \1 segue la declinazione debole (-n): all’accusativo e al dativo \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Dopo \1 l’infinito si costruisce con \2 (nei verbi separabili tra il prefisso e il verbo)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Dopo \1 l’infinito si costruisce con \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Dopo i verbi modali (e dopo \1) l’infinito si usa senza \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Dopo il verbo \1 l’infinito va alla fine."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Passivo con un verbo modale: verbo modale + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Passivo al Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Passivo al presente: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Passivo al Perfekt: sein + Partizip II + \1 (non \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Il nome %s è %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Il nome %s è %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Il nome %s è %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 si costruisce con il dativo (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Pronome riflessivo all’accusativo (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Pronome riflessivo al dativo (Dativ), perché c’è già un complemento all’accusativo: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Domanda su una cosa con la preposizione \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Dopo il comparativo (Komparativ) si usa \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"La parola \1 anticipa la frase con „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Il verbo è alla fine → subordinata con \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II del verbo \1 + infinito"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt con \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt con \2"),
    (r"^Perfekt von (\w+)", r"Perfekt del verbo „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ è un verbo separabile: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ è un verbo separabile"),
    (r"^Q ist Plural", r"\1 è al plurale"),
])

FUN = {"Sie laden jemanden ein": "Inviti qualcuno", "Sie nehmen eine Einladung an": "Accetti un invito",
       "Sie sagen eine Einladung ab": "Rifiuti un invito", "Sie entschuldigen sich": "Ti scusi",
       "Sie bitten jemanden um etwas": "Chiedi qualcosa a qualcuno", "Sie beschweren sich": "Ti lamenti",
       "Sie möchten einen Termin verschieben": "Vuoi spostare un appuntamento", "Sie machen einen Vorschlag": "Fai una proposta",
       "Sie sind derselben Meinung": "Sei della stessa opinione", "Sie sind anderer Meinung": "Non sei della stessa opinione", "Sie sagen Ihre Meinung": "Dici la tua opinione",
       "Sie haben etwas nicht verstanden": "Non hai capito qualcosa", "Sie bedanken sich": "Ringrazi qualcuno",
       "Sie gratulieren": "Fai gli auguri a qualcuno", "Sie möchten Informationen": "Vuoi delle informazioni"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "la mattina", "nachmittags": "il pomeriggio", "abends": "la sera", "am Wochenende": "nel fine settimana"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Va bene: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Nel testo manca: \1 – per esempio: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "A „%s“ si scrive in modo %s: %s." % (m.group(1), "formale" if m.group(2) == "formell" else "informale", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Lettera formale" if m.group(1) == "Formeller" else "Lettera informale", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s qui si costruisce con il caso %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s si costruisce con il caso %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s qui si costruisce con il caso %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ significa: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ significa: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Solo „%s“ si svolge %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "obbligo / necessità", "Fähigkeit / Möglichkeit": "capacità / possibilità",
         "Erlaubnis oder Verbot (mit nicht)": "permesso o (con „nicht“) divieto", "Wunsch / Plan": "desiderio / progetto",
         "Auftrag von einer anderen Person": "incarico da parte di un’altra persona"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Significato: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 significa: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"L’espressione fissa: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Confronto con \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Si tratta di „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (contrari)."),
])

PRAES = {"Einleitung": "introduzione", "Gliederung": "struttura", "eigene Erfahrung": "esperienza personale",
         "Situation im Heimatland": "situazione nel tuo paese", "Vor- und Nachteile": "vantaggi e svantaggi", "Schluss": "conclusione"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
KONJ = {"Bedingung": "condizione", "Wunsch": "desiderio", "Folge": "conseguenza", "Vergangenheit": "passato", "Bitte": "richiesta cortese", "Rat": "consiglio", "Pflicht": "obbligo"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Imperativo con Sie: infinito + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Imperativo con du: senza \1 e senza la desinenza -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s si costruisce %scon il caso %s: %s" % (m.group(1), {"immer ": "sempre ", "hier ": "qui ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s si costruisce %scon il caso %s: „%s“." % (m.group(1), {"immer ": "sempre ", "hier ": "qui ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"La risposta giusta: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "La frase %s appartiene alla parte „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Su „\1“ il testo dice: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"Il testo dice: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"Al nominativo (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Con \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Nei nomi composti è l’ultima parola a decidere l’articolo: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ significa: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Il verbo è alla fine → subordinata con la congiunzione „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Dopo il verbo „möchte“ l’infinito va alla fine."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Subordinata, soggetto „die Heizung“ → terza persona singolare"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II al passato: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II del verbo „können“ + infinito"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Dopo „Lust haben“, infinito con „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Verbo modale al Konjunktiv II + infinito"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ è un verbo separabile: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Forma Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Forma Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Pronome relativo, plurale, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Verbo modale + infinito senza „zu“"),
    ("Inhalt einer Mitteilung → dass", "Contenuto di un messaggio → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Domanda indiretta chiusa (sì o no) → „ob“"),
    ("Vergleich: lauter als sonst", "Confronto: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Futuro → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Richiesta cortese → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Richiesta cortese: „würde“ + infinito"),
    ("prädikatives Adjektiv ohne Endung", "L’aggettivo predicativo (dopo il verbo) non prende desinenza"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, il nome „Klasse“ è femminile"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinito"),
    ("„Monat“ ist maskulin → letzten Monat", "Il nome „Monat“ è maschile → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + orario = a partire da quell’ora"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Causa + verbo alla fine"),
    ("Nebensatz, Verb am Ende", "Subordinata, verbo alla fine"),
    ("Modalverb + Infinitiv", "Verbo modale + infinito"),
    ("Vergleich → Komparativ", "Confronto → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Domanda sul modo → „wie“"),
    ("Sie-Form, Präsens", "Forma Sie, presente"),
    ("Inhalt → dass", "Contenuto → „dass“"),
    ("Bedingung → wenn", "Condizione → „wenn“"),
    ("Gegensatz → obwohl", "Opposizione → „obwohl“"),
    ("Grund → weil", "Causa → „weil“"),
    ("Preis → wie viel", "Prezzo → „wie viel“"),
    ("Uhrzeit → „um“", "Orario → „um“"),
    ("Uhrzeit → um", "Orario → „um“"),
    ("Verb am Ende → weil", "Verbo alla fine → „weil“"),
    ("Zukunft → morgen", "Futuro → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt con „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt con „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt con „sein“"),
    ("Perfekt von ankommen", "Perfekt del verbo „ankommen“"),
    ("Perfekt von bekommen", "Perfekt del verbo „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ è un verbo separabile"),
    ("Adverb: besonders", "Avverbio: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ è al plurale"),
    ("„ich“ + Modalverb", "„ich“ + verbo modale"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinito"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = alla fine"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Che cosa va nella lacuna (\1)?"),
    (r"Was passt in die Lücke\?", r"Che cosa va nella lacuna?"),
    (r"Welche Wörter passen in die Lücken\?", r"Quali parole vanno nelle lacune?"),
    (r"Welche Anzeige passt\?", r"Quale annuncio va bene?"),
    (r"Was steht im Text\?", r"Che cosa c’è scritto nel testo?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Che cosa <b>non</b> c’è scritto nel testo?"),
    (r"Was steht nicht im Text\?", r"Che cosa non c’è scritto nel testo?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Quale parola non va con le altre?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"A quale tema appartiene la parola \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"A quale parte di una presentazione appartiene la frase \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Quale frase va bene per la parte <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Che cosa ne pensa \1?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Quale argomento porta \1?"),
    (r"Wer ist dagegen\?", r"Chi è contro?"),
    (r"Wer ist dafür\?", r"Chi è a favore?"),
    (r"Wozu benutzt man diesen Satz\?", r"A che cosa serve questa frase?"),
    (r"Was sagen oder schreiben Sie\?", r"Che cosa dici o scrivi?"),
    (r"Was antworten Sie\?", r"Che cosa rispondi?"),
    (r"Welcher Satz ist richtig\?", r"Quale frase è corretta?"),
    (r"Welcher Satz passt\?", r"Quale frase va bene?"),
    (r"Welcher Gruß passt am Ende\?", r"Quale saluto finale va bene?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Quale frase va bene in una lettera <b>formale</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Quale frase va bene in un’e-mail <b>informale</b> a „\1“?"),
    (r"Welche Anrede passt\?", r"Quale saluto iniziale va bene?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Quale punto di contenuto manca ancora?"),
    (r"^Aufgabe:", r"Consegna:"),
    (r"Wohin gehen Sie\?", r"Dove vai?"),
    (r"In welchen Raum gehen Sie\?", r"In quale stanza vai?"),
    (r"Ergänzen Sie das Perfekt:", r"Completa al Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Completa al Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Completa al passivo:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Completa al Genitiv (possessore: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Completa al Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Quale Partizip II va bene?"),
    (r"Welches Relativpronomen passt\?", r"Quale pronome relativo va bene?"),
    (r"Welches Reflexivpronomen passt\?", r"Quale pronome riflessivo va bene?"),
    (r"Welches Modalverb passt\?", r"Quale verbo modale va bene?"),
    (r"Welches Fragewort passt\?", r"Quale parola interrogativa va bene?"),
    (r"Welche Präposition passt\?", r"Quale preposizione va bene?"),
    (r"Welcher Artikel passt\?", r"Quale articolo va bene?"),
    (r"Welche Endung ist richtig\?", r"Quale desinenza è corretta?"),
    (r"Welche Form passt\?", r"Quale forma va bene?"),
    (r"Welches Verb passt\?", r"Quale verbo va bene?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Quale parola ha (quasi) lo stesso significato di \1?"),
    (r"Welches Wort passt\?", r"Quale parola va bene?"),
    (r"Was passt\?", r"Che cosa va bene?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Annuncio A", "Anzeige B": "Annuncio B", "Anzeige C": "Annuncio C", "Anzeige D": "Annuncio D", "Keine Anzeige passt.": "Nessun annuncio va bene.",
      "niemand": "nessuno", "Er ist dafür.": "È a favore.", "Er ist dagegen.": "È contro.", "Er ist noch unentschieden.": "Non ha ancora deciso.",
      "Er sieht Vor- und Nachteile.": "Vede vantaggi e svantaggi.", "Sie ist dafür.": "È a favore.", "Sie ist dagegen.": "È contro.",
      "Sie ist noch unentschieden.": "Non ha ancora deciso.", "Sie sieht Vor- und Nachteile.": "Vede vantaggi e svantaggi."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "determinativo", "unbestimmter": "indeterminativo"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "Articolo %s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Lo stesso soggetto nelle due parti → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Soggetti diversi → \1 + subordinata."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 esprime uguaglianza."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Significato: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
