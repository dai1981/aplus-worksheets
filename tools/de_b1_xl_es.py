# -*- coding: utf-8 -*-
"""Spanish pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Spanish noun comes before a German word (el verbo „helfen“, la conjunción „weil“).
The Spanish word "es" is also German: ALLOW lets it through the German check of de_b1_xl. The output avoids "das"."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "masculino", "feminin": "femenino", "neutral": "neutro", "Plural": "plural"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "salud", "Arbeit": "trabajo", "Einkaufen": "compras", "Verkehr": "transporte", "Freizeit": "tiempo libre",
         "Ämter und Behörden": "organismos públicos", "Schule und Kita": "colegio y guardería", "Wohnen": "vivienda"}
DAY = {"Montag": "el lunes", "Dienstag": "el martes", "Mittwoch": "el miércoles", "Donnerstag": "el jueves", "Freitag": "el viernes",
       "Samstag": "el sábado", "Sonntag": "el domingo"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"En el texto no pone \1, sino: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"En el texto no pone \1, sino: „\2“"),
    (r"Im Text steht: Q$", r"En el texto pone: \1"),
    (r"Im Text steht: (.+)$", r"En el texto pone: „\1“"),
    (r"^Richtig ist: Q", r"Lo correcto: \1"),
    (r"^Richtig ist: (.+)$", r"Lo correcto: „\1“"),
    (r"^Richtig: Q\.? ?", r"Lo correcto: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Solo el anuncio \1 encaja con todos los deseos."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Cada anuncio falla en un punto."),
    (r"\b([A-E]): passt nicht zu Q\.", r"El anuncio \1 no encaja con este deseo: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Para eso vas a: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Puedes hacerlo en esta tienda: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 El lugar competente es „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Para este deseo, la sección correcta es \1."),
    (r"^Er ist in (.+?)\.$", r"Está en: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Solo „%s“ es %s." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "Para %s pone: %s." % (DAY[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s abre hasta las %s.00." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s abre hasta las %s.%s." % (cap(DAY[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 está claramente a favor."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 está claramente en contra."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 está a favor."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 está en contra."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 menciona una ventaja y un inconveniente y no se decide."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 dice que todavía no se ha decidido."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 escribe: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Los argumentos en contra no son tan importantes para esta persona."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Los argumentos a favor no convencen a esta persona."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Ninguna de las tres personas está claramente en contra."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Ninguna de las tres personas está claramente a favor."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Una respuesta adecuada: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Adecuado: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formal: \1 (forma Sie, cortés, sin lenguaje coloquial)."),
    (r"^Q gehört zum Teil Q\.", r"La frase \1 pertenece a la parte \2."),
    (r"^Die Antwort Q passt zu Q\.", r"La respuesta \1 encaja con: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Las palabras %s, %s y %s pertenecen al tema „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "La palabra %s pertenece al tema „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"La expresión fija: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"El Partizip II del verbo \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"El verbo \1 forma el Perfekt con el auxiliar \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum del verbo \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"El Präteritum del verbo \1 en la persona \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Significado: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"En la oración principal el verbo va en la posición \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Cuando \1 va al principio, el sujeto va detrás del verbo; el prefijo \2 va al final."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Cuando \1 va al principio, el sujeto va detrás del verbo."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"En la subordinada con \1 el verbo conjugado va al final: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"La palabra \1 indica una causa; el verbo va al final de la subordinada."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"La palabra \1 indica una causa; después va el orden normal (sujeto – verbo)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"La palabra \1 indica una consecuencia; justo después va el verbo."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"La palabra \1 expresa oposición; después va el orden normal."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"La palabra \1 expresa oposición; justo después va el verbo."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"La palabra \1 indica un obstáculo (aunque); el verbo va al final."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "El sustantivo al que se refiere: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Sujeto de la oración de relativo → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Complemento en acusativo (Akkusativ) en la oración de relativo: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Preposición %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Posesión → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"El verbo \1 lleva un complemento en acusativo (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"El sustantivo \1 pertenece a la declinación débil (-n): en acusativo y dativo, \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Después de \1 el infinitivo va con \2 (en los verbos separables, entre el prefijo y el verbo)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Después de \1 el infinitivo va con \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Después de los verbos modales (y de \1) el infinitivo va sin \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Después del verbo \1 el infinitivo va al final."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Pasiva con verbo modal: verbo modal + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Pasiva en Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Pasiva en presente: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Pasiva en Perfekt: sein + Partizip II + \1 (no \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "El sustantivo %s es %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "El sustantivo %s es %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "El sustantivo %s es %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 va con dativo (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Pronombre reflexivo en acusativo (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Pronombre reflexivo en dativo (Dativ), porque ya hay un complemento en acusativo: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Pregunta por una cosa con la preposición \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Después del comparativo (Komparativ) va \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"La palabra \1 anuncia la oración con „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"El verbo va al final → subordinada con \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II del verbo \1 + infinitivo"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt con \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt con \2"),
    (r"^Perfekt von (\w+)", r"Perfekt del verbo „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ es un verbo separable: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ es un verbo separable"),
    (r"^Q ist Plural", r"\1 está en plural"),
])

FUN = {"Sie laden jemanden ein": "Invitas a alguien", "Sie nehmen eine Einladung an": "Aceptas una invitación",
       "Sie sagen eine Einladung ab": "Rechazas una invitación", "Sie entschuldigen sich": "Te disculpas",
       "Sie bitten jemanden um etwas": "Pides algo a alguien", "Sie beschweren sich": "Te quejas",
       "Sie möchten einen Termin verschieben": "Quieres cambiar una cita", "Sie machen einen Vorschlag": "Haces una propuesta",
       "Sie sind derselben Meinung": "Opinas lo mismo", "Sie sind anderer Meinung": "Opinas otra cosa", "Sie sagen Ihre Meinung": "Dices tu opinión",
       "Sie haben etwas nicht verstanden": "No has entendido algo", "Sie bedanken sich": "Das las gracias",
       "Sie gratulieren": "Felicitas a alguien", "Sie möchten Informationen": "Quieres información"}
FUN["Sie bedanken sich"] = "Agradeces algo"
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "por la mañana", "nachmittags": "por la tarde", "abends": "por la noche", "am Wochenende": "el fin de semana"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Adecuado: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"En el texto falta: \1 – por ejemplo: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "A „%s“ se le escribe de manera %s: %s." % (m.group(1), "formal" if m.group(2) == "formell" else "informal", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Carta formal" if m.group(1) == "Formeller" else "Carta informal", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s aquí va con %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s va con %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s aquí va con %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ significa: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ significa: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Solo „%s“ tiene lugar %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "obligación / necesidad", "Fähigkeit / Möglichkeit": "capacidad / posibilidad",
         "Erlaubnis oder Verbot (mit nicht)": "permiso o (con „nicht“) prohibición", "Wunsch / Plan": "deseo / plan",
         "Auftrag von einer anderen Person": "encargo de otra persona"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Significado: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 significa: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"La expresión fija: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Comparación con \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Se trata de „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (contrarios)."),
])

PRAES = {"Einleitung": "introducción", "Gliederung": "estructura", "eigene Erfahrung": "experiencia propia",
         "Situation im Heimatland": "situación en tu país", "Vor- und Nachteile": "ventajas e inconvenientes", "Schluss": "conclusión"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden|es)\b")
KONJ = {"Bedingung": "condición", "Wunsch": "deseo", "Folge": "consecuencia", "Vergangenheit": "pasado", "Bitte": "petición cortés", "Rat": "consejo", "Pflicht": "obligación"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Imperativo con Sie: infinitivo + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Imperativo con du: sin \1 y sin la terminación -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s va %scon %s: %s" % (m.group(1), {"immer ": "siempre ", "hier ": "aquí ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s va %scon %s: „%s“." % (m.group(1), {"immer ": "siempre ", "hier ": "aquí ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"Lo correcto: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "La frase %s pertenece a la parte „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Sobre „\1“ el texto dice: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"En el texto pone: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"En nominativo (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Con \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"En los sustantivos compuestos el artículo lo decide la última palabra: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ significa: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "El verbo va al final → subordinada con la conjunción „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Después del verbo „möchte“ el infinitivo va al final."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Subordinada, sujeto „die Heizung“ → tercera persona del singular"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II en pasado: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II del verbo „können“ + infinitivo"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Después de „Lust haben“, infinitivo con „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Verbo modal en Konjunktiv II + infinitivo"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ es un verbo separable: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Forma Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Forma Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Pronombre relativo, plural, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Verbo modal + infinitivo sin „zu“"),
    ("Inhalt einer Mitteilung → dass", "Contenido de un mensaje → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Pregunta indirecta de sí o no → „ob“"),
    ("Vergleich: lauter als sonst", "Comparación: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Futuro → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Petición cortés → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Petición cortés: „würde“ + infinitivo"),
    ("prädikatives Adjektiv ohne Endung", "El adjetivo detrás del verbo no lleva terminación"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, el sustantivo „Klasse“ es femenino"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futuro: „ich werde“ + infinitivo"),
    ("„Monat“ ist maskulin → letzten Monat", "El sustantivo „Monat“ es masculino → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + hora = a partir de esa hora"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Causa + verbo al final"),
    ("Nebensatz, Verb am Ende", "Subordinada, verbo al final"),
    ("Modalverb + Infinitiv", "Verbo modal + infinitivo"),
    ("Vergleich → Komparativ", "Comparación → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Pregunta por el modo → „wie“"),
    ("Sie-Form, Präsens", "Forma Sie, presente"),
    ("Inhalt → dass", "Contenido → „dass“"),
    ("Bedingung → wenn", "Condición → „wenn“"),
    ("Gegensatz → obwohl", "Oposición → „obwohl“"),
    ("Grund → weil", "Causa → „weil“"),
    ("Preis → wie viel", "Precio → „wie viel“"),
    ("Uhrzeit → „um“", "Hora → „um“"),
    ("Uhrzeit → um", "Hora → „um“"),
    ("Verb am Ende → weil", "Verbo al final → „weil“"),
    ("Zukunft → morgen", "Futuro → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt con „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt con „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt con „sein“"),
    ("Perfekt von ankommen", "Perfekt del verbo „ankommen“"),
    ("Perfekt von bekommen", "Perfekt del verbo „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ es un verbo separable"),
    ("Adverb: besonders", "Adverbio: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ está en plural"),
    ("„ich“ + Modalverb", "„ich“ + verbo modal"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitivo"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = al final"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"¿Qué va en el hueco (\1)?"),
    (r"Was passt in die Lücke\?", r"¿Qué va en el hueco?"),
    (r"Welche Wörter passen in die Lücken\?", r"¿Qué palabras van en los huecos?"),
    (r"Welche Anzeige passt\?", r"¿Qué anuncio encaja?"),
    (r"Was steht im Text\?", r"¿Qué pone en el texto?"),
    (r"Was steht <b>nicht</b> im Text\?", r"¿Qué <b>no</b> pone en el texto?"),
    (r"Was steht nicht im Text\?", r"¿Qué no pone en el texto?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"¿Qué palabra no encaja con las demás?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"¿A qué tema pertenece la palabra \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"¿A qué parte de una presentación pertenece la frase \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "¿Qué frase encaja con la parte <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"¿Qué opina \1 sobre esto?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"¿Qué argumento da \1?"),
    (r"Wer ist dagegen\?", r"¿Quién está en contra?"),
    (r"Wer ist dafür\?", r"¿Quién está a favor?"),
    (r"Wozu benutzt man diesen Satz\?", r"¿Para qué sirve esta frase?"),
    (r"Was sagen oder schreiben Sie\?", r"¿Qué dices o escribes?"),
    (r"Was antworten Sie\?", r"¿Qué respondes?"),
    (r"Welcher Satz ist richtig\?", r"¿Qué frase es correcta?"),
    (r"Welcher Satz passt\?", r"¿Qué frase encaja?"),
    (r"Welcher Gruß passt am Ende\?", r"¿Qué despedida encaja al final?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"¿Qué frase encaja en una carta <b>formal</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"¿Qué frase encaja en un correo <b>informal</b> a „\1“?"),
    (r"Welche Anrede passt\?", r"¿Qué saludo encaja?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"¿Qué punto de contenido falta todavía?"),
    (r"^Aufgabe:", r"Tarea:"),
    (r"Wohin gehen Sie\?", r"¿Adónde vas?"),
    (r"In welchen Raum gehen Sie\?", r"¿A qué sala vas?"),
    (r"Ergänzen Sie das Perfekt:", r"Completa con el Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Completa con el Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Completa con la pasiva:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Completa con el Genitiv (poseedor: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Completa con el Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"¿Qué Partizip II va?"),
    (r"Welches Relativpronomen passt\?", r"¿Qué pronombre relativo va?"),
    (r"Welches Reflexivpronomen passt\?", r"¿Qué pronombre reflexivo va?"),
    (r"Welches Modalverb passt\?", r"¿Qué verbo modal va?"),
    (r"Welches Fragewort passt\?", r"¿Qué interrogativo va?"),
    (r"Welche Präposition passt\?", r"¿Qué preposición va?"),
    (r"Welcher Artikel passt\?", r"¿Qué artículo va?"),
    (r"Welche Endung ist richtig\?", r"¿Qué terminación es correcta?"),
    (r"Welche Form passt\?", r"¿Qué forma va?"),
    (r"Welches Verb passt\?", r"¿Qué verbo va?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"¿Qué palabra significa (casi) lo mismo que \1?"),
    (r"Welches Wort passt\?", r"¿Qué palabra va?"),
    (r"Was passt\?", r"¿Qué va?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Anuncio A", "Anzeige B": "Anuncio B", "Anzeige C": "Anuncio C", "Anzeige D": "Anuncio D", "Keine Anzeige passt.": "No encaja ningún anuncio.",
      "niemand": "nadie", "Er ist dafür.": "Está a favor.", "Er ist dagegen.": "Está en contra.", "Er ist noch unentschieden.": "Todavía no se ha decidido.",
      "Er sieht Vor- und Nachteile.": "Ve ventajas e inconvenientes.", "Sie ist dafür.": "Está a favor.", "Sie ist dagegen.": "Está en contra.",
      "Sie ist noch unentschieden.": "Todavía no se ha decidido.", "Sie sieht Vor- und Nachteile.": "Ve ventajas e inconvenientes."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "determinado", "unbestimmter": "indeterminado"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: de %s h." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "Artículo %s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"El mismo sujeto en las dos partes → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Sujetos distintos → \1 + subordinada."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 expresa igualdad."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Significado: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
