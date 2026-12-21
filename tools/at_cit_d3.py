# -*- coding: utf-8 -*-
"""Staatsbürgerschaftstest Österreich, Teil 3: die Bundesländer (drv.py at-cit bundeslaender)."""
import drv
import de_cit_c as C
from de_cit_d4 import zuord
from sci_common import item


def U(*a, **k):
    return drv.U("at-cit", *a, **k)


LAND = [  # Land, Hauptstadt, Landespatron, Tag
    ("Wien", "Wien", "der heilige Leopold", "15. November"),
    ("Niederösterreich", "St. Pölten", "der heilige Leopold", "15. November"),
    ("Oberösterreich", "Linz", "der heilige Florian", "4. Mai"),
    ("Salzburg", "Salzburg", "der heilige Rupert", "24. September"),
    ("Tirol", "Innsbruck", "der heilige Josef", "19. März"),
    ("Vorarlberg", "Bregenz", "der heilige Josef", "19. März"),
    ("Kärnten", "Klagenfurt am Wörthersee", "der heilige Josef", "19. März"),
    ("Steiermark", "Graz", "der heilige Josef", "19. März"),
    ("Burgenland", "Eisenstadt", "der heilige Martin", "11. November"),
]
NAMES = [x[0] for x in LAND]
CAPS = [x[1] for x in LAND]
CITY = {
    "Niederösterreich": ["Wiener Neustadt", "Krems an der Donau", "Baden", "Amstetten", "Mödling", "Tulln"],
    "Oberösterreich": ["Wels", "Steyr", "Braunau am Inn", "Gmunden", "Bad Ischl"],
    "Salzburg": ["Hallein", "Zell am See", "Saalfelden", "Bischofshofen"],
    "Tirol": ["Kufstein", "Lienz", "Kitzbühel", "Schwaz", "Landeck"],
    "Vorarlberg": ["Dornbirn", "Feldkirch", "Bludenz", "Lustenau"],
    "Kärnten": ["Villach", "Wolfsberg", "Spittal an der Drau", "St. Veit an der Glan"],
    "Steiermark": ["Leoben", "Kapfenberg", "Bruck an der Mur", "Mariazell", "Bad Radkersburg"],
    "Burgenland": ["Neusiedl am See", "Oberwart", "Mattersburg", "Güssing", "Rust"],
}
TRAP = [("Villach", "Kärnten", "Klagenfurt am Wörthersee"), ("Wels", "Oberösterreich", "Linz"), ("Dornbirn", "Vorarlberg", "Bregenz"),
        ("Wiener Neustadt", "Niederösterreich", "St. Pölten"), ("Leoben", "Steiermark", "Graz"), ("Kufstein", "Tirol", "Innsbruck"),
        ("Neusiedl am See", "Burgenland", "Eisenstadt"), ("Feldkirch", "Vorarlberg", "Bregenz"), ("Krems an der Donau", "Niederösterreich", "St. Pölten")]
BORDER = {
    "Niederösterreich": ["Tschechien", "Slowakei"], "Oberösterreich": ["Deutschland", "Tschechien"], "Salzburg": ["Deutschland"],
    "Tirol": ["Deutschland", "Italien", "Schweiz"], "Vorarlberg": ["Deutschland", "Schweiz", "Liechtenstein"], "Kärnten": ["Italien", "Slowenien"],
    "Steiermark": ["Slowenien"], "Burgenland": ["Slowakei", "Ungarn", "Slowenien"],
}
NACHBAR = ["Deutschland", "Tschechien", "Slowakei", "Ungarn", "Slowenien", "Italien", "Schweiz", "Liechtenstein"]
NATUR = [
    ("der Großglockner", "der höchste Berg Österreichs (3.798 m) an der Grenze von Kärnten und Tirol"),
    ("der Neusiedler See", "ein großer Steppensee im Burgenland an der Grenze zu Ungarn"),
    ("der Bodensee", "ein großer See, an dem Vorarlberg, Deutschland und die Schweiz liegen"),
    ("die Donau", "der größte Fluss Österreichs, der durch Oberösterreich, Niederösterreich und Wien fließt"),
    ("der Wörthersee", "ein bekannter Badesee in Kärnten"),
    ("die Wachau", "ein Tal an der Donau in Niederösterreich, bekannt für Wein und Marillen"),
    ("das Salzkammergut", "eine Seenlandschaft in Salzburg, Oberösterreich und der Steiermark"),
    ("der Nationalpark Hohe Tauern", "der größte Nationalpark Österreichs in Kärnten, Salzburg und Tirol"),
    ("der Erzberg", "ein Berg in der Steiermark, an dem seit Jahrhunderten Eisenerz abgebaut wird"),
    ("der Arlberg", "ein Gebirgspass zwischen Tirol und Vorarlberg"),
]
GESCH = [
    ("Salzburg", "kam 1816 endgültig zu Österreich; vorher war es ein selbstständiges Fürsterzbistum"),
    ("Burgenland", "kam 1921 von Ungarn zu Österreich"),
    ("Wien", "ist seit 1922 ein eigenes Bundesland und gleichzeitig eine Gemeinde"),
    ("Kärnten", "entschied sich bei der Volksabstimmung am 10. Oktober 1920 für den Verbleib bei Österreich"),
    ("Tirol", "verlor nach dem Ersten Weltkrieg Südtirol an Italien"),
    ("Vorarlberg", "stimmte 1919 für Verhandlungen über einen Anschluss an die Schweiz, der aber nicht zustande kam"),
    ("Niederösterreich", "hat seit 1986 mit St. Pölten eine eigene Landeshauptstadt; vorher war das Wien"),
    ("Oberösterreich", "ist das Land, in dem Linz als Industrie- und Kulturstadt an der Donau liegt"),
    ("Steiermark", "wird wegen seiner vielen Wälder auch „die grüne Mark“ genannt"),
]
G_ART = {
    "ein Bundesland an der Donau": ["Oberösterreich", "Niederösterreich", "Wien"],
    "ein Bundesland ohne Grenze zum Ausland": ["Wien"],
    "ein Bundesland mit Grenze zu Deutschland": ["Oberösterreich", "Salzburg", "Tirol", "Vorarlberg"],
    "ein Bundesland mit Grenze zu Italien": ["Tirol", "Kärnten"],
}
G_HS = {
    "eine Landeshauptstadt": CAPS[1:],
    "keine Landeshauptstadt": ["Villach", "Wels", "Dornbirn", "Wiener Neustadt", "Leoben", "Kufstein", "Feldkirch", "Steyr", "Krems an der Donau", "Hallein"],
}
G_EB = {
    "eine Aufgabe der Länder": ["Raumordnung", "Naturschutz", "Kindergärten", "Jagd und Fischerei", "Baurecht", "Landesstraßen"],
    "eine Aufgabe des Bundes": ["Bundesheer", "Außenpolitik", "Staatsbürgerschaftsrecht", "Strafrecht", "Autobahnen", "Universitäten"],
    "eine Aufgabe der Gemeinden": ["Müllabfuhr", "Wasserversorgung", "Friedhöfe", "örtliche Straßenbeleuchtung", "Volksschulgebäude", "Meldewesen"],
}
LQA = [
    ("Wie viele Bundesländer hat Österreich?", "Neun", ["Sieben", "Acht", "Zehn"], "Dazu gehört auch die Bundeshauptstadt Wien."),
    ("Welches Bundesland ist flächenmäßig das größte?", "Niederösterreich", ["Tirol", "Steiermark", "Oberösterreich"], "Es hat rund 19.000 km²."),
    ("Welches Bundesland ist flächenmäßig das kleinste?", "Wien", ["Burgenland", "Vorarlberg", "Salzburg"], "Wien hat rund 415 km²."),
    ("In welchem Bundesland leben die meisten Menschen?", "In Wien", ["In Niederösterreich", "In der Steiermark", "In Tirol"], "Wien hat rund zwei Millionen Einwohner."),
    ("Wie heißt die Regierungschefin oder der Regierungschef eines Bundeslandes?", "Landeshauptfrau oder Landeshauptmann", ["Ministerpräsident", "Bundeskanzler", "Gouverneur"],
     "Sie oder er wird vom Landtag gewählt."),
    ("Wer ist in Wien Landeshauptmann?", "Der Bürgermeister von Wien", ["Der Bundespräsident", "Der Bundeskanzler", "Der Präsident des Nationalrates"],
     "Wien ist Land und Gemeinde zugleich; der Gemeinderat ist auch Landtag."),
    ("Wer wählt den Landeshauptmann?", "Der Landtag", ["Der Nationalrat", "Der Bundespräsident", "Der Bundesrat"], "Der Bundespräsident gelobt ihn an."),
    ("Wie heißt der höchste Berg Österreichs?", "Großglockner", ["Zugspitze", "Dachstein", "Wildspitze"], "Er ist 3.798 m hoch."),
    ("Welches Bundesland kam als letztes zu Österreich?", "Burgenland (1921)", ["Salzburg (1816)", "Vorarlberg (1919)", "Tirol (1945)"], "Vorher gehörte es zu Ungarn."),
    ("An wie viele Staaten grenzt Österreich?", "An acht", ["An sechs", "An fünf", "An zehn"],
     "Deutschland, Tschechien, Slowakei, Ungarn, Slowenien, Italien, Schweiz und Liechtenstein."),
    ("Welche Volksgruppen sind in Österreich anerkannt?", "Unter anderem Kärntner Slowenen, Burgenlandkroaten und Roma", ["Nur Deutschsprachige",
     "Nur Wiener und Tiroler", "Keine, es gibt keine Volksgruppen"], "Sie haben besondere Rechte, zum Beispiel zweisprachige Ortstafeln."),
    ("Wie heißt das Parlament eines Bundeslandes?", "Landtag", ["Bundesrat", "Nationalrat", "Stadtsenat"], "Die Landtage beschließen Landesgesetze."),
]
LTF = [
    "die Landeshauptstadt von Niederösterreich ist [St. Pölten|Wiener Neustadt|Krems an der Donau|Baden]",
    "die Landeshauptstadt von Kärnten ist [Klagenfurt am Wörthersee|Villach|Wolfsberg|Spittal an der Drau]",
    "die Landeshauptstadt von Vorarlberg ist [Bregenz|Dornbirn|Feldkirch|Bludenz]",
    "die Landeshauptstadt des Burgenlandes ist [Eisenstadt|Neusiedl am See|Oberwart|Mattersburg]",
    "die Landeshauptstadt der Steiermark ist [Graz|Leoben|Kapfenberg|Bruck an der Mur]",
    "das flächenmäßig größte Bundesland ist [Niederösterreich|Tirol|Steiermark|Kärnten]",
    "der höchste Berg Österreichs ist der [Großglockner|Dachstein|Ötscher|Schneeberg]",
    "der Neusiedler See liegt im [Burgenland|Kärnten|Salzkammergut|Tirol]",
    "der Landeshauptmann wird vom [Landtag|Nationalrat|Bundespräsidenten|Volk direkt] gewählt",
    ("Wien ist zugleich Bundesland und Gemeinde.", "Wien gehört zum Bundesland Niederösterreich."),
    ("Jedes Bundesland hat einen eigenen Landtag.", "Nur Wien und Tirol haben einen Landtag."),
    ("Das Burgenland gehörte bis 1921 zu Ungarn.", "Das Burgenland gehörte bis 1921 zu Italien."),
    ("Die Landtage entsenden Mitglieder in den Bundesrat.", "Der Bundesrat wird direkt vom Volk gewählt."),
]


def cap_maker(R, lv):
    l, h = R.choice(LAND[1:])[:2]
    if R.random() < 0.5:
        w = [x for x in CAPS[1:] if x != h]
        R.shuffle(w)
        return item("Wie heißt die Landeshauptstadt von %s?" % l, h, w[:3], "Die Landeshauptstadt von %s ist %s." % (l, h))
    w = [x for x in NAMES if x != l]
    R.shuffle(w)
    return item("%s ist die Landeshauptstadt von welchem Bundesland?" % h, l, w[:3], "%s ist die Landeshauptstadt von %s." % (h, l))


def city_maker(R, lv):
    l = R.choice(sorted(CITY))
    c = R.choice(CITY[l])
    w = [x for x in NAMES if x not in (l, "Wien")]
    R.shuffle(w)
    return item("In welchem Bundesland liegt %s?" % c, l, w[:3], "%s liegt in %s." % (c, l))


def trap_maker(R, lv):
    c, l, h = R.choice(TRAP)
    o = [x for x in CAPS[1:] if x != h]
    R.shuffle(o)
    return item("Welche Stadt ist die Landeshauptstadt von %s?" % l, h, [c] + o[:2],
                "Die Landeshauptstadt ist %s. %s ist eine wichtige Stadt in %s, aber nicht die Hauptstadt." % (h, c, l))


def border_maker(R, lv):
    l = R.choice(sorted(BORDER))
    if R.random() < 0.5:
        a = R.choice(BORDER[l])
        w = [x for x in NACHBAR if x not in BORDER[l]]
        R.shuffle(w)
        return item("An welchen Staat grenzt %s?" % l, a, w[:3], "%s grenzt an %s." % (l, ", ".join(BORDER[l])))
    a = R.choice(NACHBAR)
    lands = [x for x in BORDER if a in BORDER[x]]
    w = [x for x in NAMES if x not in lands]
    R.shuffle(w)
    return item("Welches Bundesland grenzt an %s?" % a, R.choice(lands), w[:3], "An %s grenzen: %s." % (a, ", ".join(lands)))


def patron_maker(R, lv):
    l, _, p, d = R.choice(LAND)
    if R.random() < 0.5:
        w = sorted({x[2] for x in LAND} - {p})
        R.shuffle(w)
        w = w[:3]
        return item("Wer ist der Landespatron von %s?" % l, p[:1].upper() + p[1:], [x[:1].upper() + x[1:] for x in w], "Landespatron von %s ist %s (Gedenktag: %s)." % (l, p, d))
    w = sorted({x[3] for x in LAND} - {d})
    return item("An welchem Tag feiert %s seinen Landespatron?" % l, d, w[:3], "%s feiert %s am %s." % (l, p, d))


def same_maker(R, lv):
    l = R.choice(sorted(CITY))
    pool = CITY[l] + [dict((x[0], x[1]) for x in LAND)[l]]
    c, a = R.sample(pool, 2)
    others = [x for k in CITY if k != l for x in CITY[k]] + [x for x in CAPS[1:] if x not in pool]
    R.shuffle(others)
    return item("Welche Stadt liegt im selben Bundesland wie %s?" % c, a, others[:3], "%s und %s liegen beide in %s." % (c, a, l))


ORT = {
    "Tirol": ["das Zillertal", "das Ötztal", "die Wildspitze", "das Inntal", "der Achensee", "das Stubaital"],
    "Kärnten": ["der Wörthersee", "der Millstätter See", "der Ossiacher See", "der Weißensee", "das Gailtal"],
    "Salzburg": ["das Gasteinertal", "die Krimmler Wasserfälle", "der Pinzgau", "der Pongau", "die Eisriesenwelt in Werfen"],
    "Steiermark": ["der Erzberg", "die Schladming-Dachstein-Region", "die Südsteirische Weinstraße", "das Ennstal", "der Grüne See bei Tragöß"],
    "Oberösterreich": ["der Traunsee", "der Attersee", "das Mühlviertel", "das Innviertel", "Hallstatt"],
    "Niederösterreich": ["die Wachau", "das Weinviertel", "der Schneeberg", "das Waldviertel", "das Stift Melk"],
    "Burgenland": ["der Seewinkel", "die Burg Forchtenstein", "das Schloss Esterházy in Eisenstadt", "der Nationalpark Neusiedler See – Seewinkel"],
    "Vorarlberg": ["der Bregenzerwald", "das Montafon", "das Kleinwalsertal", "das Große Walsertal"],
    "Wien": ["der Stephansdom", "das Schloss Schönbrunn", "der Prater", "die Hofburg", "das Parlament"],
}
G_NB = {
    "ein Nachbarstaat Österreichs": NACHBAR,
    "kein Nachbarstaat Österreichs": ["Polen", "Frankreich", "Kroatien", "Belgien", "Serbien", "Dänemark", "Rumänien", "die Niederlande"],
}


def ort_maker(R, lv):
    l = R.choice(sorted(ORT))
    o = R.choice(ORT[l])
    w = [x for x in NAMES if x != l]
    R.shuffle(w)
    return item("In welchem Bundesland liegt %s?" % o, l, w[:3], "%s liegt in %s." % (o[:1].upper() + o[1:], l))


UNITS = [
    U("bundeslaender-und-landeshauptstaedte", 1, "Bundesländer und Landeshauptstädte: Staatsbürgerschaftstest", "Länder und Hauptstädte",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über die neun Bundesländer: Landeshauptstädte, Städte, Landespatrone und die Größe der Länder.",
      "9 Länder, 9 Landeshauptstädte", "St. Pölten, Linz, Salzburg, Innsbruck, Bregenz, Klagenfurt, Graz, Eisenstadt und Wien, wichtige Städte und Landespatrone.",
      "Die neun Bundesländer und ihre Landeshauptstädte",
      ["Österreich hat <b>neun Bundesländer</b>. Wien ist Bundeshauptstadt und zugleich Bundesland.",
       "Achtung: Nicht immer ist die bekannteste Stadt die Hauptstadt. In Kärnten ist es <b>Klagenfurt</b> (nicht Villach), in Vorarlberg <b>Bregenz</b> (nicht Dornbirn), in Niederösterreich <b>St. Pölten</b>.",
       "Das größte Land ist <b>Niederösterreich</b>, das kleinste und bevölkerungsreichste ist <b>Wien</b>. Bei der Prüfung gibt es auch Fragen zu Ihrem Bundesland."],
      [("Ist Villach die Landeshauptstadt von Kärnten?", ["Villach ist eine große Stadt in Kärnten", "Landeshauptstadt ist aber Klagenfurt"], "Nein, das ist Klagenfurt am Wörthersee")],
      ["Die größte Stadt mit der Landeshauptstadt verwechseln (Villach, Dornbirn, Wels).", "Denken, Wien sei Hauptstadt von Niederösterreich; seit 1986 ist das St. Pölten.",
       "Denken, Österreich habe zehn Bundesländer."],
      [("Kommen Fragen zu meinem Bundesland in der Prüfung?", "Ja. Neben den allgemeinen Fragen gibt es Fragen zur Geschichte und Politik des eigenen Bundeslandes. Die Länder stellen Lernunterlagen bereit."),
       ("Warum ist Wien Land und Stadt zugleich?", "Seit 1922 ist Wien ein eigenes Bundesland. Der Gemeinderat ist zugleich Landtag, der Bürgermeister zugleich Landeshauptmann.")],
      dict(qa=LQA, tf=LTF, topic="die Bundesländer", w_roman=2, w_count=1),
      [(26, cap_maker), (14, trap_maker), (16, city_maker), (12, patron_maker),
       (8, C.limit(zuord([x[:2] for x in LAND[1:]], "Welche Zuordnung von Land und Landeshauptstadt ist richtig?", "Welche Zuordnung von Land und Landeshauptstadt ist FALSCH?"), 150))]
      + C.grp(G_HS, 14, 8)),
    U("lage-natur-und-nachbarlaender", 2, "Lage, Natur und Nachbarländer: Staatsbürgerschaftstest", "Lage und Natur",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über die Lage der Bundesländer: Städte, Nachbarländer, Großglockner, Donau, Seen und Landschaften.",
      "Acht Nachbarländer, die Donau, die Alpen", "Welche Stadt in welchem Land liegt, welches Land an welchen Staat grenzt, Großglockner, Neusiedler See und Bodensee.",
      "Lage, Landschaften und Nachbarländer der Bundesländer",
      ["Österreich grenzt an <b>acht Staaten</b>: Deutschland, Tschechien, Slowakei, Ungarn, Slowenien, Italien, Schweiz und Liechtenstein.",
       "Die <b>Donau</b> fließt durch Oberösterreich, Niederösterreich und Wien. Der höchste Berg ist der <b>Großglockner</b> (3.798 m).",
       "Im Westen liegt der <b>Bodensee</b> (Vorarlberg), im Osten der <b>Neusiedler See</b> (Burgenland)."],
      [("An welche Staaten grenzt Vorarlberg?", ["Vorarlberg liegt ganz im Westen", "Nachbarn: Deutschland, Schweiz, Liechtenstein"], "Deutschland, Schweiz und Liechtenstein")],
      ["Denken, Österreich grenze an Frankreich oder Polen.", "Denken, die Steiermark grenze an Ungarn; an Ungarn grenzt nur das Burgenland.",
       "Bodensee (Vorarlberg) und Neusiedler See (Burgenland) verwechseln."],
      [("Welches Bundesland hat keine Grenze zum Ausland?", "Nur Wien. Alle anderen acht Bundesländer grenzen an mindestens einen Nachbarstaat."),
       ("Wo liegt der Nationalpark Hohe Tauern?", "In Kärnten, Salzburg und Tirol. Er ist der größte Nationalpark Österreichs.")],
      dict(qa=LQA, tf=LTF, topic="die Bundesländer", w_roman=2, w_count=1, w_qa=10),
      [(30, city_maker), (26, border_maker), (30, same_maker), (30, ort_maker), C.pr(NATUR, "Was ist %s?", "Wie heißt das: %s?", 16)] + C.grp(G_ART, 12, 8) + C.grp(G_NB, 12, 8)),
    U("landtage-geschichte-und-aufgaben", 3, "Landtage, Geschichte und Aufgaben der Länder: Staatsbürgerschaftstest", "Landtage und Länderaufgaben",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über Landtag und Landeshauptmann, die Geschichte der Bundesländer und die Aufgaben von Bund, Ländern und Gemeinden.",
      "Landtag wählt Landeshauptmann", "Landtag, Landesregierung, Wien als Land und Gemeinde, Burgenland 1921, Kärntner Volksabstimmung 1920 und die Aufgaben der Länder.",
      "Die Landespolitik und die Geschichte der Bundesländer",
      ["Jedes Land hat einen <b>Landtag</b>. Er beschließt Landesgesetze und wählt die <b>Landesregierung</b> mit dem <b>Landeshauptmann</b> an der Spitze.",
       "In Wien ist der <b>Gemeinderat</b> zugleich Landtag und der <b>Bürgermeister</b> zugleich Landeshauptmann.",
       "Geschichte: <b>Salzburg</b> kam 1816 zu Österreich, das <b>Burgenland</b> 1921; in <b>Kärnten</b> gab es 1920 eine Volksabstimmung."],
      [("Wer ist in Wien Landeshauptmann?", ["Wien ist Land und Gemeinde", "Der Bürgermeister ist zugleich Landeshauptmann"], "Der Bürgermeister von Wien")],
      ["Landtag (Land) und Nationalrat (Bund) verwechseln.", "Denken, der Landeshauptmann werde vom Bundespräsidenten gewählt.",
       "Die Aufgaben von Bund, Ländern und Gemeinden vertauschen (zum Beispiel ist das Bundesheer Sache des Bundes)."],
      [("Was sind Landesgesetze?", "Gesetze, die nur in einem Bundesland gelten, zum Beispiel zum Bauen, zum Naturschutz oder zu Kindergärten."),
       ("Was ist eine Bezirkshauptmannschaft?", "Die Verwaltungsbehörde eines Bezirks. In Statutarstädten übernimmt der Magistrat diese Aufgaben.")],
      dict(qa=LQA, tf=LTF, topic="die Bundesländer", w_roman=2, w_count=1, w_qa=14),
      [C.pr(GESCH, "Was stimmt über %s?", "Welches Bundesland ist gemeint: Es %s.", 22), (12, patron_maker), (10, cap_maker)] + C.grp(G_EB, 18, 12)),
]
