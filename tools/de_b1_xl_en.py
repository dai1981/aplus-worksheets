# -*- coding: utf-8 -*-
"""English pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German, which the
English text puts in quotes."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


def q(i):
    return "„\\%d“" % i


GR = {"maskulin": "masculine", "feminin": "feminine", "neutral": "neuter", "Plural": "plural"}
CASE = {"Nominativ": "nominative", "Akkusativ": "accusative", "Dativ": "dative", "Genitiv": "genitive"}
TOPIC = {"Gesundheit": "health", "Arbeit": "work", "Einkaufen": "shopping", "Verkehr": "transport", "Freizeit": "free time",
         "Ämter und Behörden": "offices and authorities", "Schule und Kita": "school and nursery", "Wohnen": "housing"}
DAY = {"Montag": "Monday", "Dienstag": "Tuesday", "Mittwoch": "Wednesday", "Donnerstag": "Thursday", "Freitag": "Friday",
       "Samstag": "Saturday", "Sonntag": "Sunday"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def gr(m, i):
    return GR[m.group(i)]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"The text does not say \1 but \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"The text does not say \1 but „\2“"),
    (r"Im Text steht: Q$", r"The text says: \1"),
    (r"Im Text steht: (.+)$", r"The text says: „\1“"),
    (r"^Richtig ist: Q", r"Correct: \1"),
    (r"^Richtig ist: (.+)$", r"Correct: „\1“"),
    (r"^Richtig: Q\.? ?", r"Correct: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Only ad \1 matches every need."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Every ad fails on one point."),
    (r"\b([A-E]): passt nicht zu Q\.", r"\1 does not match \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 For that you go to \2: „\3“."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 You can do that in this shop: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 The office for that is „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"For this need the right department is \1."),
    (r"^Er ist in (.+?)\.$", r"It is in „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Only this „%s“ is on %s." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "On %s it says %s." % (DAY[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "On %s it is open until %s:00." % (DAY[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "On %s it is open until %s:%s." % (DAY[m.group(1)], m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 is clearly in favour."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 is clearly against it."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 is in favour."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 is against it."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 gives an advantage and a disadvantage and does not decide."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 says that they have not decided yet."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 writes: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Arguments against are not so important to them."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"The arguments for it do not convince them."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"None of the three people is clearly against it."),
    (r"^Keine der drei Personen ist klar dafür\.", r"None of the three people is clearly in favour."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"A good answer: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Good: \1 (\2)."),
    (r"^Q → (.+?)\.$", r"\1 → \2."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formal: \1 (Sie form, polite, no slang)."),
    (r"^Q gehört zum Teil Q\.", r"\1 belongs to the part \2."),
    (r"^Die Antwort Q passt zu Q\.", r"The answer \1 fits \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "%s, %s and %s belong to the topic %s." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "%s belongs to the topic %s." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"The fixed combination is \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"The past participle (Partizip II) of \1 is \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"\1 forms the present perfect with \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Simple past (Präteritum) of \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"The simple past of \1 in the \2rd person is „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"The meaning is \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"In a main clause the verb is in position \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"If \1 comes first, the subject follows the verb; the prefix \2 goes to the end."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"If \1 comes first, the subject follows the verb."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"In a clause after \1 the conjugated verb goes to the end: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"\1 gives a reason; the verb goes to the end of the clause."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"\1 gives a reason; normal word order follows (subject – verb)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"\1 gives a consequence; the verb comes right after it."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"\1 shows a contrast; normal word order follows."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"\1 shows a contrast; the verb comes right after it."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"\1 gives a concession (although); the verb goes to the end."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "The noun it refers to is %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Subject of the relative clause → nominative: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Accusative object in the relative clause: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Preposition %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dative (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Possession → genitive (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"\1 takes an accusative object."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"\1 is a weak (n-declension) noun: accusative and dative \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"After \1 the infinitive takes \2 (with separable verbs between prefix and verb)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"After \1 the infinitive takes \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"After modal verbs (and \1) the infinitive has no \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"After \1 the infinitive goes to the end."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Passive with a modal verb: modal + past participle + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Passive, simple past: „\1“ + past participle."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Passive, present: „\1“ + past participle."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Passive, present perfect: sein + past participle + \1 (not \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "%s is %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "%s is %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "%s is %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 takes the dative: „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Reflexive pronoun in the accusative: „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Reflexive pronoun in the dative (there is already an accusative object): „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Asking about a thing with \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"After a comparative comes \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"\1 points to the dass clause → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"The verb is at the end → a subordinate clause with \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Subjunctive II (Konjunktiv II) of \1 + infinitive"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → present perfect: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → present perfect with \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → present perfect with \2"),
    (r"^Perfekt von (\w+)", r"Present perfect of „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ is separable: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ is separable"),
    (r"^Q ist Plural", r"\1 is plural"),
])

FUN = {"Sie laden jemanden ein": "You invite someone", "Sie nehmen eine Einladung an": "You accept an invitation",
       "Sie sagen eine Einladung ab": "You decline an invitation", "Sie entschuldigen sich": "You apologise",
       "Sie bitten jemanden um etwas": "You ask someone for something", "Sie beschweren sich": "You complain",
       "Sie möchten einen Termin verschieben": "You want to move an appointment", "Sie machen einen Vorschlag": "You make a suggestion",
       "Sie sind derselben Meinung": "You agree", "Sie sind anderer Meinung": "You disagree", "Sie sagen Ihre Meinung": "You give your opinion",
       "Sie haben etwas nicht verstanden": "You did not understand something", "Sie bedanken sich": "You say thank you",
       "Sie gratulieren": "You congratulate someone", "Sie möchten Informationen": "You would like information"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Good: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Missing from the text: \1 – for example: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "To „%s“ you write %s: %s." % (m.group(1), "formally" if m.group(2) == "formell" else "informally", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s letter → %s." % ("Formal" if m.group(1) == "Formeller" else "Informal", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s takes the %s here: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s takes the %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s takes the %s here" % (m.group(1), CASE[m.group(2)])),
    (r"^The text says: „(.+?): Q“$", r"The text says: „\1: \2“"),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ means \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ means „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Only this „%s“ is %s." % (m.group(1), {"vormittags": "in the morning", "nachmittags": "in the afternoon", "abends": "in the evening", "am Wochenende": "at the weekend"}[m.group(2)])),
    (r"^Simple past \(Präteritum\) of Q: „(.+?)“\.", r"Simple past (Präteritum) of \1: „\2“."),
    (r"^Passive, present perfect: sein \+ past participle \+ Q \(not Q\)\.", r"Passive, present perfect: sein + past participle + \1 (not \2)."),
    (r"^(.+?): Q\.$", None),
])
RE[:] = [r for r in RE if r[1] is not None]

MODAL = {"Pflicht / Notwendigkeit": "duty / necessity", "Fähigkeit / Möglichkeit": "ability / possibility",
         "Erlaubnis oder Verbot (mit nicht)": "permission, or a ban (with nicht)", "Wunsch / Plan": "wish / plan",
         "Auftrag von einer anderen Person": "an instruction from another person"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "The meaning is %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 means „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"The fixed combination is \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Comparison with \1 → comparative: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 That is „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (opposites)."),
])

PRAES = {"Einleitung": "introduction", "Gliederung": "outline", "eigene Erfahrung": "your own experience",
         "Situation im Heimatland": "the situation in your home country", "Vor- und Nachteile": "advantages and disadvantages", "Schluss": "conclusion"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden)\b")
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Sie imperative: infinitive + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"du imperative: without \1 and without the ending -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s %stakes the %s: %s" % (m.group(1), {"immer ": "always ", "hier ": "", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s %stakes the %s: „%s“." % (m.group(1), {"immer ": "always ", "hier ": "", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Subjunctive II (Konjunktiv II): „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Correct: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (PRAES[m.group(1)].capitalize(), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "%s belongs to the part „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"About „\1“ the text says: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"The text says: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"In the nominative: „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitive: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"With \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"In a compound noun the last word decides the article: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ means „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "The verb is at the end → a clause with „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "After „möchte“ the infinitive goes to the end."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Subordinate clause, subject „die Heizung“ → 3rd person singular"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Past subjunctive (Konjunktiv II): „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Subjunctive II (Konjunktiv II) of „können“ + infinitive"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Infinitive with „zu“ after „Lust haben“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Modal verb in subjunctive II (Konjunktiv II) + infinitive"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ is separable: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Sie form: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Sie form: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Relative pronoun, plural, nominative"),
    ("Modalverb + Infinitiv ohne „zu“", "Modal verb + infinitive without „zu“"),
    ("Inhalt einer Mitteilung → dass", "Content of a message → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Indirect yes/no question → „ob“"),
    ("Vergleich: lauter als sonst", "Comparison: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Future → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Polite request → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Polite request: „würde“ + infinitive"),
    ("prädikatives Adjektiv ohne Endung", "An adjective after the verb has no ending"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + dative, „Klasse“ is feminine"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + dative: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Future: „ich werde“ + infinitive"),
    ("„Monat“ ist maskulin → letzten Monat", "„Monat“ is masculine → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + accusative"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + accusative"),
    ("Perfekt: haben + Partizip II", "Present perfect: „haben“ + past participle"),
    ("ab + Uhrzeit = von … an", "„ab“ + time = from … on"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Reason + verb at the end"),
    ("Nebensatz, Verb am Ende", "Subordinate clause, verb at the end"),
    ("Modalverb + Infinitiv", "Modal verb + infinitive"),
    ("Vergleich → Komparativ", "Comparison → comparative"),
    ("danke für + Akkusativ", "„danke für“ + accusative"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Asking how → „wie“"),
    ("Sie-Form, Präsens", "Sie form, present tense"),
    ("Inhalt → dass", "Content → „dass“"),
    ("Bedingung → wenn", "Condition → „wenn“"),
    ("Gegensatz → obwohl", "Contrast → „obwohl“"),
    ("Grund → weil", "Reason → „weil“"),
    ("Preis → wie viel", "Price → „wie viel“"),
    ("Uhrzeit → „um“", "Clock time → „um“"),
    ("Uhrzeit → um", "Clock time → „um“"),
    ("Verb am Ende → weil", "Verb at the end → „weil“"),
    ("Zukunft → morgen", "Future → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → present perfect with „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → present perfect with „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → present perfect with „sein“"),
    ("Perfekt von ankommen", "Present perfect of „ankommen“"),
    ("Perfekt von bekommen", "Present perfect of „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ is separable"),
    ("Adverb: besonders", "Adverb: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ is plural"),
    ("„ich“ + Modalverb", "„ich“ + modal verb"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitive"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = at the end"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"What fits gap (\1)?"),
    (r"Was passt in die Lücke\?", r"What fits the gap?"),
    (r"Welche Wörter passen in die Lücken\?", r"Which words fill the gaps?"),
    (r"Welche Anzeige passt\?", r"Which ad fits?"),
    (r"Was steht im Text\?", r"What does the text say?"),
    (r"Was steht <b>nicht</b> im Text\?", r"What does the text <b>not</b> say?"),
    (r"Was steht nicht im Text\?", r"What does the text not say?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Which word does not belong with the others?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"Which topic does the word \1 belong to?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"Which part of a presentation does the sentence \1 belong to?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Which sentence fits the part <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"What does \1 think about it?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Which argument does \1 give?"),
    (r"Wer ist dagegen\?", r"Who is against it?"),
    (r"Wer ist dafür\?", r"Who is in favour?"),
    (r"Wozu benutzt man diesen Satz\?", r"What do you use this sentence for?"),
    (r"Was sagen oder schreiben Sie\?", r"What do you say or write?"),
    (r"Was antworten Sie\?", r"What do you answer?"),
    (r"Welcher Satz ist richtig\?", r"Which sentence is correct?"),
    (r"Welcher Satz passt\?", r"Which sentence fits?"),
    (r"Welcher Gruß passt am Ende\?", r"Which closing fits at the end?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Which sentence fits a <b>formal</b> letter?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Which sentence fits an <b>informal</b> e-mail to „\1“?"),
    (r"Welche Anrede passt\?", r"Which greeting fits?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Which content point is still missing?"),
    (r"^Aufgabe:", r"Task:"),
    (r"Wohin gehen Sie\?", r"Where do you go?"),
    (r"In welchen Raum gehen Sie\?", r"Which room do you go to?"),
    (r"Ergänzen Sie das Perfekt:", r"Complete with the present perfect (Perfekt):"),
    (r"Ergänzen Sie das Präteritum:", r"Complete with the simple past (Präteritum):"),
    (r"Ergänzen Sie das Passiv:", r"Complete with the passive:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Complete with the genitive (owner: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Complete with subjunctive II (Konjunktiv II, %s):" % {"Bedingung": "condition", "Wunsch": "wish", "Folge": "consequence", "Vergangenheit": "past", "Bitte": "polite request", "Rat": "advice", "Pflicht": "duty"}[m.group(1)]),
    (r"Welches Partizip passt\?", r"Which past participle fits?"),
    (r"Welches Relativpronomen passt\?", r"Which relative pronoun fits?"),
    (r"Welches Reflexivpronomen passt\?", r"Which reflexive pronoun fits?"),
    (r"Welches Modalverb passt\?", r"Which modal verb fits?"),
    (r"Welches Fragewort passt\?", r"Which question word fits?"),
    (r"Welche Präposition passt\?", r"Which preposition fits?"),
    (r"Welcher Artikel passt\?", r"Which article fits?"),
    (r"Welche Endung ist richtig\?", r"Which ending is correct?"),
    (r"Welche Form passt\?", r"Which form fits?"),
    (r"Welches Verb passt\?", r"Which verb fits?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Which word has (almost) the same meaning as \1?"),
    (r"Welches Wort passt\?", r"Which word fits?"),
    (r"Was passt\?", r"What fits?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Ad A", "Anzeige B": "Ad B", "Anzeige C": "Ad C", "Anzeige D": "Ad D", "Keine Anzeige passt.": "No ad fits.",
      "niemand": "nobody", "Er ist dafür.": "He is in favour.", "Er ist dagegen.": "He is against it.", "Er ist noch unentschieden.": "He has not decided yet.",
      "Er sieht Vor- und Nachteile.": "He sees advantages and disadvantages.", "Sie ist dafür.": "She is in favour.", "Sie ist dagegen.": "She is against it.",
      "Sie ist noch unentschieden.": "She has not decided yet.", "Sie sieht Vor- und Nachteile.": "She sees advantages and disadvantages."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (v, k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (v, k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "definite", "unbestimmter": "indefinite"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "On %s: %s." % (DAY[m.group(1)], m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "%s article, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Same subject in both parts → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Different subjects → \1 + subordinate clause."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 shows that two things are the same."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"The meaning is \1: „\2“"),
])
