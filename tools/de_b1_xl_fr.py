# -*- coding: utf-8 -*-
"""French pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A French noun comes before a German word (le verbe „helfen“, la conjonction „weil“).
The French words "des" and "es" are also German: ALLOW lets them through the German check of de_b1_xl.
Write a normal space before : ; ? ! (drv.make turns it into a no-break space) and ’ for apostrophes."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "masculin", "feminin": "féminin", "neutral": "neutre", "Plural": "pluriel"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "santé", "Arbeit": "travail", "Einkaufen": "achats", "Verkehr": "transports", "Freizeit": "loisirs",
         "Ämter und Behörden": "administrations", "Schule und Kita": "école et crèche", "Wohnen": "logement"}
DAY = {"Montag": "le lundi", "Dienstag": "le mardi", "Mittwoch": "le mercredi", "Donnerstag": "le jeudi", "Freitag": "le vendredi",
       "Samstag": "le samedi", "Sonntag": "le dimanche"}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"Le texte ne dit pas \1, mais : \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"Le texte ne dit pas \1, mais : „\2“"),
    (r"Im Text steht: Q$", r"Le texte dit : \1"),
    (r"Im Text steht: (.+)$", r"Le texte dit : „\1“"),
    (r"^Richtig ist: Q", r"La bonne réponse : \1"),
    (r"^Richtig ist: (.+)$", r"La bonne réponse : „\1“"),
    (r"^Richtig: Q\.? ?", r"La bonne réponse : \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Seule l’annonce \1 correspond à tous les souhaits."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Chaque annonce pose problème sur un point."),
    (r"\b([A-E]): passt nicht zu Q\.", r"L’annonce \1 ne correspond pas à ce souhait : \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Pour cela, tu vas à : \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 C’est possible dans ce magasin : „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 Le service compétent est „\2“ : „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Pour ce souhait, le bon rayon est \1."),
    (r"^Er ist in (.+?)\.$", r"Il se trouve : „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Il n’y a que „%s“ %s." % (m.group(1), DAY[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "Pour %s, on lit : %s." % (DAY[m.group(1)], m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s, c’est ouvert jusqu’à %s h." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s, c’est ouvert jusqu’à %s h %s." % (cap(DAY[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 est clairement pour."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 est clairement contre."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 est pour."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 est contre."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 cite un avantage et un inconvénient et ne se décide pas."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 dit ne pas s’être encore décidé(e)."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 écrit : \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Les arguments contre ne comptent pas beaucoup pour cette personne."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Les arguments pour ne convainquent pas cette personne."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Aucune des trois personnes n’est clairement contre."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Aucune des trois personnes n’est clairement pour."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Une réponse qui convient : \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Ce qui convient : \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formel : \1 (forme Sie, poli, sans langage familier)."),
    (r"^Q gehört zum Teil Q\.", r"La phrase \1 appartient à la partie \2."),
    (r"^Die Antwort Q passt zu Q\.", r"La réponse \1 correspond à : \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "Les mots %s, %s et %s appartiennent au thème „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "Le mot %s appartient au thème „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"L’expression figée : \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"Le Partizip II du verbe \1 : \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"Le verbe \1 forme son Perfekt avec l’auxiliaire \2 : „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum du verbe \1 : „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"Le Präteritum du verbe \1 à la personne \2 : „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Sens : \1 : „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Dans la principale, le verbe se place en position \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Quand \1 est au début, le sujet vient après le verbe ; le préfixe \2 va à la fin."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Quand \1 est au début, le sujet vient après le verbe."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"Dans la subordonnée introduite par \1, le verbe conjugué va à la fin : „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"Le mot \1 exprime une cause ; le verbe va à la fin de la subordonnée."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"Le mot \1 exprime une cause ; ensuite vient l’ordre normal (sujet – verbe)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"Le mot \1 exprime une conséquence ; juste après vient le verbe."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"Le mot \1 exprime une opposition ; ensuite vient l’ordre normal."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"Le mot \1 exprime une opposition ; juste après vient le verbe."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"Le mot \1 exprime une concession (bien que) ; le verbe va à la fin."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "Le nom auquel il se rapporte : %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Sujet de la relative → Nominativ : „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Complément à l’accusatif (Akkusativ) dans la relative : „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Préposition %s + %s : „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …) : „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Possession → Genitiv (dessen/deren) : „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"Le verbe \1 a un complément à l’accusatif (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"Le nom \1 suit la déclinaison faible (-n) : à l’accusatif et au datif, \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Après \1, l’infinitif se construit avec \2 (pour les verbes séparables, entre le préfixe et le verbe)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Après \1, l’infinitif se construit avec \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Après les verbes de modalité (et après \1), l’infinitif s’emploie sans \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Après le verbe \1, l’infinitif va à la fin."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Passif avec un verbe de modalité : verbe de modalité + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Passif au Präteritum : „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Passif au présent : „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Passif au Perfekt : sein + Partizip II + \1 (pas \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "Le nom %s est %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "Le nom %s est %s : „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "Le nom %s est %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 se construit avec le datif (Dativ) : „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Pronom réfléchi à l’accusatif (Akkusativ) : „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Pronom réfléchi au datif (Dativ), car il y a déjà un complément à l’accusatif : „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Question sur une chose avec la préposition \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Après le comparatif (Komparativ), on emploie \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"Le mot \1 annonce la proposition avec „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"Le verbe est à la fin → subordonnée avec \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II du verbe \1 + infinitif"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt : „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt avec \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt avec \2"),
    (r"^Perfekt von (\w+)", r"Perfekt du verbe „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ est un verbe séparable : „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ est un verbe séparable"),
    (r"^Q ist Plural", r"\1 est au pluriel"),
])

FUN = {"Sie laden jemanden ein": "Tu invites quelqu’un", "Sie nehmen eine Einladung an": "Tu acceptes une invitation",
       "Sie sagen eine Einladung ab": "Tu refuses une invitation", "Sie entschuldigen sich": "Tu t’excuses",
       "Sie bitten jemanden um etwas": "Tu demandes quelque chose à quelqu’un", "Sie beschweren sich": "Tu te plains",
       "Sie möchten einen Termin verschieben": "Tu veux déplacer un rendez-vous", "Sie machen einen Vorschlag": "Tu fais une proposition",
       "Sie sind derselben Meinung": "Tu es du même avis", "Sie sind anderer Meinung": "Tu n’es pas du même avis", "Sie sagen Ihre Meinung": "Tu donnes ton avis",
       "Sie haben etwas nicht verstanden": "Tu n’as pas compris quelque chose", "Sie bedanken sich": "Tu remercies quelqu’un",
       "Sie gratulieren": "Tu félicites quelqu’un", "Sie möchten Informationen": "Tu veux des informations"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "le matin", "nachmittags": "l’après-midi", "abends": "le soir", "am Wochenende": "le week-end"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Ce qui convient : %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Il manque dans le texte : \1 – par exemple : \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "À „%s“, on écrit de façon %s : %s." % (m.group(1), "formelle" if m.group(2) == "formell" else "familière", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Lettre formelle" if m.group(1) == "Formeller" else "Lettre familière", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s se construit ici avec le cas %s : „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s se construit avec le cas %s : „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s se construit ici avec le cas %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ signifie : \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ signifie : „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Seul „%s“ a lieu %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "obligation / nécessité", "Fähigkeit / Möglichkeit": "capacité / possibilité",
         "Erlaubnis oder Verbot (mit nicht)": "permission ou (avec „nicht“) interdiction", "Wunsch / Plan": "souhait / projet",
         "Auftrag von einer anderen Person": "demande d’une autre personne"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Sens : %s : „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 signifie : „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"L’expression figée : \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Comparaison avec \1 → Komparativ : „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Il s’agit de „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (contraires)."),
])

PRAES = {"Einleitung": "introduction", "Gliederung": "plan", "eigene Erfahrung": "expérience personnelle",
         "Situation im Heimatland": "situation dans ton pays", "Vor- und Nachteile": "avantages et inconvénients", "Schluss": "conclusion"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden|es|des)\b")
KONJ = {"Bedingung": "condition", "Wunsch": "souhait", "Folge": "conséquence", "Vergangenheit": "passé", "Bitte": "demande polie", "Rat": "conseil", "Pflicht": "obligation"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Impératif avec Sie : infinitif + Sie : „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Impératif avec du : sans \1 et sans la terminaison -st : \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s se construit %savec le cas %s : %s" % (m.group(1), {"immer ": "toujours ", "hier ": "ici ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s se construit %savec le cas %s : „%s“." % (m.group(1), {"immer ": "toujours ", "hier ": "ici ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II : „\1“ : \2"),
    (r"^Richtig: ([^\u2060]+)$", r"La bonne réponse : „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s : %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "La phrase %s appartient à la partie „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Sur „\1“, le texte dit : \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"Le texte dit : „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"Au nominatif (Nominativ) : „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv : „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Avec \1 : „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Dans les noms composés, c’est le dernier mot qui donne l’article : „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ signifie : „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "Le verbe est à la fin → subordonnée avec la conjonction „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Après le verbe „möchte“, l’infinitif va à la fin."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Subordonnée, sujet „die Heizung“ → troisième personne du singulier"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II au passé : „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II du verbe „können“ + infinitif"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Après „Lust haben“, infinitif avec „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Verbe de modalité au Konjunktiv II + infinitif"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ est un verbe séparable : „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Forme Sie : „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Forme Sie : „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Pronom relatif, pluriel, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Verbe de modalité + infinitif sans „zu“"),
    ("Inhalt einer Mitteilung → dass", "Contenu d’un message → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Question indirecte fermée (oui ou non) → „ob“"),
    ("Vergleich: lauter als sonst", "Comparaison : „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Futur → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Demande polie → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Demande polie : „würde“ + infinitif"),
    ("prädikatives Adjektiv ohne Endung", "L’adjectif attribut (après le verbe) ne prend pas de terminaison"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, le nom „Klasse“ est féminin"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ : „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur : „ich werde“ + infinitif"),
    ("„Monat“ ist maskulin → letzten Monat", "Le nom „Monat“ est masculin → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt : „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + heure = à partir de cette heure"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Cause + verbe à la fin"),
    ("Nebensatz, Verb am Ende", "Subordonnée, verbe à la fin"),
    ("Modalverb + Infinitiv", "Verbe de modalité + infinitif"),
    ("Vergleich → Komparativ", "Comparaison → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Question sur la manière → „wie“"),
    ("Sie-Form, Präsens", "Forme Sie, présent"),
    ("Inhalt → dass", "Contenu → „dass“"),
    ("Bedingung → wenn", "Condition → „wenn“"),
    ("Gegensatz → obwohl", "Opposition → „obwohl“"),
    ("Grund → weil", "Cause → „weil“"),
    ("Preis → wie viel", "Prix → „wie viel“"),
    ("Uhrzeit → „um“", "Heure → „um“"),
    ("Uhrzeit → um", "Heure → „um“"),
    ("Verb am Ende → weil", "Verbe à la fin → „weil“"),
    ("Zukunft → morgen", "Futur → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt avec „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt avec „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt avec „sein“"),
    ("Perfekt von ankommen", "Perfekt du verbe „ankommen“"),
    ("Perfekt von bekommen", "Perfekt du verbe „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ est un verbe séparable"),
    ("Adverb: besonders", "Adverbe : „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ est au pluriel"),
    ("„ich“ + Modalverb", "„ich“ + verbe de modalité"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitif"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = à la fin"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"Que faut-il mettre dans le trou (\1) ?"),
    (r"Was passt in die Lücke\?", r"Que faut-il mettre dans le trou ?"),
    (r"Welche Wörter passen in die Lücken\?", r"Quels mots faut-il mettre dans les trous ?"),
    (r"Welche Anzeige passt\?", r"Quelle annonce convient ?"),
    (r"Was steht im Text\?", r"Qu’est-ce qui est écrit dans le texte ?"),
    (r"Was steht <b>nicht</b> im Text\?", r"Qu’est-ce qui n’est <b>pas</b> écrit dans le texte ?"),
    (r"Was steht nicht im Text\?", r"Qu’est-ce qui n’est pas écrit dans le texte ?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Quel mot ne va pas avec les autres ?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"À quel thème appartient le mot \1 ?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"À quelle partie d’une présentation appartient la phrase \1 ?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Quelle phrase convient pour la partie <b>%s</b> (%s) ?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"Qu’en pense \1 ?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Quel argument donne \1 ?"),
    (r"Wer ist dagegen\?", r"Qui est contre ?"),
    (r"Wer ist dafür\?", r"Qui est pour ?"),
    (r"Wozu benutzt man diesen Satz\?", r"À quoi sert cette phrase ?"),
    (r"Was sagen oder schreiben Sie\?", r"Que dis-tu ou qu’écris-tu ?"),
    (r"Was antworten Sie\?", r"Que réponds-tu ?"),
    (r"Welcher Satz ist richtig\?", r"Quelle phrase est correcte ?"),
    (r"Welcher Satz passt\?", r"Quelle phrase convient ?"),
    (r"Welcher Gruß passt am Ende\?", r"Quelle formule finale convient ?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Quelle phrase convient pour une lettre <b>formelle</b> ?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Quelle phrase convient pour un courriel <b>familier</b> à „\1“ ?"),
    (r"Welche Anrede passt\?", r"Quelle formule d’appel convient ?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Quel point de contenu manque encore ?"),
    (r"^Aufgabe:", r"Consigne :"),
    (r"Wohin gehen Sie\?", r"Où vas-tu ?"),
    (r"In welchen Raum gehen Sie\?", r"Dans quelle salle vas-tu ?"),
    (r"Ergänzen Sie das Perfekt:", r"Complète au Perfekt :"),
    (r"Ergänzen Sie das Präteritum:", r"Complète au Präteritum :"),
    (r"Ergänzen Sie das Passiv:", r"Complète au passif :"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Complète au Genitiv (possesseur : "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Complète au Konjunktiv II (%s) :" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Quel Partizip II convient ?"),
    (r"Welches Relativpronomen passt\?", r"Quel pronom relatif convient ?"),
    (r"Welches Reflexivpronomen passt\?", r"Quel pronom réfléchi convient ?"),
    (r"Welches Modalverb passt\?", r"Quel verbe de modalité convient ?"),
    (r"Welches Fragewort passt\?", r"Quel mot interrogatif convient ?"),
    (r"Welche Präposition passt\?", r"Quelle préposition convient ?"),
    (r"Welcher Artikel passt\?", r"Quel article convient ?"),
    (r"Welche Endung ist richtig\?", r"Quelle terminaison est correcte ?"),
    (r"Welche Form passt\?", r"Quelle forme convient ?"),
    (r"Welches Verb passt\?", r"Quel verbe convient ?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Quel mot a (presque) le même sens que \1 ?"),
    (r"Welches Wort passt\?", r"Quel mot convient ?"),
    (r"Was passt\?", r"Qu’est-ce qui convient ?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Annonce A", "Anzeige B": "Annonce B", "Anzeige C": "Annonce C", "Anzeige D": "Annonce D", "Keine Anzeige passt.": "Aucune annonce ne convient.",
      "niemand": "personne", "Er ist dafür.": "Il est pour.", "Er ist dagegen.": "Il est contre.", "Er ist noch unentschieden.": "Il ne s’est pas encore décidé.",
      "Er sieht Vor- und Nachteile.": "Il voit des avantages et des inconvénients.", "Sie ist dafür.": "Elle est pour.", "Sie ist dagegen.": "Elle est contre.",
      "Sie ist noch unentschieden.": "Elle ne s’est pas encore décidée.", "Sie sieht Vor- und Nachteile.": "Elle voit des avantages et des inconvénients."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "défini", "unbestimmter": "indéfini"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s : %s." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "Article %s, %s, %s : %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"Le même sujet dans les deux parties → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Sujets différents → \1 + subordonnée."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 exprime l’égalité."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Sens : \1 : „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt : „\2“.")])
