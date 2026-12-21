# -*- coding: utf-8 -*-
"""Units for the DTZ (Deutsch-Test für Zuwanderer, A2-B1) and the Goethe-Zertifikat B1 practice
(drv.py de-dtz / de-b1). Reading, grammar, vocabulary, writing and speaking (no listening)."""
import importlib
import drv
import de_b1_weg as WEG
import de_b1_anz as ANZ
import de_b1_txt as TXT
import de_b1_txt2 as TXT2
import de_b1_mein as MEIN
import de_b1_gram as G
import de_b1_sb as SB
import de_b1_wort as WO
import de_b1_redem as RE

E = dict(qa=[], tf=[], topic="", w_roman=0, w_count=0)


def rules(tf, topic, r=4, c=2):
    return dict(qa=[], tf=tf, topic=topic, w_roman=r, w_count=c, w_true=6, w_false=6, w_cloze=6, w_fix=6)


def gm(*names):
    return [(w, G.MAKERS[n]) for n, w in names]


NOTICES = [TXT.wasser, TXT.zaehler, TXT.sperrmuell, TXT.umleitung, TXT.miete, TXT.bibliothek, TXT.praxis]
LETTERS = [TXT.ausflug, TXT.elternabend, TXT.kita, TXT.termin, TXT.paket, TXT.einladung, TXT.kurs, TXT.firma]

# ---------------------------------------------------------------- grammar rules (true / false statements)
TF_VERB = ["„fahren“ bildet das Perfekt mit [sein|haben|werden|bleiben]",
           "„arbeiten“ bildet das Perfekt mit [haben|sein|werden|bleiben]",
           "das Partizip II von „bringen“ heißt [gebracht|gebringt|gebrungen|bringte]",
           "das Partizip II von „anrufen“ heißt [angerufen|angeruft|geanrufen|anrufte]",
           "das Präteritum von „gehen“ in der 3. Person heißt [ging|gang|gehte|gegangen]",
           "im Hauptsatz steht das Modalverb an Position [2|1|3|am Ende], der Infinitiv am Ende",
           "Verben mit Ortswechsel wie „kommen“ bilden das Perfekt meistens mit [sein|haben|werden|lassen]",
           "das Präteritum von „haben“ in der 1. Person heißt [hatte|habte|hätte|hat]"]
TF_SATZ = ["nach „weil“ steht das konjugierte Verb [am Ende|an Position 2|am Anfang|vor dem Subjekt]",
           "nach „denn“ steht das konjugierte Verb an Position [2|1|3|am Ende]",
           "nach „deshalb“ kommt zuerst das [Verb|Subjekt|Objekt|Partizip]",
           "„obwohl“ drückt einen [Gegensatz|Grund|Zweck|Zeitpunkt] aus",
           "für ein einmaliges Ereignis in der Vergangenheit benutzt man [als|wenn|wann|ob]",
           "„damit“ benutzt man, wenn die Subjekte [verschieden|gleich|beide Plural|unbekannt] sind",
           "eine indirekte Ja/Nein-Frage beginnt mit [ob|dass|wenn|was]",
           "bei „sowohl … als auch“ gilt [beides|keins von beiden|nur das erste|nur das zweite]"]
TF_KASUS = ["„mit“ steht immer mit dem [Dativ|Akkusativ|Genitiv|Nominativ]",
            "„für“ steht immer mit dem [Akkusativ|Dativ|Genitiv|Nominativ]",
            "auf die Frage „Wo?“ stehen Wechselpräpositionen mit dem [Dativ|Akkusativ|Genitiv|Nominativ]",
            "auf die Frage „Wohin?“ stehen Wechselpräpositionen mit dem [Akkusativ|Dativ|Genitiv|Nominativ]",
            "„helfen“ steht mit dem [Dativ|Akkusativ|Genitiv|Nominativ]",
            "„wegen“ steht in der Standardsprache mit dem [Genitiv|Akkusativ|Nominativ|Infinitiv]",
            "„in dem“ wird zu [im|ins|am|ans] zusammengezogen",
            "nach dem Komparativ steht [als|wie|dann|so]"]
TF_B1 = ["das Passiv bildet man mit „werden“ und dem [Partizip II|Infinitiv|Präteritum|Imperativ]",
         "im Passiv Perfekt heißt das Partizip von „werden“ [worden|geworden|gewurden|wird]",
         "Wünsche und höfliche Bitten drückt man oft mit dem [Konjunktiv II|Imperativ|Präteritum|Passiv] aus",
         "„um … zu“ benutzt man, wenn das Subjekt in beiden Teilen [gleich|verschieden|Plural|unbekannt] ist",
         "nach Modalverben steht der Infinitiv [ohne „zu“|mit „zu“|mit „um“|im Partizip]",
         "das Relativpronomen im Dativ Plural heißt [denen|dem|den|deren]",
         "das Relativpronomen im Genitiv bei femininen Nomen heißt [deren|dessen|der|denen]",
         "das Verb im Relativsatz steht [am Ende|an Position 2|am Anfang|nach dem Relativpronomen]"]
TF_PREP = ["„sich freuen auf“ benutzt man für etwas [in der Zukunft|in der Vergangenheit|ohne Zeitbezug|Unangenehmes]",
           "„sich freuen über“ benutzt man für etwas, das [schon passiert ist|erst kommt|man nicht mag|man kauft]",
           "„warten“ steht mit der Präposition [auf|für|an|über]",
           "„sich interessieren“ steht mit der Präposition [für|an|über|auf]",
           "bei Sachen fragt man mit [wo(r)- + Präposition|Präposition + wen|Präposition + wem|was + Präposition]",
           "„teilnehmen“ steht mit der Präposition [an|auf|bei|in]",
           "„Angst haben“ steht mit der Präposition [vor|von|über|für]",
           "„sich bewerben“ um eine Stelle steht mit der Präposition [um|für|auf|an]"]
TF_ADJ = ["nach dem bestimmten Artikel im Nominativ Singular endet das Adjektiv auf [-e|-en|-er|-es]",
          "nach „ein“ (neutral, Nominativ) endet das Adjektiv auf [-es|-e|-en|-er]",
          "im Dativ endet das Adjektiv nach einem Artikel immer auf [-en|-e|-er|-es]",
          "der Komparativ von „gut“ heißt [besser|güter|guter|mehr gut]",
          "der Superlativ von „viel“ heißt [am meisten|am vielsten|am mehrsten|am viele]",
          "„so … wie“ benutzt man, wenn zwei Dinge [gleich|verschieden|unbekannt|negativ] sind",
          "„der Kollege“ hat im Akkusativ die Form [den Kollegen|den Kollege|den Kolleges|den Kollegens]",
          "bei zusammengesetzten Nomen bestimmt das [letzte|erste|längste|kürzeste] Wort den Artikel"]
TF_BRIEF = ["in einem formellen Brief schreibt man am Ende [Mit freundlichen Grüßen|Liebe Grüße|Bis bald|Tschüss]",
            "an eine Behörde schreibt man in der [Sie-Form|du-Form|ihr-Form|man-Form]",
            "wenn man den Namen nicht kennt, schreibt man [Sehr geehrte Damen und Herren|Liebe Leute|Hallo zusammen|Sehr geehrter Herr]",
            "nach der Anrede mit Komma schreibt man klein weiter, außer bei [Nomen und „Sie“|Verben|Adjektiven|Präpositionen]",
            "in der DTZ-Schreibaufgabe soll man [alle Inhaltspunkte|nur zwei Punkte|nur die Anrede|einen Punkt] bearbeiten",
            "„Ihr“ (Sie-Form) und „Ihnen“ schreibt man im Brief [groß|klein|kursiv|in Klammern]"]

# ---------------------------------------------------------------- text helpers
NOTE_FAQ = ("Sind das echte Prüfungsfragen?", "Nein. Es sind eigene Übungsaufgaben dieser Seite im Stil der Prüfung. Die echten Aufgaben und Modelltests gibt es beim Prüfungsanbieter.")


CUR = {"lang": "de"}


def _set(cc):
    """cc = de-dtz / de-b1 (German) or en-dtz / en-b1 (English instructions, German exercise)"""
    CUR["lang"] = cc.split("-")[0]


def _xl(f, lang):
    import de_b1_xl
    return lambda R, lv: de_b1_xl.xl(f(R, lv), lang)


def _u(kind, slug, sort, title, short, meta, kb, ks, std, think, ex, mist, faq, data, own, **k):
    lang = CUR["lang"]
    if lang == "de":
        return drv.U("de-" + kind, slug, sort, title, short, meta, kb, ks, std, think, ex, mist, faq, data, own, **k)
    X = importlib.import_module("de_b1_" + lang)
    t = X.T[slug + "-b1" if (kind == "b1" and slug + "-b1" in X.T) else slug]
    data = dict(data)
    if data.get("tf"):
        data["tf"] = [X.TF[f] for f in data["tf"]]
        data["topic"] = X.TOPIC[data["topic"]]
    own = [(w, _xl(f, lang)) for w, f in own]
    return drv.U("%s-%s" % (lang, kind), t["slug"], sort, t["title"], t["short"], t["meta"], t["kb"], t["ks"], t["std"],
                 t["think"], t["ex"], t["mist"], t["faq"], data, own, **k)


def dtz(*a, **k):
    return _u("dtz", *a, **k)


def b1(*a, **k):
    return _u("b1", *a, **k)


# ================================================================ DTZ: Lesen
def dtz_lesen(cc):
    _set(cc)
    return [
        dtz("wegweiser-und-informationstafeln", 1, "Wegweiser und Informationstafeln: DTZ Lesen", "Wegweiser und Informationstafeln",
            "DTZ Lesen Teil 1 üben: Wegweiser im Kaufhaus, im Rathaus und im Krankenhaus, Kursprogramme und Öffnungszeiten lesen und die richtige Stelle finden.",
            "Erst die Situation, dann die Tafel lesen", "Was brauche ich genau? Ein Stichwort suchen, Stockwerk oder Raum finden, Zeiten und Tage genau vergleichen.",
            "Lesen Teil 1: Informationen auf Wegweisern, Tafeln und in Programmen finden",
            ["Lies zuerst die <b>Situation</b>: Was braucht die Person genau? Unterstreiche das wichtigste Wort, zum Beispiel „Kinderschuhe“ oder „Reisepass“.",
             "Suche dann auf der Tafel ein <b>passendes Wort</b>. Oft steht dort nicht dasselbe Wort, sondern ein Oberbegriff: Kinderschuhe stehen bei „Schuhe“ oder „Kinderabteilung“.",
             "Bei Zeiten und Tagen <b>genau vergleichen</b>: Hat die Person nur am Abend Zeit? Ist am Mittwoch geschlossen?"],
            [("Sie brauchen einen neuen Reisepass. Wohin gehen Sie im Rathaus?", ["Reisepass = Ausweisdokument", "Auf der Tafel: „Bürgerbüro – Pässe und Personalausweise“"], "Zum Bürgerbüro")],
            ["Nur ein Wort vergleichen und nicht auf die Situation achten (zum Beispiel: Kind, Abend, Wochenende).", "Erdgeschoss und 1. Stock verwechseln.",
             "Öffnungszeiten am Wochenende oder Ruhetage übersehen."],
            [("Wie viele Aufgaben hat DTZ Lesen Teil 1?", "Teil 1 hat fünf Aufgaben mit Wegweisern oder Übersichten. Man wählt für jede Situation eine von drei Antworten."),
             NOTE_FAQ], E,
            [(14, WEG.MAKERS["kaufhaus"]), (12, WEG.MAKERS["rathaus"]), (10, WEG.MAKERS["center"]), (10, WEG.MAKERS["hosp"]), (12, WEG.MAKERS["vhs"]), (12, WEG.MAKERS["hours"])]),
        dtz("anzeigen-zuordnen", 2, "Anzeigen zuordnen: DTZ Lesen", "Anzeigen zuordnen",
            "DTZ Lesen Teil 2 üben: Wohnungs-, Job- und Kursanzeigen lesen und für jede Person die passende Anzeige finden, auch wenn keine passt.",
            "Alle Wünsche prüfen, nicht nur einen", "Preis, Ort, Zeit, Kinder, Haustiere: Eine Anzeige passt nur, wenn alles passt. Manchmal passt keine.",
            "Lesen Teil 2: Anzeigen und kurze Texte zu Situationen zuordnen",
            ["Notiere die <b>Wünsche</b> der Person: zum Beispiel höchstens 600 Euro, mit Balkon, Haustiere erlaubt.",
             "Prüfe jede Anzeige gegen <b>alle</b> Wünsche. Eine Anzeige mit dem richtigen Thema passt nicht, wenn ein Detail falsch ist.",
             "Wenn wirklich keine Anzeige passt, wähle „Keine Anzeige passt“. Das kommt in der Prüfung vor."],
            [("Frau Kaya sucht eine Wohnung bis 650 Euro warm mit Platz für ihren Hund. A: 590 Euro warm, keine Haustiere. B: 640 Euro warm, Hund erlaubt.", ["A: Preis passt, aber keine Haustiere", "B: Preis und Hund passen"], "Anzeige B")],
            ["Nur auf das Thema achten (Wohnung) und den Preis oder die Zeit übersehen.", "Kaltmiete und Warmmiete verwechseln.",
             "Denken, es müsse immer eine Anzeige passen."],
            [("Wie viele Anzeigen gibt es in der Prüfung?", "Man liest mehrere kurze Anzeigen und ordnet sie Situationen zu. Für manche Situationen passt keine Anzeige."), NOTE_FAQ], E,
            [(30, ANZ.ads_maker(["wohnung", "verkauf"])), (30, ANZ.ads_maker(["job", "nachhilfe"])), (30, ANZ.ads_maker(["kurs", "kinder"]))]),
        dtz("aushaenge-und-mitteilungen", 3, "Aushänge und Mitteilungen: DTZ Lesen", "Aushänge und Mitteilungen",
            "DTZ Lesen Teil 3 üben: Aushänge im Haus, Mitteilungen der Hausverwaltung, der Praxis und der Bibliothek lesen und Fragen zum Text beantworten.",
            "Wer? Was? Wann? Was muss ich tun?", "Aushänge sagen kurz, was passiert und was die Leser tun sollen. Daten, Zeiten und Bedingungen genau lesen.",
            "Lesen Teil 3: kurze Mitteilungen und Aushänge verstehen",
            ["Lies zuerst die Frage. Suche dann im Text die passende Stelle: Wer schreibt? Was passiert? <b>Wann</b>? <b>Was</b> sollen die Leser tun?",
             "Achte auf Wörter wie <b>nicht</b>, <b>nur</b>, <b>bis</b> und <b>ab</b>: Sie verändern die Bedeutung.",
             "Bei „Was steht <b>nicht</b> im Text?“ prüfe jede Antwort einzeln."],
            [("„Am Dienstag wird das Wasser von 8 bis 12 Uhr abgestellt.“ Kann man um 10 Uhr duschen?", ["10 Uhr liegt zwischen 8 und 12 Uhr", "In dieser Zeit gibt es kein Wasser"], "Nein")],
            ["„bis 12 Uhr“ und „ab 12 Uhr“ verwechseln.", "Eine Antwort wählen, weil ein Wort aus dem Text darin steht, obwohl der Sinn anders ist.",
             "Die Frage „Was steht nicht im Text?“ zu schnell lesen."],
            [("Wie lange sind die Texte?", "Meist kurze Aushänge, Mitteilungen oder E-Mails mit 60 bis 120 Wörtern."), NOTE_FAQ], E,
            [(60, TXT.facts_maker(NOTICES)), (12, WEG.MAKERS["hours"])]),
        dtz("briefe-und-e-mails-verstehen", 4, "Briefe und E-Mails verstehen: DTZ Lesen", "Briefe und E-Mails",
            "DTZ Lesen üben: Briefe von Schule, Kita, Arztpraxis, Firma und Paketdienst und private Einladungen lesen und die wichtigen Informationen finden.",
            "Grund, Termin, Aufgabe", "Warum schreibt jemand? Welcher Termin? Was soll ich mitbringen oder erledigen? Diese drei Fragen helfen bei jedem Brief.",
            "Lesen Teil 3 und 4: Briefe und E-Mails aus dem Alltag verstehen",
            ["Der erste Satz sagt oft den <b>Grund</b> des Briefes: Einladung, Erinnerung, Absage, Änderung.",
             "Suche den <b>Termin</b> (Tag, Datum, Uhrzeit, Ort) und die <b>Aufgabe</b>: Was soll man mitbringen, anmelden oder bezahlen?",
             "Bei „Was steht im Text?“ hilft es, jede Antwort mit der passenden Textstelle zu vergleichen."],
            [("„Bitte bringen Sie zum Termin Ihre Versichertenkarte und den Impfpass mit.“ Was soll man mitbringen?", ["Zwei Dinge werden genannt", "Versichertenkarte und Impfpass"], "Versichertenkarte und Impfpass")],
            ["Das Datum der E-Mail mit dem Datum des Termins verwechseln.", "Nur den ersten Satz lesen und das Wichtige am Ende übersehen.",
             "„spätestens bis“ (Frist) und „ab“ (Beginn) verwechseln."],
            [("Kommen auch private Texte vor?", "Ja, zum Beispiel Einladungen oder Nachrichten von Nachbarn. Meist sind es aber Briefe von Ämtern, Schulen und Firmen."), NOTE_FAQ], E,
            [(70, TXT.facts_maker(LETTERS))]),
        dtz("lesen-gemischt", 5, "Lesen gemischt wie in der Prüfung: DTZ", "Lesen gemischt",
            "DTZ Lesen gemischt üben: Wegweiser, Anzeigen, Aushänge und Briefe wie in der Prüfung, von leicht bis Prüfungsniveau.",
            "Zeit einteilen: erst lesen, was gefragt ist", "Im Test hat man 45 Minuten für Lesen. Erst die Aufgabe lesen, dann gezielt im Text suchen.",
            "DTZ Lesen: alle Teile gemischt",
            ["Lies immer zuerst die <b>Aufgabe</b>, dann den Text. So weißt du, was du suchst.",
             "Bei Wegweisern und Anzeigen vergleiche <b>alle Details</b>; bei Briefen und Aushängen suche <b>Termin, Grund und Aufgabe</b>.",
             "Verliere keine Zeit mit einer schweren Aufgabe. Mach weiter und komm später zurück."],
            [("Eine Anzeige: „Nachhilfe Mathe, nur Wochenende, 15 Euro/Stunde“. Herr Rossi sucht Mathe-Nachhilfe für seinen Sohn am Dienstagabend. Passt sie?", ["Fach passt", "Zeit passt nicht: nur Wochenende"], "Nein")],
            ["Zu lange bei einer Aufgabe bleiben.", "Antworten nur nach Wörtern auswählen, die im Text vorkommen.", "Nicht alle Bedingungen der Person prüfen."],
            [("Wie viel Zeit hat man für Lesen im DTZ?", "Für Hören und Lesen zusammen gibt es etwa 70 Minuten; Lesen hat fünf Teile."), NOTE_FAQ], E,
            [(12, WEG.MAKERS["kaufhaus"]), (8, WEG.MAKERS["vhs"]), (8, WEG.MAKERS["hours"]), (22, ANZ.ads_maker(list(ANZ.CATS))),
             (22, TXT.facts_maker(NOTICES)), (22, TXT.facts_maker(LETTERS))]),
    ]


# ================================================================ DTZ: Sprachbausteine, Grammatik, Wortschatz
def dtz_sb(cc):
    _set(cc)
    return [
        dtz("sprachbausteine-in-briefen", 1, "Sprachbausteine in Briefen: DTZ", "Sprachbausteine in Briefen",
            "DTZ Sprachbausteine üben: Lücken in Briefen und E-Mails an Vermieter, Arztpraxis, Schule und Freunde mit dem richtigen Wort füllen.",
            "Die Wörter vor und nach der Lücke lesen", "Welche Wortart fehlt? Welcher Kasus? Steht das Verb am Ende? Die Umgebung der Lücke zeigt die Lösung.",
            "Sprachbausteine: Lücken in Briefen und E-Mails ergänzen",
            ["Lies den ganzen Satz mit der Lücke. Frage dich: Fehlt ein <b>Verb</b>, ein <b>Artikel</b>, eine <b>Präposition</b> oder ein <b>Konnektor</b>?",
             "Steht das Verb am Ende? Dann fehlt oft ein Nebensatz-Konnektor wie <b>weil</b>, <b>dass</b> oder <b>ob</b>.",
             "Passt die Form? Nach Modalverben steht der Infinitiv, im Perfekt das Partizip II."],
            [("Ich schreibe Ihnen, ____ die Heizung nicht funktioniert. (weil / denn)", ["„funktioniert“ steht am Ende", "Verb am Ende → Nebensatz"], "weil")],
            ["„weil“ und „denn“ verwechseln: Nach „denn“ steht das Verb an Position 2.", "Nach „möchte“ das konjugierte Verb statt des Infinitivs wählen.",
             "Nur das Wort direkt vor der Lücke lesen."],
            [("Wie viele Lücken hat ein Text?", "In der Prüfung hat ein Brief mehrere Lücken. Hier übst du jede Lücke einzeln, die anderen sind schon ausgefüllt."), NOTE_FAQ],
            rules(TF_BRIEF + TF_SATZ[:4], "Briefe und Sätze", 3, 2),
            [(60, SB.MAKERS["sb_all"]), (10, G.MAKERS["konnektor"]), (8, G.MAKERS["artikel"])]),
        dtz("verben-und-zeitformen", 2, "Verben und Zeitformen: DTZ", "Verben und Zeitformen",
            "DTZ Grammatik üben: Perfekt mit haben oder sein, Partizip II, Präteritum, Modalverben, Imperativ und Konjunktiv II in Alltagssätzen.",
            "Perfekt: haben oder sein + Partizip II", "Bewegung und Veränderung → sein, sonst meist haben. Modalverb an Position 2, Infinitiv am Ende.",
            "Grammatik: Verbformen und Zeiten im Alltag",
            ["<b>Perfekt</b> = haben/sein + Partizip II. Mit <b>sein</b>: Verben der Bewegung (gehen, fahren, kommen) und der Veränderung (aufstehen, einschlafen) sowie sein und bleiben.",
             "<b>Präteritum</b> benutzt man vor allem bei sein, haben und den Modalverben: war, hatte, musste, konnte.",
             "<b>Modalverb</b> an Position 2, <b>Infinitiv</b> am Ende: Ich <b>muss</b> heute länger <b>arbeiten</b>."],
            [("Gestern ____ ich mit dem Bus zur Arbeit gefahren.", ["fahren = Bewegung", "Perfekt mit sein"], "bin")],
            ["Bei Bewegungsverben „haben“ wählen.", "Das Partizip von trennbaren Verben falsch bilden (geanrufen statt angerufen).",
             "Nach dem Modalverb das Verb konjugieren (Ich muss arbeite)."],
            [("Muss ich das Präteritum aller Verben können?", "Für den DTZ reichen vor allem sein, haben und die Modalverben. Andere Verben erzählt man meist im Perfekt."), NOTE_FAQ],
            rules(TF_VERB, "Verben und Zeitformen", 4, 2),
            gm(("perfekt_aux", 20), ("perfekt_pp", 20), ("praeteritum", 16), ("modal", 10), ("imperativ", 6), ("konj2", 8))),
        dtz("satzbau-und-konnektoren", 3, "Satzbau und Konnektoren: DTZ", "Satzbau und Konnektoren",
            "DTZ Grammatik üben: Verb an Position 2, Nebensätze mit weil, dass, ob und wenn, Konnektoren wie deshalb und trotzdem und Fragewörter.",
            "Hauptsatz: Verb an Position 2", "Nebensatz (weil, dass, ob, wenn): Verb am Ende. deshalb, trotzdem: Verb direkt danach.",
            "Grammatik: Satzbau, Nebensätze und Konnektoren",
            ["Im <b>Hauptsatz</b> steht das konjugierte Verb an <b>Position 2</b>: Heute <b>gehe</b> ich zum Arzt.",
             "Im <b>Nebensatz</b> (weil, dass, ob, wenn, obwohl) steht das Verb <b>am Ende</b>: …, weil ich krank <b>bin</b>.",
             "<b>denn</b> und <b>aber</b> verändern die Wortstellung nicht; nach <b>deshalb</b> und <b>trotzdem</b> kommt sofort das Verb."],
            [("Ich bin müde, ____ gehe ich früh ins Bett. (deshalb / weil)", ["Nach der Lücke kommt das Verb „gehe“", "Verb direkt danach → deshalb"], "deshalb")],
            ["Nach „weil“ das Verb an Position 2 stellen.", "Nach „deshalb“ zuerst das Subjekt schreiben.", "„wenn“ und „als“ verwechseln."],
            [("Wo im DTZ kommt Grammatik vor?", "Vor allem beim Schreiben und Sprechen. Mit richtigen Sätzen erreichst du leichter B1."), NOTE_FAQ],
            rules(TF_SATZ, "Satzbau und Konnektoren", 4, 2),
            gm(("satzbau", 16), ("nebensatz", 18), ("konnektor", 18), ("temporal", 10), ("umzu", 4), ("fragewort", 10), ("zweiteilig", 6))),
        dtz("artikel-praepositionen-und-adjektive", 4, "Artikel, Präpositionen und Adjektive: DTZ", "Artikel, Präpositionen, Adjektive",
            "DTZ Grammatik üben: Artikel im Akkusativ und Dativ, Präpositionen, Wechselpräpositionen, Adjektivendungen, Reflexivpronomen und Vergleiche.",
            "Wo? → Dativ, Wohin? → Akkusativ", "mit, bei, aus, von, seit → Dativ; für, ohne, durch, gegen, um → Akkusativ. Das Adjektiv zeigt Kasus und Genus.",
            "Grammatik: Kasus, Präpositionen und Adjektive",
            ["Präpositionen mit <b>Dativ</b>: aus, bei, mit, nach, seit, von, zu. Mit <b>Akkusativ</b>: durch, für, gegen, ohne, um.",
             "<b>Wechselpräpositionen</b> (in, an, auf, unter, über, vor, hinter, neben, zwischen): Wo? → Dativ, Wohin? → Akkusativ.",
             "<b>Adjektivendung</b>: nach der/die/das im Nominativ -e, im Dativ immer -en; nach ein/eine zeigt das Adjektiv das Genus: ein neuer Tisch, ein neues Sofa."],
            [("Ich stelle die Vase auf ____ Tisch.", ["stellen → Wohin?", "Akkusativ maskulin"], "den")],
            ["Bei „stellen, legen, hängen“ den Dativ wählen.", "Nach „mit“ den Akkusativ benutzen.", "Im Dativ die Adjektivendung -e statt -en schreiben."],
            [("Muss ich alle Adjektivendungen lernen?", "Für B1 sind die häufigen Formen wichtig: Nominativ und Akkusativ nach der/ein und der Dativ mit -en."), NOTE_FAQ],
            rules(TF_KASUS + TF_ADJ[:4], "Kasus und Adjektive", 4, 2),
            gm(("artikel", 18), ("wechsel", 16), ("praepos", 6), ("adjektiv", 18), ("reflexiv", 8), ("komparativ", 6), ("verbprep", 10))),
        dtz("wortschatz-im-alltag", 5, "Wortschatz im Alltag: DTZ", "Wortschatz im Alltag",
            "DTZ Wortschatz üben: Wörter rund um Wohnen, Arbeit, Ämter, Gesundheit, Einkaufen, Verkehr, Schule und Freizeit, Bedeutungen, Lücken und feste Ausdrücke.",
            "Wörter in Themen lernen", "Miete, Kaution, Antrag, Rezept, Quittung: Wer Wörter mit Thema und Beispielsatz lernt, versteht Texte schneller.",
            "Wortschatz: Alltag, Arbeit und Ämter",
            ["Lerne Wörter mit <b>Artikel</b> und in einem <b>Beispielsatz</b>: die Kaution – Beim Einzug bezahlt man eine Kaution.",
             "Ordne Wörter nach <b>Themen</b>: Wohnen, Arbeit, Amt, Gesundheit, Einkaufen, Verkehr, Schule, Freizeit.",
             "Achte auf <b>feste Ausdrücke</b>: einen Antrag stellen, einen Termin vereinbaren, Bescheid geben."],
            [("Für leere Flaschen bekommt man ____ zurück. (Pfand / Kaution)", ["Flaschen im Supermarkt", "Das Geld heißt Pfand"], "Pfand")],
            ["Kaution (Wohnung) und Pfand (Flaschen) verwechseln.", "Rezept (vom Arzt) und Quittung (vom Geschäft) verwechseln.", "Feste Ausdrücke wörtlich übersetzen (eine Frage machen)."],
            [("Wie viele Wörter brauche ich für B1?", "Etwa 2400 Wörter. Wichtig sind die Wörter aus dem Alltag: Wohnen, Arbeit, Ämter, Gesundheit."), NOTE_FAQ], E,
            [(14, WO.MAKERS["definition_all"]), (14, WO.MAKERS["odd_all"]), (8, WO.MAKERS["kontext"]), (20, WO.MAKERS["nvv"]), (6, WO.MAKERS["synant"]),
             (8, WO.MAKERS["wortbildung"]), (6, WO.MAKERS["thema"]), (14, SB.MAKERS["sb_all"])]),
    ]


# ================================================================ DTZ: Schreiben und Sprechen
def dtz_ss(cc):
    _set(cc)
    return [
        dtz("briefe-schreiben", 1, "Briefe und E-Mails schreiben: DTZ Schreiben", "Briefe schreiben",
            "DTZ Schreiben üben: Anrede und Gruß, formell und informell, alle Inhaltspunkte bearbeiten und passende Sätze für Bitten, Beschwerden und Absagen finden.",
            "Alle Punkte, passende Anrede, passender Gruß", "Formell: Sehr geehrte …, Mit freundlichen Grüßen. Informell: Liebe …, Viele Grüße. Jeder Inhaltspunkt braucht einen Satz.",
            "Schreiben: einen Brief oder eine E-Mail zu einer Alltagssituation schreiben",
            ["Prüfe zuerst: Schreibe ich an eine Behörde, eine Firma oder einen Vermieter (<b>formell</b>, Sie) oder an Freunde (<b>informell</b>, du)?",
             "Bearbeite <b>alle Inhaltspunkte</b> der Aufgabe. Ein fehlender Punkt kostet Punkte.",
             "Benutze passende Sätze: Bitte (Könnten Sie …?), Beschwerde (Leider …), Entschuldigung (Es tut mir leid, dass …)."],
            [("Sie schreiben an Ihre Vermieterin. Welcher Gruß passt?", ["Vermieterin → formell", "Formeller Gruß"], "Mit freundlichen Grüßen")],
            ["Im formellen Brief „du“ benutzen.", "Einen Inhaltspunkt vergessen.", "Anrede und Gruß mischen (Sehr geehrte Frau … – Liebe Grüße)."],
            [("Wie lang soll der Brief im DTZ sein?", "Etwa 30 bis 40 Wörter für A2 und mehr für B1; wichtig ist, dass alle Punkte bearbeitet sind."), NOTE_FAQ],
            rules(TF_BRIEF, "das Briefeschreiben", 3, 2),
            [(16, RE.register), (8, RE.schreibcheck), (24, SB.MAKERS["sb_formal"]), (16, SB.MAKERS["sb_informal"]), (16, RE.situation)]),
        dtz("redemittel-im-alltag", 2, "Redemittel im Alltag: DTZ Sprechen", "Redemittel im Alltag",
            "DTZ Sprechen und Schreiben üben: Was sagt man, wenn man einlädt, absagt, sich entschuldigt, um etwas bittet, sich beschwert oder nachfragt?",
            "Erst die Situation, dann der Satz", "Einladen, zusagen, absagen, bitten, entschuldigen, beschweren: Für jede Situation gibt es feste Sätze.",
            "Sprechen und Schreiben: passende Redemittel für Alltagssituationen",
            ["Überlege: <b>Was will ich erreichen?</b> Einladen, absagen, um Hilfe bitten, eine Information bekommen?",
             "Benutze höfliche Formen: <b>Könnten Sie …?</b> <b>Wäre es möglich, …?</b> <b>Ich hätte gern …</b>",
             "Wenn du etwas nicht verstehst, frag nach: <b>Können Sie das bitte wiederholen?</b>"],
            [("Ihr Nachbar macht jede Nacht laute Musik. Was sagen Sie?", ["Situation: Beschwerde", "höflich, aber klar"], "Entschuldigung, die Musik ist nachts sehr laut. Könnten Sie sie bitte leiser machen?")],
            ["Absagen ohne Grund und ohne Dank.", "Unhöflich bitten (Gib mir …!) statt Könnten Sie …?", "Zustimmen und Widersprechen verwechseln."],
            [("Was passiert im Teil Sprechen?", "Man stellt sich vor, erzählt über ein Bild oder eine Erfahrung und plant mit einem Partner etwas zusammen."), NOTE_FAQ], E,
            [(30, RE.situation), (18, RE.funktion), (10, RE.register), (30, RE.MAKERS["dialog"])]),
        dtz("gemeinsam-planen-und-diskutieren", 3, "Gemeinsam planen und diskutieren: DTZ Sprechen", "Planen und diskutieren",
            "DTZ Sprechen Teil 3 üben: Vorschläge machen, zustimmen, widersprechen, Meinungen verstehen und Argumente erkennen.",
            "Vorschlag – Reaktion – Einigung", "Wie wäre es, wenn …? Gute Idee! Das sehe ich anders. Einverstanden, so machen wir es.",
            "Sprechen Teil 3: gemeinsam etwas planen und sich einigen",
            ["Mache einen <b>Vorschlag</b>: Wie wäre es, wenn …? Wir könnten doch …",
             "Reagiere auf deinen Partner: <b>zustimmen</b> (Gute Idee!) oder <b>widersprechen</b> (Das finde ich nicht so gut, weil …).",
             "Am Ende <b>einigt</b> ihr euch: Einverstanden, dann machen wir es so."],
            [("Ihr Partner sagt: „Wir könnten das Fest im Park machen.“ Sie finden das gut. Was sagen Sie?", ["Funktion: zustimmen"], "Gute Idee, das finde ich auch.")],
            ["Nur eigene Vorschläge machen und nicht auf den Partner reagieren.", "Widersprechen ohne Grund.", "Am Ende keine Einigung finden."],
            [("Muss ich mich mit meinem Partner einigen?", "Ja, ihr sollt gemeinsam planen. Ihr könnt aber verschiedene Meinungen haben und einen Kompromiss finden."), NOTE_FAQ], E,
            [(20, RE.situation), (16, RE.MAKERS["dialog"]), (8, RE.funktion), (20, MEIN.MAKERS["stance"]), (16, MEIN.MAKERS["argument"]), (12, MEIN.MAKERS["who"])]),
    ]


# ================================================================ Goethe-Zertifikat B1: Lesen
def b1_lesen(cc):
    _set(cc)
    return [
        b1("lesen-teil-1-blogs-und-e-mails", 1, "Lesen Teil 1: Blogs und E-Mails – Goethe-Zertifikat B1", "Lesen Teil 1: Blogs und E-Mails",
           "Goethe-Zertifikat B1 Lesen Teil 1 üben: persönliche Blogs und E-Mails über Umzug, Reise, Kurs, Job und Feste lesen und Aussagen prüfen.",
           "Aussage mit dem Text vergleichen", "Steht genau das im Text? Achte auf Zeit, Personen und Verneinungen. Ein Wort aus dem Text reicht nicht.",
           "Lesen Teil 1: einen persönlichen Text (Blog, E-Mail) verstehen",
           ["In Teil 1 liest man einen <b>persönlichen Text</b> und entscheidet zu Aussagen: richtig oder falsch.",
            "Suche die Textstelle zur Aussage. Vergleiche <b>Wer, Wann, Wo und Warum</b>.",
            "Vorsicht bei <b>nicht, kein, nur, noch</b> und bei Zeiten: früher, jetzt, bald."],
           [("Text: „Am Anfang fand ich die Arbeit schwer, jetzt macht sie mir Spaß.“ Aussage: Die Arbeit macht ihr keinen Spaß.", ["„jetzt macht sie mir Spaß“"], "falsch")],
           ["Eine Aussage für richtig halten, weil dieselben Wörter vorkommen.", "Früher und jetzt verwechseln.", "Über eine Information urteilen, die nicht im Text steht."],
           [("Wie viele Aufgaben hat Lesen Teil 1?", "Sechs Aussagen zu einem Text (richtig/falsch). Hier übst du es mit Auswahlfragen."), NOTE_FAQ], E,
           [(70, TXT.facts_maker(TXT2.SCEN_BLOG))]),
        b1("lesen-teil-2-zeitungsartikel", 2, "Lesen Teil 2: Zeitungsartikel – Goethe-Zertifikat B1", "Lesen Teil 2: Zeitungsartikel",
           "Goethe-Zertifikat B1 Lesen Teil 2 üben: kurze Zeitungsartikel über Stadt, Studien, Kita und soziale Projekte lesen und die richtige Antwort wählen.",
           "Hauptaussage und Details unterscheiden", "Worum geht es im Artikel? Wer sagt was? Zahlen, Gründe und Folgen genau lesen.",
           "Lesen Teil 2: Zeitungsartikel verstehen",
           ["Lies zuerst die Überschrift und den ersten Satz: Sie sagen das <b>Thema</b>.",
            "Achte auf <b>Zahlen</b>, <b>Gründe</b> (weil, deshalb) und darauf, <b>wer</b> etwas sagt (eine Expertin, die Stadt, die Eltern).",
            "Die richtige Antwort benutzt oft <b>andere Wörter</b> als der Text."],
           [("Artikel: „Seit März fahren 20 Prozent mehr Menschen mit dem Rad.“ Was ist richtig?", ["Zahl: 20 Prozent mehr", "Zeit: seit März"], "Mehr Menschen fahren seit März mit dem Rad.")],
           ["Zahlen verwechseln (20 Prozent statt 20 Menschen).", "Die Meinung einer Person für eine Tatsache halten.", "Eine Antwort wählen, die nur zum Thema passt."],
           [("Wie viele Texte gibt es in Teil 2?", "Zwei Zeitungstexte mit je drei Aufgaben (a, b, c)."), NOTE_FAQ], E,
           [(70, TXT.facts_maker(TXT2.SCEN_ART))]),
        b1("lesen-teil-3-anzeigen", 3, "Lesen Teil 3: Anzeigen zuordnen – Goethe-Zertifikat B1", "Lesen Teil 3: Anzeigen",
           "Goethe-Zertifikat B1 Lesen Teil 3 üben: Wohnungs-, Job-, Kurs- und Verkaufsanzeigen den Wünschen von Personen zuordnen, auch wenn keine passt.",
           "Jede Bedingung prüfen", "Ort, Preis, Zeit, Alter, Kinder: Nur wenn alle Wünsche passen, passt die Anzeige. Manchmal passt keine.",
           "Lesen Teil 3: Anzeigen Personen zuordnen",
           ["Unterstreiche bei jeder Person die <b>Bedingungen</b>: Wann? Wie viel? Für wen? Wo?",
            "Lies die Anzeigen und suche die <b>Details</b>. Eine Anzeige zum richtigen Thema kann trotzdem falsch sein.",
            "Eine Person bekommt keine Anzeige: dann gilt „Keine Anzeige passt“."],
           [("Person: sucht einen Abendkurs Spanisch ab 18 Uhr. Anzeige: Spanisch für Anfänger, montags 10–12 Uhr.", ["Thema passt", "Zeit passt nicht"], "passt nicht")],
           ["Nur auf das Thema achten.", "Eine Anzeige zweimal verwenden.", "Nicht prüfen, ob die Zeit passt."],
           [("Wie viele Anzeigen und Personen gibt es?", "Sieben Personen und zehn Anzeigen; für eine Person gibt es keine passende Anzeige."), NOTE_FAQ], E,
           [(90, ANZ.ads_maker(list(ANZ.CATS)))]),
        b1("lesen-teil-4-meinungen", 4, "Lesen Teil 4: Meinungen verstehen – Goethe-Zertifikat B1", "Lesen Teil 4: Meinungen",
           "Goethe-Zertifikat B1 Lesen Teil 4 üben: Leserkommentare zu einem Thema lesen und erkennen, wer dafür oder dagegen ist und welche Argumente genannt werden.",
           "Dafür, dagegen oder beides?", "Achte auf Signalwörter: Ich finde es gut … Ich bin dagegen … Einerseits … andererseits … Aber …",
           "Lesen Teil 4: Meinungen in Leserbriefen verstehen",
           ["Suche in jedem Kommentar die <b>Meinung</b>: Ist die Person <b>dafür</b> oder <b>dagegen</b>?",
            "Achte auf <b>aber, trotzdem, allerdings</b>: Danach kommt oft die eigentliche Meinung.",
            "Die Argumente stehen im Text meist mit <b>anderen Worten</b> als in der Antwort."],
           [("„Natürlich ist das bequem. Trotzdem möchte ich nicht, dass mein Kind schon mit zehn ein Handy hat.“", ["„Trotzdem“ zeigt die Meinung", "Sie möchte das nicht"], "dagegen")],
           ["Den ersten Satz für die Meinung halten.", "„einerseits … andererseits“ als klare Meinung lesen.", "Ein Argument der anderen Seite für die Meinung der Person halten."],
           [("Wie viele Texte gibt es in Teil 4?", "Sieben kurze Leserbriefe. Man entscheidet für jede Person: dafür oder dagegen."), NOTE_FAQ], E,
           [(30, MEIN.MAKERS["stance"]), (30, MEIN.MAKERS["argument"]), (20, MEIN.MAKERS["who"])]),
        b1("lesen-teil-5-regeln-und-hinweise", 5, "Lesen Teil 5: Regeln und Hinweise – Goethe-Zertifikat B1", "Lesen Teil 5: Regeln",
           "Goethe-Zertifikat B1 Lesen Teil 5 üben: Hausordnung, Badeordnung, Kursregeln und Benutzungsordnungen lesen und die richtige Antwort finden.",
           "Was ist erlaubt, was verboten, was Pflicht?", "Regeltexte benutzen: muss, darf nicht, ist verpflichtet, ist untersagt, nur mit. Genau lesen, für wen die Regel gilt.",
           "Lesen Teil 5: Regeln und Anweisungen verstehen",
           ["Regeltexte sagen, was man <b>muss</b>, was man <b>darf</b> und was <b>verboten</b> ist.",
            "Achte auf Ausnahmen: <b>nur</b>, <b>außer</b>, <b>ab</b>, <b>bis</b>, <b>mit Erlaubnis</b>.",
            "Prüfe, <b>für wen</b> die Regel gilt: Kinder, Gäste, Mieter, Teilnehmer."],
           [("„Kinder unter 10 Jahren dürfen nur mit Begleitung ins Becken.“ Darf ein achtjähriges Kind allein schwimmen?", ["8 ist unter 10", "nur mit Begleitung"], "Nein")],
           ["„darf nicht“ und „muss nicht“ verwechseln.", "Ausnahmen übersehen.", "Regeln für Gäste und für Mitglieder verwechseln."],
           [("Was für Texte kommen in Teil 5?", "Ein längerer Text mit Regeln, zum Beispiel eine Hausordnung oder Kursregeln, mit vier Aufgaben."), NOTE_FAQ], E,
           [(60, TXT.facts_maker(TXT2.SCEN_REG)), (12, WEG.MAKERS["hours"]), (10, TXT.facts_maker([TXT.bibliothek, TXT.sperrmuell]))]),
        b1("lesen-gemischt", 6, "Lesen gemischt wie in der Prüfung – Goethe-Zertifikat B1", "Lesen gemischt",
           "Goethe-Zertifikat B1 Lesen gemischt üben: Blogs, Zeitungsartikel, Anzeigen, Meinungen und Regeltexte wie in der Prüfung, von leicht bis Prüfungsniveau.",
           "65 Minuten, fünf Teile", "Zeit einteilen: Teil 3 und 4 brauchen mehr Zeit. Erst die Aufgabe lesen, dann gezielt suchen.",
           "Goethe-Zertifikat B1 Lesen: alle Teile gemischt",
           ["Im Modul Lesen gibt es <b>fünf Teile</b> und 30 Aufgaben in 65 Minuten.",
            "Lies zuerst die <b>Aufgabe</b>, dann den Text. Markiere die wichtigen Wörter.",
            "Überspringe eine schwere Aufgabe und komm später zurück."],
           [("Text: „Ich wollte eigentlich Lehrerin werden, aber jetzt arbeite ich als Krankenpflegerin.“ Welchen Beruf hat sie?", ["„eigentlich wollte“ = Plan", "„jetzt arbeite ich als“ = Beruf"], "Krankenpflegerin")],
           ["Pläne und Tatsachen verwechseln.", "Zu viel Zeit für einen Teil.", "Antworten nach einzelnen Wörtern wählen."],
           [("Wann habe ich Lesen bestanden?", "Mit mindestens 60 Prozent der Punkte im Modul Lesen."), NOTE_FAQ], E,
           [(18, TXT.facts_maker(TXT2.SCEN_BLOG)), (18, TXT.facts_maker(TXT2.SCEN_ART)), (18, ANZ.ads_maker(list(ANZ.CATS))), (14, MEIN.MAKERS["stance"]),
            (8, MEIN.MAKERS["argument"]), (14, TXT.facts_maker(TXT2.SCEN_REG))]),
    ]


# ================================================================ Goethe-Zertifikat B1: Grammatik
def b1_gram(cc):
    _set(cc)
    return [
        b1("perfekt-praeteritum-und-modalverben", 1, "Perfekt, Präteritum und Modalverben – Goethe-Zertifikat B1", "Perfekt und Präteritum",
           "Goethe-Zertifikat B1 Grammatik üben: Perfekt mit haben oder sein, Partizip II, Präteritum, Modalverben und Imperativ in vielen Sätzen.",
           "Perfekt beim Erzählen, Präteritum bei sein und haben", "haben/sein + Partizip II; war, hatte, konnte, musste im Präteritum; Modalverb an Position 2.",
           "Grammatik: Vergangenheit und Modalverben",
           ["Beim <b>Erzählen</b> (Brief, Gespräch) benutzt man meistens das <b>Perfekt</b>: Ich <b>habe</b> eine neue Stelle <b>gefunden</b>.",
            "Mit <b>sein</b>: Bewegung und Veränderung (fahren, umziehen, einschlafen) und sein, bleiben, passieren.",
            "Im <b>Präteritum</b> stehen vor allem sein, haben und Modalverben: Ich <b>war</b> krank und <b>konnte</b> nicht kommen."],
           [("Wir ____ letztes Jahr nach Köln umgezogen.", ["umziehen = Veränderung des Ortes", "Perfekt mit sein"], "sind")],
           ["„haben“ bei umziehen, einschlafen, passieren.", "Unregelmäßige Partizipien regelmäßig bilden (getrinkt statt getrunken).", "Im Nebensatz das Hilfsverb nicht ans Ende stellen."],
           [("Welche Zeit soll ich im Brief benutzen?", "Für Vergangenes meist das Perfekt, bei sein, haben und Modalverben das Präteritum."), NOTE_FAQ],
           rules(TF_VERB, "Verben und Zeitformen", 4, 2),
           gm(("perfekt_aux", 22), ("perfekt_pp", 22), ("praeteritum", 20), ("modal", 10), ("imperativ", 6))),
        b1("nebensaetze-und-konnektoren", 2, "Nebensätze und Konnektoren – Goethe-Zertifikat B1", "Nebensätze und Konnektoren",
           "Goethe-Zertifikat B1 Grammatik üben: weil, denn, deshalb, obwohl, trotzdem, dass, ob, als, wenn, bevor, nachdem, damit, um … zu und zweiteilige Konnektoren.",
           "Welcher Konnektor, welche Wortstellung?", "weil/obwohl/dass: Verb am Ende; denn/aber: Verb an Position 2; deshalb/trotzdem: Verb direkt danach.",
           "Grammatik: Satzverbindungen und Nebensätze",
           ["<b>Grund</b>: weil (Verb am Ende), denn (Position 2), deshalb (Verb direkt danach). <b>Gegensatz</b>: obwohl, trotzdem, aber.",
            "<b>Zeit</b>: als (einmal in der Vergangenheit), wenn (immer wieder / Zukunft), bevor, nachdem, während, seit, bis.",
            "<b>Zweck</b>: um … zu (gleiches Subjekt), damit (verschiedene Subjekte). <b>Zweiteilig</b>: entweder … oder, weder … noch, nicht nur … sondern auch."],
           [("____ ich ein Kind war, wohnte ich am Meer.", ["einmal in der Vergangenheit, ein Zeitraum", "→ als"], "Als")],
           ["„wenn“ für einmalige Ereignisse in der Vergangenheit.", "Nach „trotzdem“ das Subjekt vor das Verb stellen.", "„um … zu“ mit verschiedenen Subjekten benutzen."],
           [("Brauche ich diese Konnektoren beim Schreiben?", "Ja. Wer Sätze verbindet (weil, obwohl, deshalb), bekommt bessere Punkte für Textaufbau und Ausdruck."), NOTE_FAQ],
           rules(TF_SATZ, "Konnektoren und Nebensätze", 4, 2),
           gm(("konnektor", 22), ("nebensatz", 18), ("temporal", 14), ("umzu", 5), ("zweiteilig", 10), ("zu_inf", 10), ("satzbau", 8))),
        b1("relativsaetze-und-genitiv", 3, "Relativsätze und Genitiv – Goethe-Zertifikat B1", "Relativsätze und Genitiv",
           "Goethe-Zertifikat B1 Grammatik üben: Relativpronomen im Nominativ, Akkusativ, Dativ und Genitiv, Relativsätze mit Präposition und Präpositionen mit Genitiv.",
           "Genus vom Bezugswort, Kasus vom Relativsatz", "der Mann, der …/den …/dem …/dessen …; mit dem …; die Leute, denen …; wegen des Regens.",
           "Grammatik: Relativsätze und der Genitiv",
           ["Das <b>Genus</b> und die <b>Zahl</b> des Relativpronomens kommen vom Bezugswort: der Mann → der/den/dem/dessen.",
            "Den <b>Kasus</b> bestimmt das Verb im Relativsatz: der Mann, <b>dem</b> ich helfe (helfen + Dativ). Mit Präposition: der Kollege, <b>mit dem</b> ich arbeite.",
            "Der <b>Genitiv</b> zeigt Besitz (das Auto meines Bruders) und steht nach <b>wegen, trotz, während</b>."],
           [("Das ist die Frau, ____ ich beim Umzug geholfen habe.", ["Bezugswort feminin", "helfen + Dativ"], "der")],
           ["Den Kasus vom Hauptsatz statt vom Relativsatz nehmen.", "Im Dativ Plural „den“ statt „denen“ schreiben.", "„dessen“ und „deren“ verwechseln."],
           [("Muss ich den Genitiv aktiv benutzen?", "Für B1 genügt: wegen, trotz und während mit Genitiv und Besitz mit Namen (Annas Auto)."), NOTE_FAQ],
           rules(TF_B1[5:] + TF_KASUS[5:6], "Relativsätze und Genitiv", 3, 2),
           gm(("relativ", 50), ("genitiv", 12), ("ndekl", 8))),
        b1("passiv-konjunktiv-ii-und-infinitiv", 4, "Passiv, Konjunktiv II und Infinitiv mit zu – Goethe-Zertifikat B1", "Passiv und Konjunktiv II",
           "Goethe-Zertifikat B1 Grammatik üben: Passiv im Präsens, Präteritum, Perfekt und mit Modalverb, Konjunktiv II für Wünsche, Bitten und Ratschläge, Infinitiv mit zu.",
           "Passiv: werden + Partizip II", "Konjunktiv II: hätte, wäre, würde, könnte, sollte. Nach „Lust haben, vergessen, versuchen“ der Infinitiv mit zu.",
           "Grammatik: Passiv, Konjunktiv II und Infinitivsätze",
           ["<b>Passiv</b>: wird/wurde + Partizip II; Perfekt: ist … worden; mit Modalverb: muss … werden.",
            "<b>Konjunktiv II</b> für Wünsche (Ich hätte gern …), Bitten (Könnten Sie …?), Ratschläge (Du solltest …) und irreale Bedingungen (Wenn ich Zeit hätte, …).",
            "<b>Infinitiv mit zu</b> nach Ausdrücken wie Lust haben, vergessen, versuchen, es ist wichtig. Bei trennbaren Verben: an<b>zu</b>rufen."],
           [("Die Wohnung ____ letzten Monat renoviert.", ["Vergangenheit, Passiv", "Präteritum: wurde"], "wurde")],
           ["Im Passiv Perfekt „geworden“ statt „worden“.", "„würde“ und „wurde“ verwechseln.", "Nach Modalverben „zu“ benutzen (Ich muss zu arbeiten)."],
           [("Wo brauche ich das Passiv?", "Vor allem beim Lesen (Zeitung, Regeln). Beim Schreiben hilft der Konjunktiv II für höfliche Bitten."), NOTE_FAQ],
           rules(TF_B1[:5], "Passiv und Konjunktiv II", 4, 2),
           gm(("passiv", 26), ("konj2", 18), ("zu_inf", 18), ("umzu", 4), ("modal", 10))),
        b1("verben-mit-praepositionen", 5, "Verben mit Präpositionen – Goethe-Zertifikat B1", "Verben mit Präpositionen",
           "Goethe-Zertifikat B1 Grammatik üben: warten auf, sich freuen auf und über, sich interessieren für, teilnehmen an, Fragewörter mit wo(r)- und Pronomen mit da(r)-.",
           "Verb und Präposition zusammen lernen", "warten auf + Akk., träumen von + Dat. Fragen nach Sachen: Worauf? Wovon? Hinweis: darauf, davon.",
           "Grammatik: Verben mit festen Präpositionen",
           ["Viele Verben haben eine <b>feste Präposition</b>: warten <b>auf</b>, sich interessieren <b>für</b>, teilnehmen <b>an</b>, sprechen <b>mit</b>.",
            "Die Präposition bestimmt den <b>Kasus</b>: auf/für/über/an (hier) + Akkusativ, mit/von/nach/vor + Dativ.",
            "Fragen nach Sachen mit <b>wo(r)- + Präposition</b> (Worauf wartest du?), Verweise mit <b>da(r)- + Präposition</b> (Ich freue mich darauf)."],
           [("Ich freue mich ____ das Wochenende. (auf / über)", ["Wochenende = Zukunft", "sich freuen auf + Akkusativ"], "auf")],
           ["„sich freuen auf“ (Zukunft) und „über“ (schon passiert) verwechseln.", "warten für statt warten auf.", "„Worauf“ bei Personen benutzen (Auf wen wartest du?)."],
           [("Wie lerne ich die Präpositionen am besten?", "Immer zusammen mit dem Verb und einem Beispielsatz: Ich warte auf den Bus."), NOTE_FAQ],
           rules(TF_PREP, "Verben mit Präpositionen", 4, 2),
           gm(("verbprep", 40), ("woda", 14), ("reflexiv", 12))),
        b1("adjektive-praepositionen-und-vergleiche", 6, "Adjektive, Präpositionen und Vergleiche – Goethe-Zertifikat B1", "Adjektive und Präpositionen",
           "Goethe-Zertifikat B1 Grammatik üben: Adjektivendungen, Wechselpräpositionen, Präpositionen mit Dativ und Akkusativ, Komparativ und n-Deklination.",
           "Artikel, Kasus, Genus → Endung", "der neue Tisch, ein neuer Tisch, mit dem neuen Tisch. Wo? → Dativ, Wohin? → Akkusativ. größer als, so groß wie.",
           "Grammatik: Adjektive, Präpositionen und Vergleiche",
           ["<b>Adjektivendung</b>: Nach der/die/das im Nominativ Singular -e, im Dativ immer -en. Nach ein zeigt das Adjektiv das Genus: ein neu<b>er</b> Tisch.",
            "<b>Wechselpräpositionen</b>: Wo? → Dativ (Das Buch liegt auf dem Tisch), Wohin? → Akkusativ (Ich lege das Buch auf den Tisch).",
            "<b>Vergleich</b>: größer <b>als</b>; gleich: so groß <b>wie</b>. Unregelmäßig: gut – besser – am besten, viel – mehr – am meisten."],
           [("Ich kaufe einen ____ Mantel. (warm)", ["einen → Akkusativ maskulin", "Endung -en"], "warmen")],
           ["Im Dativ -e statt -en.", "Nach dem Komparativ „wie“ statt „als“.", "Bei „hängen, legen, stellen“ den Dativ wählen."],
           [("Wie wichtig sind Adjektivendungen?", "Sie sind wichtig für die Korrektheit beim Schreiben und Sprechen, aber kleine Fehler machen die Kommunikation nicht kaputt."), NOTE_FAQ],
           rules(TF_ADJ + TF_KASUS[:4], "Adjektive und Präpositionen", 4, 2),
           gm(("adjektiv", 26), ("wechsel", 18), ("praepos", 6), ("komparativ", 8), ("artikel", 12), ("ndekl", 6))),
    ]


# ================================================================ Goethe-Zertifikat B1: Wortschatz
def b1_wort(cc):
    _set(cc)
    return [
        b1("wortschatz-wohnen-einkaufen-und-freizeit", 1, "Wortschatz: Wohnen, Einkaufen und Freizeit – Goethe-Zertifikat B1", "Wohnen, Einkaufen, Freizeit",
           "Goethe-Zertifikat B1 Wortschatz üben: Wörter zu Wohnen, Einkaufen, Verkehr und Freizeit mit Bedeutungen, Lückensätzen, Gegenteilen und Themenreihen.",
           "Wörter mit Artikel und Beispiel lernen", "Miete, Nebenkosten, Quittung, Umtausch, Verspätung, Verein: Mit einem Beispielsatz bleibt ein Wort besser im Kopf.",
           "Wortschatz: Wohnen, Einkaufen, Verkehr und Freizeit",
           ["Lerne Nomen immer mit <b>Artikel</b> und <b>Plural</b>: die Quittung, die Quittungen.",
            "Lerne Wörter in <b>Themen</b> und mit <b>Gegenteil</b>: einsteigen – aussteigen, Abfahrt – Ankunft.",
            "Achte auf ähnliche Wörter mit verschiedener Bedeutung: Kaution – Pfand, Gleis – Haltestelle."],
           [("Wegen einer Baustelle fährt der Bus eine ____.", ["Baustelle → anderer Weg"], "Umleitung")],
           ["Ähnliche Wörter verwechseln (Verspätung – Umleitung).", "Nomen ohne Artikel lernen.", "Wörter nur einzeln, ohne Satz lernen."],
           [("Wie viele Wörter brauche ich für B1?", "Etwa 2400 Wörter. Die Wortliste des Goethe-Instituts zeigt die wichtigsten."), NOTE_FAQ], E,
           [(18, WO.MAKERS["definition_alltag"]), (14, WO.MAKERS["odd_alltag"]), (8, WO.MAKERS["kontext"]), (8, WO.MAKERS["synant"]), (6, WO.MAKERS["thema"]),
            (16, SB.MAKERS["sb_informal"]), (10, WO.MAKERS["nvv"])]),
        b1("wortschatz-arbeit-aemter-und-gesundheit", 2, "Wortschatz: Arbeit, Ämter und Gesundheit – Goethe-Zertifikat B1", "Arbeit, Ämter, Gesundheit",
           "Goethe-Zertifikat B1 Wortschatz üben: Wörter zu Arbeit, Behörden, Gesundheit und Schule mit Bedeutungen, Lückensätzen und festen Ausdrücken.",
           "Fachwörter aus dem Alltag", "Antrag, Frist, Bescheinigung, Probezeit, Überweisung, Elternabend: Diese Wörter stehen in vielen Prüfungstexten.",
           "Wortschatz: Arbeit, Ämter, Gesundheit und Schule",
           ["In Briefen von <b>Ämtern</b> stehen oft: Antrag, Frist, Bescheid, Bescheinigung, Unterschrift, Gebühr.",
            "Bei der <b>Arbeit</b>: Arbeitsvertrag, Probezeit, Überstunden, Schicht, Kündigung, Bewerbung.",
            "Beim <b>Arzt</b>: Versichertenkarte, Rezept, Überweisung, Krankmeldung, Sprechstunde, Notdienst."],
           [("Der Arzt schickt mich zu einem Facharzt. Was bekomme ich?", ["Papier für einen anderen Arzt"], "eine Überweisung")],
           ["Rezept (Medikament) und Überweisung (anderer Arzt) verwechseln.", "Frist (bis wann) und Termin (wann) verwechseln.", "Kündigung und Bewerbung verwechseln."],
           [("Warum sind diese Wörter wichtig?", "Viele Prüfungstexte sind Briefe von Ämtern, Firmen, Ärzten und Schulen."), NOTE_FAQ], E,
           [(18, WO.MAKERS["definition_amt"]), (14, WO.MAKERS["odd_amt"]), (8, WO.MAKERS["kontext"]), (16, WO.MAKERS["nvv"]), (16, SB.MAKERS["sb_formal"]), (6, WO.MAKERS["thema"])]),
        b1("nomen-verb-verbindungen-und-wortbildung", 3, "Nomen-Verb-Verbindungen und Wortbildung – Goethe-Zertifikat B1", "Nomen-Verb-Verbindungen",
           "Goethe-Zertifikat B1 Wortschatz üben: einen Antrag stellen, eine Entscheidung treffen, Bescheid geben, Nomen auf -ung, -heit, -keit, Adjektive und Gegenteile mit un-.",
           "Feste Ausdrücke als Ganzes lernen", "einen Antrag stellen, eine Frage stellen, eine Entscheidung treffen, Rücksicht nehmen. Wortbildung: lösen → die Lösung.",
           "Wortschatz: feste Verbindungen und Wortbildung",
           ["Viele Nomen haben ein <b>festes Verb</b>: einen Antrag <b>stellen</b>, eine Entscheidung <b>treffen</b>, Bescheid <b>geben</b>, Platz <b>nehmen</b>.",
            "<b>Nomen bilden</b>: Verb + -ung (die Lösung), Adjektiv + -heit/-keit (die Gesundheit, die Möglichkeit). Nomen auf -ung, -heit, -keit sind <b>feminin</b>.",
            "<b>Gegenteil</b> mit un-: freundlich – unfreundlich. Bei zusammengesetzten Nomen gibt das <b>letzte</b> Wort den Artikel: die Haustür."],
           [("eine Entscheidung ____", ["feste Verbindung"], "treffen")],
           ["Feste Verbindungen wörtlich aus der Muttersprache übersetzen (eine Entscheidung machen).", "Bei -ung-Nomen „der“ benutzen.", "Den Artikel vom ersten Teil eines Kompositums nehmen."],
           [("Wo helfen Nomen-Verb-Verbindungen?", "Vor allem in formellen Briefen: einen Antrag stellen, eine Frage stellen, Bescheid geben."), NOTE_FAQ], E,
           [(36, WO.MAKERS["nvv"]), (20, WO.MAKERS["wortbildung"]), (10, WO.MAKERS["synant"]), (12, WO.MAKERS["odd_all"]), (6, WO.MAKERS["definition_all"])]),
    ]


# ================================================================ Goethe-Zertifikat B1: Schreiben und Sprechen
def b1_ss(cc):
    _set(cc)
    return [
        b1("schreiben-e-mails-und-briefe", 1, "Schreiben: E-Mails und Briefe – Goethe-Zertifikat B1", "Schreiben: E-Mails und Briefe",
           "Goethe-Zertifikat B1 Schreiben üben: persönliche E-Mail (Teil 1), Forumsbeitrag (Teil 2) und halbformelle Nachricht (Teil 3) mit passender Anrede, allen Inhaltspunkten und Redemitteln.",
           "Drei Punkte, passende Form", "Teil 1 und 3: alle Inhaltspunkte, Anrede, Gruß. Formell oder informell? Sätze mit weil, deshalb, obwohl verbinden.",
           "Schreiben Teil 1 bis 3: E-Mails, Meinung und halbformelle Nachrichten",
           ["<b>Teil 1</b>: eine persönliche E-Mail (etwa 80 Wörter) mit drei Inhaltspunkten. <b>Teil 3</b>: eine kurze, halbformelle Nachricht (etwa 40 Wörter).",
            "Wähle die richtige <b>Form</b>: du (Freunde) oder Sie (Kursleiterin, Chef, Firma), passende Anrede und passender Gruß.",
            "Verbinde Sätze mit <b>Konnektoren</b> und bearbeite jeden Inhaltspunkt."],
           [("Sie schreiben Ihrer Kursleiterin, dass Sie krank sind. Welche Anrede passt?", ["Kursleiterin → Sie-Form", "Name bekannt"], "Liebe Frau Krause, / Sehr geehrte Frau Krause,")],
           ["Inhaltspunkte vergessen.", "du und Sie mischen.", "Nur kurze Hauptsätze ohne Konnektoren schreiben."],
           [("Wie viel Zeit habe ich für Schreiben?", "60 Minuten für drei Teile. Teil 1 etwa 20 Minuten, Teil 2 etwa 25, Teil 3 etwa 15."), NOTE_FAQ],
           rules([t for t in TF_BRIEF if "DTZ" not in t], "das Schreiben", 3, 2),
           [(18, RE.register), (10, RE.schreibcheck), (22, SB.MAKERS["sb_formal"]), (18, SB.MAKERS["sb_informal"]), (14, RE.situation)]),
        b1("sprechen-gemeinsam-etwas-planen", 2, "Sprechen Teil 1: gemeinsam etwas planen – Goethe-Zertifikat B1", "Sprechen: etwas planen",
           "Goethe-Zertifikat B1 Sprechen Teil 1 üben: mit einem Partner etwas planen, Vorschläge machen, reagieren, zustimmen, widersprechen und sich einigen.",
           "Vorschlagen, reagieren, einigen", "Wie wäre es, wenn …? Das ist eine gute Idee. Ich habe einen anderen Vorschlag. Dann machen wir es so.",
           "Sprechen Teil 1: gemeinsam etwas planen",
           ["Mache <b>Vorschläge</b> zu jedem Punkt (Wann? Wo? Was mitbringen? Wer macht was?).",
            "<b>Reagiere</b> auf den Partner: Zustimmung, Widerspruch mit Grund oder ein Gegenvorschlag.",
            "Am Ende eine <b>Einigung</b>: Gut, dann treffen wir uns um 10 Uhr."],
           [("Ihre Partnerin schlägt vor, am Montag zu feiern. Sie finden den Tag schlecht. Was sagen Sie?", ["widersprechen mit Grund", "Gegenvorschlag"], "Montag ist schwierig, da arbeiten viele lange. Wie wäre es mit Freitag?")],
           ["Nicht auf den Partner reagieren.", "Nur „ja“ oder „nein“ sagen.", "Keinen eigenen Vorschlag machen."],
           [("Wie lange dauert Teil 1?", "Etwa drei Minuten. Beide Partner sprechen etwa gleich viel."), NOTE_FAQ], E,
           [(30, RE.situation), (26, RE.MAKERS["dialog"]), (14, RE.funktion), (14, MEIN.MAKERS["stance"]), (8, MEIN.MAKERS["who"])]),
        b1("sprechen-praesentation-und-diskussion", 3, "Sprechen Teil 2 und 3: Präsentation – Goethe-Zertifikat B1", "Präsentation und Diskussion",
           "Goethe-Zertifikat B1 Sprechen Teil 2 und 3 üben: eine Präsentation gliedern, eigene Erfahrungen und das Heimatland nennen, Vor- und Nachteile und Meinung, Fragen stellen.",
           "Fünf Folien, fünf Teile", "Thema, eigene Erfahrung, Heimatland, Vor- und Nachteile, Schluss. Danach Fragen beantworten und eine Frage stellen.",
           "Sprechen Teil 2 und 3: ein Thema präsentieren und darüber sprechen",
           ["Die Präsentation hat <b>fünf Teile</b>: Thema vorstellen, eigene Erfahrung, Situation im Heimatland, Vor- und Nachteile mit Meinung, Abschluss und Dank.",
            "Benutze <b>Redemittel</b> für jeden Teil: In meiner Präsentation geht es um … – Ein Vorteil ist … – Zum Schluss …",
            "In <b>Teil 3</b> stellt man dem Partner eine Frage und antwortet auf seine Fragen."],
           [("Welcher Satz passt zum Schluss einer Präsentation?", ["Abschluss = Dank / Zusammenfassung"], "Vielen Dank für Ihre Aufmerksamkeit.")],
           ["Teile der Präsentation weglassen.", "Nur vorlesen statt frei sprechen.", "Vor- und Nachteile nennen, aber keine eigene Meinung."],
           [("Wie lange soll die Präsentation sein?", "Etwa drei bis vier Minuten. Danach ein bis zwei Minuten Fragen."), NOTE_FAQ], E,
           [(20, RE.praesentation), (22, MEIN.MAKERS["argument"]), (18, MEIN.MAKERS["stance"]), (16, RE.situation), (8, RE.funktion)]),
    ]
