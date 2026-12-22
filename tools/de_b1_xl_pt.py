# -*- coding: utf-8 -*-
"""Brazilian Portuguese pack for de_b1_xl: frame rules for instructions (RQ), explanations (RE) and meta choices (CH).
In a pattern, Q is a quoted German part („…“, a text or a table) and stays as it is; W is unquoted German.
A Portuguese noun comes before a German word (o verbo „helfen“, a conjunção „weil“). The reader is "você".
The Portuguese word "das" is also German: ALLOW lets it through. Never write "Uhr" (write "às 18h")."""
import re

T = r"(\u2060\d+\u2060)"


def R(rows):
    out = []
    for p, r in rows:
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])Q(?![A-Za-zäöüß])", lambda m: T, p)
        p = re.sub(r"(?<![A-Za-zÄÖÜäöüß])W(?![A-Za-zäöüß])", lambda m: r"([^.;:→\u2060]+?)", p)
        out.append((re.compile(p), r))
    return out


GR = {"maskulin": "masculino", "feminin": "feminino", "neutral": "neutro", "Plural": "plural"}
CASE = {"Nominativ": "Nominativ", "Akkusativ": "Akkusativ", "Dativ": "Dativ", "Genitiv": "Genitiv"}
TOPIC = {"Gesundheit": "saúde", "Arbeit": "trabalho", "Einkaufen": "compras", "Verkehr": "transporte", "Freizeit": "lazer",
         "Ämter und Behörden": "órgãos públicos", "Schule und Kita": "escola e creche", "Wohnen": "moradia"}
DAY = {"Montag": "segunda-feira", "Dienstag": "terça-feira", "Mittwoch": "quarta-feira", "Donnerstag": "quinta-feira", "Freitag": "sexta-feira",
       "Samstag": "sábado", "Sonntag": "domingo"}
DAYN = {k: ("no " if k in ("Samstag", "Sonntag") else "na ") + v for k, v in DAY.items()}
G = "(maskulin|feminin|neutral|Plural)"
K = "(Nominativ|Akkusativ|Dativ|Genitiv)"
TOP = "(Gesundheit|Arbeit|Einkaufen|Verkehr|Freizeit|Ämter und Behörden|Schule und Kita|Wohnen)"
D_ = "(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)"


def cap(s):
    return s[:1].upper() + s[1:]


RE = R([
    # ---- reading
    (r"^Im Text steht nicht Q, sondern: Q", r"O texto não diz \1, mas: \2"),
    (r"Im Text steht nicht Q, sondern: (.+)$", r"O texto não diz \1, mas: „\2“"),
    (r"Im Text steht: Q$", r"O texto diz: \1"),
    (r"Im Text steht: (.+)$", r"O texto diz: „\1“"),
    (r"^Richtig ist: Q", r"A resposta certa: \1"),
    (r"^Richtig ist: (.+)$", r"A resposta certa: „\1“"),
    (r"^Richtig: Q\.? ?", r"A resposta certa: \1. "),
    (r"^Nur Anzeige ([A-E]) passt zu allen Wünschen\.", r"Só o anúncio \1 atende a todos os desejos."),
    (r"^Jede Anzeige passt in einem Punkt nicht\.", r"Cada anúncio falha em um ponto."),
    (r"\b([A-E]): passt nicht zu Q\.", r"O anúncio \1 não atende a este desejo: \2."),
    (r"^Q Dafür gehen Sie zu Q: (.+?)\.$", r"\1 Para isso, você vai a: \2 („\3“)."),
    (r"^Q Das geht in diesem Geschäft: (.+?)\.$", r"\1 Isso é possível nesta loja: „\2“."),
    (r"^Q Dafür ist das (.+?) zuständig: (.+?)\.$", r"\1 O setor responsável é „\2“: „\3“."),
    (r"Für diesen Wunsch ist der Bereich Q richtig\.", r"Para este desejo, a seção certa é \1."),
    (r"^Er ist in (.+?)\.$", r"Fica em: „\1“."),
    (r"^Nur diese(?:r|s)? (.+?) ist am " + D_ + r"\.", lambda m: "Só „%s“ acontece %s." % (m.group(1), DAYN[m.group(2)])),
    (r"^Am " + D_ + r" steht Q\.", lambda m: "%s, lê-se: %s." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+) Uhr geöffnet\.", lambda m: "%s, abre até as %sh." % (cap(DAYN[m.group(1)]), m.group(2))),
    (r"^Am " + D_ + r" ist bis (\d+):(\d+) Uhr geöffnet\.", lambda m: "%s, abre até as %sh%s." % (cap(DAYN[m.group(1)]), m.group(2), m.group(3))),
    # ---- opinions
    (r"^([A-Z][a-z]+) ist klar dafür\.", r"\1 é claramente a favor."),
    (r"^([A-Z][a-z]+) ist klar dagegen\.", r"\1 é claramente contra."),
    (r"^([A-Z][a-z]+) ist dafür\.", r"\1 é a favor."),
    (r"^([A-Z][a-z]+) ist dagegen\.", r"\1 é contra."),
    (r"^([A-Z][a-z]+) nennt einen Vorteil und einen Nachteil und entscheidet sich nicht\.", r"\1 cita uma vantagem e uma desvantagem e não decide."),
    (r"^([A-Z][a-z]+) sagt, dass (?:er|sie) sich noch nicht entschieden hat\.", r"\1 diz que ainda não decidiu."),
    (r"^([A-Z][a-z]+) schreibt: Q", r"\1 escreve: \2"),
    (r"^Gegenargumente sind für (?:ihn|sie) nicht so wichtig\.", r"Os argumentos contrários não pesam muito para essa pessoa."),
    (r"^Die Argumente dafür überzeugen (?:ihn|sie) nicht\.", r"Os argumentos a favor não convencem essa pessoa."),
    (r"^Keine der drei Personen ist klar dagegen\.", r"Nenhuma das três pessoas é claramente contra."),
    (r"^Keine der drei Personen ist klar dafür\.", r"Nenhuma das três pessoas é claramente a favor."),
    # ---- speaking and writing
    (r"^Passende Antwort: Q", r"Uma resposta adequada: \1"),
    (r"^Passend: Q \((.+?)\)\.", r"Adequado: \1 („\2“)."),
    (r"^Q → (.+?)\.$", r"\1 → „\2“."),
    (r"^Formell: Q \(Sie-Form, höflich, ohne Umgangssprache\)\.", r"Formal: \1 (forma Sie, educada, sem linguagem coloquial)."),
    (r"^Q gehört zum Teil Q\.", r"A frase \1 pertence à parte \2."),
    (r"^Die Antwort Q passt zu Q\.", r"A resposta \1 combina com: \2."),
    # ---- vocabulary
    (r"^Q, Q und Q gehören zum Thema " + TOP + r"\.", lambda m: "As palavras %s, %s e %s pertencem ao tema „%s“." % (m.group(1), m.group(2), m.group(3), TOPIC[m.group(4)])),
    (r"^Q gehört zum Thema " + TOP + r"\.", lambda m: "A palavra %s pertence ao tema „%s“." % (m.group(1), TOPIC[m.group(2)])),
    (r"^Q \(= (.+?)\)\.", r"\1 (= „\2“)."),
    (r"^Die feste Verbindung ist Q\.", r"A expressão fixa: \1."),
    # ---- grammar
    (r"^Das Partizip II von Q ist Q\.", r"O Partizip II do verbo \1: \2."),
    (r"^Q bildet das Perfekt mit Q: (.+)$", r"O verbo \1 forma o Perfekt com o auxiliar \2: „\3“"),
    (r"^Präteritum von Q: (.+?)\.$", r"Präteritum do verbo \1: „\2“."),
    (r"^Das Präteritum von Q in der (\d)\. Person heißt (.+?)\.", r"O Präteritum do verbo \1 na pessoa \2: „\3“."),
    (r"^Die Bedeutung ist Q: (.+)$", r"Sentido: \1: „\2“"),
    (r"^Im Hauptsatz steht das Verb an Position (\d)\.", r"Na oração principal, o verbo fica na posição \1."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb; das Präfix Q steht am Ende\.", r"Quando \1 está no início, o sujeito vem depois do verbo; o prefixo \2 vai para o final."),
    (r"^Steht Q am Anfang, kommt das Subjekt nach dem Verb\.", r"Quando \1 está no início, o sujeito vem depois do verbo."),
    (r"^Im Nebensatz nach Q steht das konjugierte Verb am Ende: (.+)$", r"Na oração subordinada com \1, o verbo conjugado vai para o final: „\2“"),
    (r"^Q nennt einen Grund; das Verb steht am Ende des Nebensatzes\.", r"A palavra \1 expressa uma causa; o verbo vai para o final da subordinada."),
    (r"^Q nennt einen Grund; danach kommt die normale Wortstellung \(Subjekt – Verb\)\.", r"A palavra \1 expressa uma causa; depois vem a ordem normal (sujeito – verbo)."),
    (r"^Q nennt eine Folge; danach steht zuerst das Verb\.", r"A palavra \1 expressa uma consequência; logo depois vem o verbo."),
    (r"^Q zeigt einen Gegensatz; danach kommt die normale Wortstellung\.", r"A palavra \1 expressa uma oposição; depois vem a ordem normal."),
    (r"^Q zeigt einen Gegensatz; danach steht zuerst das Verb\.", r"A palavra \1 expressa uma oposição; logo depois vem o verbo."),
    (r"^Q nennt einen Gegengrund; das Verb steht am Ende\.", r"A palavra \1 expressa uma concessão (embora); o verbo vai para o final."),
    (r"^Das Bezugswort ist Q \(" + G + r"\)\.", lambda m: "A palavra de referência: %s (%s)." % (m.group(1), GR[m.group(2)])),
    (r"^Subjekt im Relativsatz → Nominativ: (\w+)\.", r"Sujeito da oração relativa → Nominativ: „\1“."),
    (r"^Akkusativ-Objekt im Relativsatz: (\w+)\.", r"Complemento no acusativo (Akkusativ) na oração relativa: „\1“."),
    (r"^Präposition Q \+ " + K + r": (\w+)\.", lambda m: "Preposição %s + %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Dativ \(helfen, schreiben, geben, danken …\): (\w+)\.", r"Dativ (helfen, schreiben, geben, danken …): „\1“."),
    (r"^Besitz → Genitiv \(dessen/deren\): (\w+)\.", r"Posse → Genitiv (dessen/deren): „\1“."),
    (r"^Q hat ein Akkusativ-Objekt\.", r"O verbo \1 tem um complemento no acusativo (Akkusativ)."),
    (r"^Q gehört zur n-Deklination: im Akkusativ und Dativ Q\.", r"O substantivo \1 segue a declinação fraca (-n): no acusativo e no dativo, \2."),
    (r"^Nach Q steht der Infinitiv mit Q \(bei trennbaren Verben zwischen Präfix und Verb\)\.", r"Depois de \1, o infinitivo vem com \2 (nos verbos separáveis, entre o prefixo e o verbo)."),
    (r"^Nach Q steht der Infinitiv mit Q\.", r"Depois de \1, o infinitivo vem com \2."),
    (r"^Nach Modalverben \(und Q\) steht der Infinitiv ohne Q\.", r"Depois dos verbos modais (e de \1), o infinitivo vem sem \2."),
    (r"^Nach Q steht der Infinitiv am Ende\.", r"Depois do verbo \1, o infinitivo vai para o final."),
    (r"^Passiv mit Modalverb: Modalverb \+ Partizip II \+ Q\.", r"Voz passiva com verbo modal: verbo modal + Partizip II + \1."),
    (r"^Passiv Präteritum: (wurde|wurden) \+ Partizip II\.", r"Voz passiva no Präteritum: „\1“ + Partizip II."),
    (r"^Passiv Präsens: (wird|werden) \+ Partizip II\.", r"Voz passiva no presente: „\1“ + Partizip II."),
    (r"^Passiv Perfekt: sein \+ Partizip II \+ Q \(nicht Q\)\.", r"Voz passiva no Perfekt: sein + Partizip II + \1 (e não \2)."),
    (r"^Q ist " + G + r" → (\w+)\.", lambda m: "O substantivo %s é %s → „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r": (.+?)\.$", lambda m: "O substantivo %s é %s: „%s“." % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q ist " + G + r" → (.+?)$", lambda m: "O substantivo %s é %s → „%s“" % (m.group(1), GR[m.group(2)], m.group(3))),
    (r"^Q steht mit Dativ: (.+?)\.", r"\1 se constrói com o dativo (Dativ): „\2“."),
    (r"^Reflexivpronomen im Akkusativ: (\w+)\.", r"Pronome reflexivo no acusativo (Akkusativ): „\1“."),
    (r"^Reflexivpronomen im Dativ \(es gibt schon ein Akkusativ-Objekt\): (\w+)\.", r"Pronome reflexivo no dativo (Dativ), porque já existe um complemento no acusativo: „\1“."),
    (r"^Frage nach einer Sache mit Q → Q\.", r"Pergunta sobre uma coisa com a preposição \1 → \2."),
    (r"^Nach dem Komparativ steht Q\.", r"Depois do comparativo (Komparativ), usa-se \1."),
    (r"^Q verweist auf den dass-Satz → Q\.", r"A palavra \1 antecipa a oração com „dass“ → \2."),
    (r"^Das Verb steht am Ende → Nebensatz mit Q\.", r"O verbo está no final → oração subordinada com \1."),
    (r"^Konjunktiv II von Q \+ Infinitiv", r"Konjunktiv II do verbo \1 + infinitivo"),
    (r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“."),
    (r"^Q → Perfekt mit Q", r"\1 → Perfekt com \2"),
    (r"^(\w+) → Perfekt mit Q", r"„\1“ → Perfekt com \2"),
    (r"^Perfekt von (\w+)", r"Perfekt do verbo „\1“"),
    (r"^(\w+) ist trennbar: (.+)$", r"„\1“ é um verbo separável: „\2“"),
    (r"^(\w+) ist trennbar", r"„\1“ é um verbo separável"),
    (r"^Q ist Plural", r"\1 está no plural"),
])

FUN = {"Sie laden jemanden ein": "Você convida alguém", "Sie nehmen eine Einladung an": "Você aceita um convite",
       "Sie sagen eine Einladung ab": "Você recusa um convite", "Sie entschuldigen sich": "Você pede desculpas",
       "Sie bitten jemanden um etwas": "Você pede algo a alguém", "Sie beschweren sich": "Você reclama",
       "Sie möchten einen Termin verschieben": "Você quer remarcar um compromisso", "Sie machen einen Vorschlag": "Você faz uma proposta",
       "Sie sind derselben Meinung": "Você concorda", "Sie sind anderer Meinung": "Você não concorda", "Sie sagen Ihre Meinung": "Você dá a sua opinião",
       "Sie haben etwas nicht verstanden": "Você não entendeu algo", "Sie bedanken sich": "Você agradece",
       "Sie gratulieren": "Você dá os parabéns", "Sie möchten Informationen": "Você quer informações"}
FUNP = "(" + "|".join(sorted(FUN, key=len, reverse=True)) + ")"
TIME = {"vormittags": "de manhã", "nachmittags": "à tarde", "abends": "à noite", "am Wochenende": "no fim de semana"}
RE[:0] = R([
    (r"^Passend: Q \(" + FUNP + r"\)\.", lambda m: "Adequado: %s (%s)." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Q → " + FUNP + r"\.", lambda m: "%s → %s." % (m.group(1), FUN[m.group(2)].lower())),
    (r"^Im Text fehlt: Q – zum Beispiel: Q", r"Falta no texto: \1 – por exemplo: \2"),
    (r"^An (.+?) schreibt man (formell|informell): Q\.", lambda m: "Para „%s“, escreve-se de modo %s: %s." % (m.group(1), "formal" if m.group(2) == "formell" else "informal", m.group(3))),
    (r"^(Formeller|Informeller) Brief → Q\.", lambda m: "%s → %s." % ("Carta formal" if m.group(1) == "Formeller" else "Carta informal", m.group(2))),
    (r"^Q steht hier mit " + K + r": (.+?)\.$", lambda m: "%s aqui se constrói com o caso %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht mit " + K + r": (.+?)\.$", lambda m: "%s se constrói com o caso %s: „%s“." % (m.group(1), CASE[m.group(2)], m.group(3))),
    (r"^Q steht hier mit " + K + r"$", lambda m: "%s aqui se constrói com o caso %s" % (m.group(1), CASE[m.group(2)])),
    (r"^(der|die|das) ([^:\u2060]+): Q$", r"„\1 \2“ significa: \3"),
    (r"^(der|die|das) ([^:\u2060]+): ([^\u2060]+?)\.?$", r"„\1 \2“ significa: „\3“."),
    (r"^Nur diese(?:r|s)? (.+?) findet (vormittags|nachmittags|abends|am Wochenende) statt\.",
     lambda m: "Só „%s“ acontece %s." % (m.group(1), TIME[m.group(2)])),
])

MODAL = {"Pflicht / Notwendigkeit": "obrigação / necessidade", "Fähigkeit / Möglichkeit": "capacidade / possibilidade",
         "Erlaubnis oder Verbot (mit nicht)": "permissão ou (com „nicht“) proibição", "Wunsch / Plan": "desejo / plano",
         "Auftrag von einer anderen Person": "tarefa dada por outra pessoa"}
RE[:0] = R([
    (r"^Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: (.+)$", lambda m: "Sentido: %s: „%s“" % (MODAL[m.group(1)], m.group(2))),
    (r"^Q bedeutet: (.+?)\.$", r"\1 significa: „\2“."),
    (r"^Die feste Verbindung heißt Q \(= (.+?)\)\.$", r"A expressão fixa: \1 (= „\2“)."),
    (r"^Vergleich mit Q → Komparativ: (\S+?)\.$", r"Comparação com \1 → Komparativ: „\2“."),
    (r"^Q Das ist ein(?:e)? (.+?)\.$", r"\1 Trata-se de „\2“."),
    (r"^Q (Ich .+?)\.$", r"\1 „\2.“"),
    (r"^([^=↔.\u2060]+?) = ([^=↔.\u2060]+?)\.$", r"„\1“ = „\2“."),
    (r"^([^=↔.\u2060]+?) ↔ ([^=↔.\u2060]+?)\.$", r"„\1“ ↔ „\2“ (antônimos)."),
])

PRAES = {"Einleitung": "introdução", "Gliederung": "estrutura", "eigene Erfahrung": "experiência pessoal",
         "Situation im Heimatland": "situação no seu país", "Vor- und Nachteile": "vantagens e desvantagens", "Schluss": "conclusão"}
PRE = [("„Erlaubnis oder (mit „nicht“) Verbot“", "„Erlaubnis oder Verbot (mit nicht)“"), ("“.“", "“")]
PRE_RE = [(re.compile(r": (Erdgeschoss|Untergeschoss|\d\. Stock)\."), r": „\1“."),
          (re.compile(r"Die Bedeutung ist „(" + "|".join(re.escape(k) for k in MODAL) + r")“: "), lambda m: "Die Bedeutung ist " + MODAL[m.group(1)] + ": ")]
ALLOW = re.compile(r"(?<=\()(?:Einleitung|Gliederung|eigene Erfahrung|Situation im Heimatland|Vor- und Nachteile|Schluss)(?=\))|"
                   r"\b(Präteritum|Perfekt|Partizip II|Partizip|Konjunktiv II|Sie|du|ihr|Futur|Imperativ|sein|haben|werden|das)\b")
KONJ = {"Bedingung": "condição", "Wunsch": "desejo", "Folge": "consequência", "Vergangenheit": "passado", "Bitte": "pedido educado", "Rat": "conselho", "Pflicht": "obrigação"}
RE[:0] = R([
    (r"^(Sie|du)-Imperativ: (.+)$", None),
    (r"^Sie-Imperativ: Infinitiv \+ Sie: (.+)$", r"Imperativo com Sie: infinitivo + Sie: „\1“"),
    (r"^du-Imperativ: ohne Q und ohne Endung -st: Q", r"Imperativo com du: sem \1 e sem a terminação -st: \2"),
    (r"^Q steht (immer |hier )?mit " + K + r": Q", lambda m: "%s se constrói %scom o caso %s: %s" % (m.group(1), {"immer ": "sempre ", "hier ": "aqui ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Q steht (immer |hier )?mit " + K + r": (.+?)\.?$", lambda m: "%s se constrói %scom o caso %s: „%s“." % (m.group(1), {"immer ": "sempre ", "hier ": "aqui ", None: ""}[m.group(2)], CASE[m.group(3)], m.group(4))),
    (r"^Konjunktiv II: (.+?): Q", r"Konjunktiv II: „\1“: \2"),
    (r"^Richtig: ([^\u2060]+)$", r"A resposta certa: „\1“"),
    (r"^(" + "|".join(re.escape(k) for k in PRAES) + r"): Q\.?$", lambda m: "%s: %s" % (cap(PRAES[m.group(1)]), m.group(2))),
    (r"^Q gehört zum Teil „(" + "|".join(re.escape(k) for k in PRAES) + r")“\.", lambda m: "A frase %s pertence à parte „%s“ (%s)." % (m.group(1), m.group(2), PRAES[m.group(2)])),
    (r"^Im Text steht: Über (.+?) steht im Text: Q$", r"Sobre „\1“, o texto diz: \2"),
    (r"^Im Text steht: ([^\u2060]+?): Q$", r"O texto diz: „\1:“ \2"),
    (r"^Im Nominativ: (.+?)\.$", r"No nominativo (Nominativ): „\1“."),
    (r"^Genitiv: (.+?)\.$", r"Genitiv: „\1“."),
    (r"^Mit Q: ([^→.]+?) → ([^→.]+?)\.$", r"Com \1: „\2“ → „\3“."),
    (r"^Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: (.+?)\.$", r"Nos substantivos compostos, é a última palavra que define o artigo: „\1“."),
    (r"^(der|die|das) ([^:\u2060]+): (.+?)\.?$", r"„\1 \2“ significa: „\3“."),
])
RE[:] = [r for r in RE if r[1] is not None]
RE += R([(r"^([^→.\u2060]+?) → ([^→.\u2060]+?)\.$", r"„\1“ → „\2“.")])

NOTES = [(a, b) for a, b in [
    ("Das Verb steht am Ende → Nebensatz mit „weil“", "O verbo está no final → oração subordinada com a conjunção „weil“"),
    ("Nach „möchte“ steht der Infinitiv am Ende.", "Depois do verbo „möchte“, o infinitivo vai para o final."),
    ("Nebensatz, Subjekt „die Heizung“ → 3. Person Singular", "Oração subordinada, sujeito „die Heizung“ → terceira pessoa do singular"),
    ("Konjunktiv II Vergangenheit: hätte … geschafft", "Konjunktiv II no passado: „hätte … geschafft“"),
    ("Konjunktiv II von „können“ + Infinitiv", "Konjunktiv II do verbo „können“ + infinitivo"),
    ("Infinitiv mit „zu“ nach „Lust haben“", "Depois de „Lust haben“, infinitivo com „zu“"),
    ("Modalverb im Konjunktiv II + Infinitiv", "Verbo modal no Konjunktiv II + infinitivo"),
    ("anrufen ist trennbar: Ich rufe dich an.", "„anrufen“ é um verbo separável: „Ich rufe dich an.“"),
    ("Sie-Form: Bitte geben Sie …", "Forma Sie: „Bitte geben Sie …“"),
    ("Sie-Form: Entschuldigen Sie …", "Forma Sie: „Entschuldigen Sie …“"),
    ("Relativpronomen, Plural, Nominativ", "Pronome relativo, plural, Nominativ"),
    ("Modalverb + Infinitiv ohne „zu“", "Verbo modal + infinitivo sem „zu“"),
    ("Inhalt einer Mitteilung → dass", "Conteúdo de uma mensagem → „dass“"),
    ("indirekte Ja/Nein-Frage → „ob“", "Pergunta indireta fechada (sim ou não) → „ob“"),
    ("Vergleich: lauter als sonst", "Comparação: „lauter als sonst“"),
    ("Zukunft → sich freuen auf", "Futuro → „sich freuen auf“"),
    ("sich interessieren für → dafür", "„sich interessieren für“ → „dafür“"),
    ("höfliche Bitte → Könnten Sie …", "Pedido educado → „Könnten Sie …“"),
    ("höfliche Bitte: würde + Infinitiv", "Pedido educado: „würde“ + infinitivo"),
    ("prädikatives Adjektiv ohne Endung", "O adjetivo predicativo (depois do verbo) não tem terminação"),
    ("in + Dativ, „Klasse“ ist feminin", "„in“ + Dativ, o substantivo „Klasse“ é feminino"),
    ("„in“ + Dativ: in meiner Wohnung", "„in“ + Dativ: „in meiner Wohnung“"),
    ("Futur: ich werde + Infinitiv", "Futur: „ich werde“ + infinitivo"),
    ("„Monat“ ist maskulin → letzten Monat", "O substantivo „Monat“ é masculino → „letzten Monat“"),
    ("eine Anzeige für + Akkusativ", "„eine Anzeige für“ + Akkusativ"),
    ("sich bedanken für + Akkusativ", "„sich bedanken für“ + Akkusativ"),
    ("Perfekt: haben + Partizip II", "Perfekt: „haben“ + Partizip II"),
    ("ab + Uhrzeit = von … an", "„ab“ + horário = a partir desse horário"),
    ("bei + dem = beim Arzt", "„bei“ + „dem“ = „beim Arzt“"),
    ("Grund + Verb am Ende", "Causa + verbo no final"),
    ("Nebensatz, Verb am Ende", "Oração subordinada, verbo no final"),
    ("Modalverb + Infinitiv", "Verbo modal + infinitivo"),
    ("Vergleich → Komparativ", "Comparação → Komparativ"),
    ("danke für + Akkusativ", "„danke für“ + Akkusativ"),
    ("etwas = ein kleines Geschenk", "„etwas“ = „ein kleines Geschenk“"),
    ("Frage nach der Art → wie", "Pergunta sobre o modo → „wie“"),
    ("Sie-Form, Präsens", "Forma Sie, presente"),
    ("Inhalt → dass", "Conteúdo → „dass“"),
    ("Bedingung → wenn", "Condição → „wenn“"),
    ("Gegensatz → obwohl", "Oposição → „obwohl“"),
    ("Grund → weil", "Causa → „weil“"),
    ("Preis → wie viel", "Preço → „wie viel“"),
    ("Uhrzeit → „um“", "Horário → „um“"),
    ("Uhrzeit → um", "Horário → „um“"),
    ("Verb am Ende → weil", "Verbo no final → „weil“"),
    ("Zukunft → morgen", "Futuro → „morgen“"),
    ("gern = mit Freude", "„gern“ = „mit Freude“"),
    ("bei + dem → beim", "„bei“ + „dem“ → „beim“"),
    ("besuchen → Perfekt mit „haben“", "„besuchen“ → Perfekt com „haben“"),
    ("helfen → Perfekt mit „haben“", "„helfen“ → Perfekt com „haben“"),
    ("umziehen → Perfekt mit „sein“", "„umziehen“ → Perfekt com „sein“"),
    ("Perfekt von ankommen", "Perfekt do verbo „ankommen“"),
    ("Perfekt von bekommen", "Perfekt do verbo „bekommen“"),
    ("mitbringen ist trennbar", "„mitbringen“ é um verbo separável"),
    ("Adverb: besonders", "Advérbio: „besonders“"),
    ("„die Kurse“ ist Plural", "„die Kurse“ está no plural"),
    ("„ich“ + Modalverb", "„ich“ + verbo modal"),
    ("„ich“ + bitte", "„ich“ + „bitte“"),
    ("„in der nächsten Woche“", "„in der nächsten Woche“"),
    ("„würde“ + Infinitiv", "„würde“ + infinitivo"),
    ("im dritten Stock", "„im dritten Stock“"),
    ("Vielen Dank", "„Vielen Dank“"),
    ("am Ende", "„am Ende“ = no final"),
]]

RQ = R([
    (r"Was passt in Lücke \((\d+)\)\?", r"O que completa a lacuna (\1)?"),
    (r"Was passt in die Lücke\?", r"O que completa a lacuna?"),
    (r"Welche Wörter passen in die Lücken\?", r"Quais palavras completam as lacunas?"),
    (r"Welche Anzeige passt\?", r"Qual anúncio serve?"),
    (r"Was steht im Text\?", r"O que diz o texto?"),
    (r"Was steht <b>nicht</b> im Text\?", r"O que o texto <b>não</b> diz?"),
    (r"Was steht nicht im Text\?", r"O que o texto não diz?"),
    (r"Welches Wort passt nicht zu den anderen\?", r"Qual palavra não combina com as outras?"),
    (r"Zu welchem Thema passt das Wort (<b>.+?</b>)\?", r"A qual tema pertence a palavra \1?"),
    (r"Zu welchem Teil einer Präsentation passt der Satz (<b>.+?</b>)\?", r"A qual parte de uma apresentação pertence a frase \1?"),
    (r"Welcher Satz passt zum Teil <b>(.+?)</b>\?", lambda m: "Qual frase serve para a parte <b>%s</b> (%s)?" % (m.group(1), PRAES.get(m.group(1), m.group(1)))),
    (r"Was meint ([A-Z][a-z]+) zu[mr]? [^?]+\?", r"O que \1 acha disso?"),
    (r"Welches Argument nennt ([A-Z][a-z]+)\?", r"Qual argumento \1 apresenta?"),
    (r"Wer ist dagegen\?", r"Quem é contra?"),
    (r"Wer ist dafür\?", r"Quem é a favor?"),
    (r"Wozu benutzt man diesen Satz\?", r"Para que serve esta frase?"),
    (r"Was sagen oder schreiben Sie\?", r"O que você diz ou escreve?"),
    (r"Was antworten Sie\?", r"O que você responde?"),
    (r"Welcher Satz ist richtig\?", r"Qual frase está correta?"),
    (r"Welcher Satz passt\?", r"Qual frase serve?"),
    (r"Welcher Gruß passt am Ende\?", r"Qual despedida serve?"),
    (r"Welcher Satz passt in einen <b>formellen</b> Brief\?", r"Qual frase serve para uma carta <b>formal</b>?"),
    (r"Welcher Satz passt in eine <b>informelle</b> E-Mail an (.+?)\?", r"Qual frase serve para um e-mail <b>informal</b> para „\1“?"),
    (r"Welche Anrede passt\?", r"Qual saudação inicial serve?"),
    (r"Welcher Inhaltspunkt fehlt noch\?", r"Qual ponto de conteúdo ainda falta?"),
    (r"^Aufgabe:", r"Tarefa:"),
    (r"Wohin gehen Sie\?", r"Aonde você vai?"),
    (r"In welchen Raum gehen Sie\?", r"Para qual sala você vai?"),
    (r"Ergänzen Sie das Perfekt:", r"Complete no Perfekt:"),
    (r"Ergänzen Sie das Präteritum:", r"Complete no Präteritum:"),
    (r"Ergänzen Sie das Passiv:", r"Complete na voz passiva:"),
    (r"Ergänzen Sie den Genitiv \(Besitzer: ", r"Complete no Genitiv (possuidor: "),
    (r"Ergänzen Sie den Konjunktiv II \((Bedingung|Wunsch|Folge|Vergangenheit|Bitte|Rat|Pflicht)\):",
     lambda m: "Complete no Konjunktiv II (%s):" % KONJ[m.group(1)]),
    (r"Welches Partizip passt\?", r"Qual Partizip II serve?"),
    (r"Welches Relativpronomen passt\?", r"Qual pronome relativo serve?"),
    (r"Welches Reflexivpronomen passt\?", r"Qual pronome reflexivo serve?"),
    (r"Welches Modalverb passt\?", r"Qual verbo modal serve?"),
    (r"Welches Fragewort passt\?", r"Qual pronome interrogativo serve?"),
    (r"Welche Präposition passt\?", r"Qual preposição serve?"),
    (r"Welcher Artikel passt\?", r"Qual artigo serve?"),
    (r"Welche Endung ist richtig\?", r"Qual terminação está correta?"),
    (r"Welche Form passt\?", r"Qual forma serve?"),
    (r"Welches Verb passt\?", r"Qual verbo serve?"),
    (r"Welches Wort hat \(fast\) die gleiche Bedeutung wie (<b>.+?</b>)\?", r"Qual palavra tem (quase) o mesmo sentido que \1?"),
    (r"Welches Wort passt\?", r"Qual palavra serve?"),
    (r"Was passt\?", r"O que serve?"),
])
for i, (p_, r_) in enumerate(RQ):
    RQ[i] = (re.compile(p_.pattern.replace("^", "(?:^|(?<=\\u2060)|(?<=> ))", 1) if p_.pattern.startswith("^") else p_.pattern), r_)
QLEFT = re.compile(r"gleiche Bedeutung|Was passt|passt\?|Ergänzen Sie|ist richtig\?|Welche[rs]? [A-ZÄÖÜ]\w+ (passt|ist)|Wer ist dafür|Wer ist dagegen|Was meint|Wozu |antworten Sie")
CH = {"Anzeige A": "Anúncio A", "Anzeige B": "Anúncio B", "Anzeige C": "Anúncio C", "Anzeige D": "Anúncio D", "Keine Anzeige passt.": "Nenhum anúncio serve.",
      "niemand": "ninguém", "Er ist dafür.": "É a favor.", "Er ist dagegen.": "É contra.", "Er ist noch unentschieden.": "Ainda não decidiu.",
      "Er sieht Vor- und Nachteile.": "Vê vantagens e desvantagens.", "Sie ist dafür.": "É a favor.", "Sie ist dagegen.": "É contra.",
      "Sie ist noch unentschieden.": "Ainda não decidiu.", "Sie sieht Vor- und Nachteile.": "Vê vantagens e desvantagens."}
CH.update(FUN)
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in TOPIC.items()})
CH.update({k: "%s (%s)" % (cap(v), k) for k, v in PRAES.items()})


def choice(x):
    return CH.get(x, x)


ART = {"bestimmter": "definido", "unbestimmter": "indefinido"}
RE[:0] = R([
    (r"^Am " + D_ + r": (.+?) Uhr\.$", lambda m: "%s: %s h." % (cap(DAY[m.group(1)]), m.group(2))),
    (r"^(bestimmter|unbestimmter) Artikel, " + K + ", " + G + r": Q\.$",
     lambda m: "Artigo %s, %s, %s: %s." % (ART[m.group(1)], CASE[m.group(2)], GR[m.group(3)], m.group(4))),
    (r"^Gleiches Subjekt in beiden Teilen → Q\.$", r"O mesmo sujeito nas duas partes → \1."),
    (r"^Verschiedene Subjekte → Q \+ Nebensatz\.$", r"Sujeitos diferentes → \1 + oração subordinada."),
    (r"^Q / Q zeigt Gleichheit\.$", r"\1 / \2 expressa igualdade."),
    (r"^Die Bedeutung ist (" + "|".join(re.escape(v) for v in MODAL.values()) + r"): (.+)$", r"Sentido: \1: „\2“"),
])

# "„X“ → Perfekt: …" before the general "Q → …" rule
RE[:0] = R([(r"^Q → Perfekt: (.+?)\.$", r"\1 → Perfekt: „\2“.")])
