# -*- coding: utf-8 -*-
"""Einbürgerungstest, Teil 4: die Bundesländer (drv.py de-cit bundeslaender)."""
import drv
import de_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("de-cit", *a, **k)


LAND = [  # Land, Hauptstadt, Parlament, Regierungschef, Stimmen im Bundesrat
    ("Baden-Württemberg", "Stuttgart", "Landtag", "Ministerpräsident", 6),
    ("Bayern", "München", "Landtag", "Ministerpräsident", 6),
    ("Berlin", "Berlin", "Abgeordnetenhaus", "Regierender Bürgermeister", 4),
    ("Brandenburg", "Potsdam", "Landtag", "Ministerpräsident", 4),
    ("Bremen", "Bremen", "Bürgerschaft", "Präsident des Senats und Bürgermeister", 3),
    ("Hamburg", "Hamburg", "Bürgerschaft", "Erster Bürgermeister", 3),
    ("Hessen", "Wiesbaden", "Landtag", "Ministerpräsident", 5),
    ("Mecklenburg-Vorpommern", "Schwerin", "Landtag", "Ministerpräsident", 3),
    ("Niedersachsen", "Hannover", "Landtag", "Ministerpräsident", 6),
    ("Nordrhein-Westfalen", "Düsseldorf", "Landtag", "Ministerpräsident", 6),
    ("Rheinland-Pfalz", "Mainz", "Landtag", "Ministerpräsident", 4),
    ("Saarland", "Saarbrücken", "Landtag", "Ministerpräsident", 3),
    ("Sachsen", "Dresden", "Landtag", "Ministerpräsident", 4),
    ("Sachsen-Anhalt", "Magdeburg", "Landtag", "Ministerpräsident", 4),
    ("Schleswig-Holstein", "Kiel", "Landtag", "Ministerpräsident", 4),
    ("Thüringen", "Erfurt", "Landtag", "Ministerpräsident", 4),
]
NAMES = [x[0] for x in LAND]
FLAECHEN = [x for x in LAND if x[0] not in ("Berlin", "Hamburg", "Bremen")]
CITY = {
    "Nordrhein-Westfalen": ["Köln", "Dortmund", "Essen", "Bonn", "Münster", "Aachen", "Bielefeld"],
    "Hessen": ["Frankfurt am Main", "Kassel", "Darmstadt", "Marburg"],
    "Bayern": ["Nürnberg", "Augsburg", "Regensburg", "Würzburg", "Ingolstadt"],
    "Baden-Württemberg": ["Karlsruhe", "Freiburg im Breisgau", "Heidelberg", "Mannheim", "Ulm"],
    "Sachsen": ["Leipzig", "Chemnitz", "Zwickau", "Görlitz"],
    "Sachsen-Anhalt": ["Halle (Saale)", "Dessau-Roßlau", "Wittenberg"],
    "Thüringen": ["Jena", "Weimar", "Gera", "Eisenach"],
    "Mecklenburg-Vorpommern": ["Rostock", "Greifswald", "Stralsund", "Wismar"],
    "Niedersachsen": ["Braunschweig", "Osnabrück", "Göttingen", "Wolfsburg", "Oldenburg"],
    "Schleswig-Holstein": ["Lübeck", "Flensburg", "Neumünster"],
    "Rheinland-Pfalz": ["Koblenz", "Trier", "Ludwigshafen", "Kaiserslautern"],
    "Saarland": ["Neunkirchen", "Homburg", "Saarlouis"],
    "Brandenburg": ["Cottbus", "Frankfurt (Oder)", "Brandenburg an der Havel"],
    "Bremen": ["Bremerhaven"],
}
BORDER = {
    "Schleswig-Holstein": ["Dänemark"], "Mecklenburg-Vorpommern": ["Polen"], "Brandenburg": ["Polen"], "Sachsen": ["Polen", "Tschechien"],
    "Bayern": ["Tschechien", "Österreich"], "Baden-Württemberg": ["Schweiz", "Frankreich"], "Rheinland-Pfalz": ["Frankreich", "Luxemburg", "Belgien"],
    "Saarland": ["Frankreich", "Luxemburg"], "Nordrhein-Westfalen": ["Belgien", "Niederlande"], "Niedersachsen": ["Niederlande"],
}
NACHBAR = ["Dänemark", "Polen", "Tschechien", "Österreich", "Schweiz", "Frankreich", "Luxemburg", "Belgien", "Niederlande"]
WAPPEN = [
    ("Berlin", "ein schwarzer Bär"), ("Bremen", "ein silberner Schlüssel"), ("Hamburg", "eine weiße Burg mit drei Türmen"),
    ("Niedersachsen", "ein weißes Pferd auf rotem Grund"), ("Brandenburg", "ein roter Adler"), ("Bayern", "weiß-blaue Rauten"),
    ("Mecklenburg-Vorpommern", "ein schwarzer Stierkopf"), ("Baden-Württemberg", "drei schwarze Löwen auf goldenem Grund"),
]


def cap_maker(R, lv):
    l, h = R.choice(FLAECHEN)[:2]
    if R.random() < 0.5:
        w = [x[1] for x in FLAECHEN if x[0] != l]
        R.shuffle(w)
        w.sort(key=lambda c: abs(len(c) - len(h)) + R.random() * 6)
        return item("Wie heißt die Landeshauptstadt von %s?" % l, h, w[:3], "Die Landeshauptstadt von %s ist %s." % (l, h))
    w = [x[0] for x in FLAECHEN if x[0] != l]
    R.shuffle(w)
    return item("%s ist die Landeshauptstadt von welchem Bundesland?" % h, l, w[:3], "%s ist die Landeshauptstadt von %s." % (h, l))


def city_maker(R, lv):
    l = R.choice(sorted(CITY))
    c = R.choice(CITY[l])
    w = [x for x in NAMES if x != l and x not in ("Berlin", "Hamburg")]
    R.shuffle(w)
    return item("In welchem Bundesland liegt die Stadt %s?" % c, l, w[:3], "%s liegt in %s." % (c, l))


def big_city_trap(R, lv):
    rows = [("Köln", "Nordrhein-Westfalen", "Düsseldorf"), ("Frankfurt am Main", "Hessen", "Wiesbaden"), ("Nürnberg", "Bayern", "München"),
            ("Leipzig", "Sachsen", "Dresden"), ("Halle (Saale)", "Sachsen-Anhalt", "Magdeburg"), ("Rostock", "Mecklenburg-Vorpommern", "Schwerin"),
            ("Lübeck", "Schleswig-Holstein", "Kiel"), ("Koblenz", "Rheinland-Pfalz", "Mainz"), ("Karlsruhe", "Baden-Württemberg", "Stuttgart"),
            ("Braunschweig", "Niedersachsen", "Hannover"), ("Jena", "Thüringen", "Erfurt"), ("Cottbus", "Brandenburg", "Potsdam")]
    c, l, h = R.choice(rows)
    others = [x[1] for x in FLAECHEN if x[0] != l]
    R.shuffle(others)
    return item("Welche Stadt ist die Landeshauptstadt von %s?" % l, h, [c] + others[:2],
                "Die Landeshauptstadt ist %s. %s ist eine große Stadt in %s, aber nicht die Hauptstadt." % (h, c, l))


def border_maker(R, lv):
    l = R.choice(sorted(BORDER))
    a = R.choice(BORDER[l])
    w = [x for x in NACHBAR if x not in BORDER[l]]
    R.shuffle(w)
    if R.random() < 0.5:
        return item("An welches Nachbarland grenzt %s?" % l, a, w[:3], "%s grenzt an %s." % (l, ", ".join(BORDER[l])))
    lands = [x for x in BORDER if a in BORDER[x]]
    w = [x for x in NAMES if x not in lands]
    R.shuffle(w)
    a2 = R.choice(lands)
    return item("Welches Bundesland grenzt an %s?" % a, a2, w[:3], "An %s grenzen: %s." % (a, ", ".join(lands)))


def votes_maker(R, lv):
    l = R.choice(LAND)
    w = [str(x) for x in (3, 4, 5, 6) if x != l[4]]
    return item("Wie viele Stimmen hat %s im Bundesrat?" % l[0], str(l[4]), w, "%s hat %d Stimmen im Bundesrat." % (l[0], l[4]))


def parl_maker(R, lv):
    l = R.choice(LAND)
    if R.random() < 0.5:
        opts = ["Landtag", "Abgeordnetenhaus", "Bürgerschaft", "Landesrat", "Senat"]
        w = [x for x in opts if x != l[2]]
        R.shuffle(w)
        return item("Wie heißt das Landesparlament von %s?" % l[0], l[2], w[:3], "Das Parlament von %s heißt %s." % (l[0], l[2]))
    opts = ["Ministerpräsident", "Regierender Bürgermeister", "Erster Bürgermeister", "Präsident des Senats und Bürgermeister", "Landeskanzler", "Gouverneur"]
    w = [x for x in opts if x != l[3]]
    R.shuffle(w)
    w.sort(key=lambda c: abs(len(c) - len(l[3])) + R.random() * 10)
    return item("Wie heißt das Amt des Regierungschefs in %s?" % l[0], l[3], w[:3], "In %s heißt der Regierungschef %s." % (l[0], l[3]))


def zuord(rows, q, wrong_q=None):
    """rows (a, b): Welche Zuordnung ist richtig? choices 'a – b'"""
    def f(R, lv):
        pick = R.sample(rows, 4)
        a, b = pick[0]
        bad = R.random() < 0.35 and wrong_q
        fmt = lambda x, y: "%s – %s" % (x, y)
        if bad:
            ok = [fmt(x, y) for x, y in pick[1:]]
            shift = [y for _, y in pick[1:]] + [b]
            for k in range(4):
                if shift[k] != pick[k][1] and dict(rows).get(pick[k][0]) != shift[k]:
                    break
            wr = fmt(pick[0][0], R.choice([y for _, y in pick[1:] if y != b]))
            it = item(wrong_q, wr, ok, "Falsch ist „%s“. Richtig: %s." % (wr, fmt(a, b)))
        else:
            ys = [y for _, y in pick[1:]]
            wr = [fmt(x, y) for (x, _), y in zip(pick[1:], ys[1:] + ys[:1])]
            if any(dict(rows).get(w.split(" – ")[0]) == w.split(" – ")[1] for w in wr):
                return None
            it = item(q, fmt(a, b), wr, "Richtig: %s." % "; ".join(fmt(x, y) for x, y in pick))
        it["key"] = "/".join(sorted(x for x, _ in pick))
        return it
    return f


G_HS = {
    "eine Landeshauptstadt": [x[1] for x in FLAECHEN],
    "keine Landeshauptstadt": ["Köln", "Frankfurt am Main", "Nürnberg", "Leipzig", "Lübeck", "Rostock", "Koblenz", "Karlsruhe", "Braunschweig", "Halle (Saale)",
                               "Jena", "Cottbus", "Dortmund", "Augsburg"],
}
G_PARL = {
    "ein Land mit einem Landtag als Parlament": [x[0] for x in LAND if x[2] == "Landtag"],
    "ein Land mit einem Senat als Landesregierung": ["Berlin", "Hamburg", "Bremen"],
}
G_EB = {
    "eine Aufgabe der Länder": ["Schulen", "Polizei", "Hochschulen", "Landesstraßen", "Theater und Museen des Landes"],
    "eine Aufgabe der Gemeinden": ["Müllabfuhr", "Kindergärten der Stadt", "Friedhöfe", "Gemeindestraßen", "Stadtbücherei", "Schwimmbäder"],
    "eine Aufgabe des Bundes": ["Bundeswehr", "Außenpolitik", "Staatsangehörigkeit", "Währung und Geld", "Bundesautobahnen"],
}


G_ART = {
    "ein Stadtstaat": ["Berlin", "Hamburg", "Bremen"],
    "ein Freistaat": ["Bayern", "Sachsen", "Thüringen"],
    "ein neues Bundesland (seit 1990)": ["Brandenburg", "Mecklenburg-Vorpommern", "Sachsen", "Sachsen-Anhalt", "Thüringen"],
    "ein Land mit Küste an der Nord- oder Ostsee": ["Schleswig-Holstein", "Mecklenburg-Vorpommern", "Niedersachsen"],
}
G_OHNE = {
    "ein Bundesland ohne Grenze zu einem anderen Staat": ["Hessen", "Thüringen", "Sachsen-Anhalt", "Berlin", "Hamburg", "Bremen"],
    "ein Bundesland mit Grenze zu einem anderen Staat": sorted(BORDER),
}
LAND_QA = [
    ("Wie viele Bundesländer hat Deutschland?", "16", ["10", "12", "14"], "Seit der Wiedervereinigung 1990 sind es 16 Länder."),
    ("Welches Bundesland ist flächenmäßig das größte?", "Bayern", ["Niedersachsen", "Nordrhein-Westfalen", "Baden-Württemberg"], "Bayern hat rund 70.500 km²."),
    ("Welches Bundesland hat die meisten Einwohner?", "Nordrhein-Westfalen", ["Bayern", "Baden-Württemberg", "Niedersachsen"], "Dort leben rund 18 Millionen Menschen."),
    ("Welches Bundesland ist das kleinste?", "Bremen", ["Hamburg", "Saarland", "Berlin"], "Bremen besteht aus den Städten Bremen und Bremerhaven."),
    ("Welche Bundesländer sind Stadtstaaten?", "Berlin, Hamburg und Bremen", ["Berlin, München und Köln", "Hamburg, Kiel und Lübeck", "Bremen, Saarland und Berlin"],
     "Bei ihnen sind Stadt und Land dasselbe."),
    ("Welche Bundesländer kamen 1990 durch die Wiedervereinigung dazu?", "Brandenburg, Mecklenburg-Vorpommern, Sachsen, Sachsen-Anhalt und Thüringen",
     ["Bayern, Hessen, Sachsen, Thüringen und Saarland", "Berlin, Hamburg, Bremen, Kiel und Mainz", "Niedersachsen, Hessen, Bayern, Saarland und Brandenburg"],
     "Dazu kam der Ostteil Berlins."),
    ("Welches Bundesland hat Grenzen zu Dänemark?", "Schleswig-Holstein", ["Mecklenburg-Vorpommern", "Niedersachsen", "Hamburg"], "Es liegt ganz im Norden."),
    ("Welches Bundesland trat als letztes der Bundesrepublik vor 1990 bei?", "Das Saarland (1957)", ["Bayern (1949)", "Berlin (1990)", "Hessen (1955)"],
     "Nach einer Volksabstimmung 1955 kam das Saarland 1957 dazu."),
    ("Wer wählt den Ministerpräsidenten eines Bundeslandes?", "Der Landtag", ["Der Bundestag", "Der Bundespräsident", "Das Volk direkt"],
     "So wie der Bundestag den Bundeskanzler wählt."),
    ("Wie heißt die Regierung in Berlin, Hamburg und Bremen?", "Senat", ["Kabinett der Länder", "Bundesrat", "Magistrat des Bundes"],
     "Die Mitglieder heißen Senatorinnen und Senatoren."),
    ("Wofür sind die Bundesländer zuständig?", "Zum Beispiel für Schulen, Polizei und Kultur", ["Für die Bundeswehr", "Für die Außenpolitik", "Für den Euro"],
     "Bund und Länder teilen sich die Aufgaben."),
    ("Hat jedes Bundesland eine eigene Verfassung?", "Ja, jedes Land hat eine Landesverfassung", ["Nein, nur Bayern", "Nein, es gibt nur das Grundgesetz",
     "Nur die Stadtstaaten"], "Sie muss mit dem Grundgesetz übereinstimmen."),
    ("Wer wählt den Landtag?", "Die wahlberechtigten Bürger des Landes", ["Der Bundestag", "Der Bundesrat", "Die Bürgermeister"],
     "Das Wahlalter ist je nach Land 16 oder 18 Jahre."),
    ("Wie heißt der Leiter der Verwaltung eines Landkreises?", "Landrat oder Landrätin", ["Ministerpräsident", "Senator", "Bundesrat"],
     "Gemeinden und Städte werden von Bürgermeistern geleitet."),
    ("Welche Bundesländer heißen „Freistaat“?", "Bayern, Sachsen und Thüringen", ["Berlin, Hamburg und Bremen", "Hessen, Saarland und Bayern",
     "Sachsen, Brandenburg und Hessen"], "„Freistaat“ ist ein altes Wort für Republik."),
]
LAND_TF = [
    "die Landeshauptstadt von Nordrhein-Westfalen ist [Düsseldorf|Köln|Dortmund|Bonn]",
    "die Landeshauptstadt von Hessen ist [Wiesbaden|Frankfurt am Main|Kassel|Darmstadt]",
    "die Landeshauptstadt von Sachsen ist [Dresden|Leipzig|Chemnitz|Magdeburg]",
    "die Landeshauptstadt von Schleswig-Holstein ist [Kiel|Lübeck|Flensburg|Hamburg]",
    "die Landeshauptstadt von Niedersachsen ist [Hannover|Braunschweig|Bremen|Osnabrück]",
    "die Landeshauptstadt von Rheinland-Pfalz ist [Mainz|Koblenz|Trier|Saarbrücken]",
    "das flächenmäßig größte Bundesland ist [Bayern|Niedersachsen|Brandenburg|Nordrhein-Westfalen]",
    "die meisten Menschen leben in [Nordrhein-Westfalen|Bayern|Berlin|Baden-Württemberg]",
    "der Ministerpräsident eines Landes wird vom [Landtag|Bundestag|Bundesrat|Volk direkt] gewählt",
    "das Parlament von Berlin heißt [Abgeordnetenhaus|Landtag|Bürgerschaft|Senat]",
    "das Parlament von Hamburg heißt [Bürgerschaft|Landtag|Abgeordnetenhaus|Stadtrat]",
    ("Jedes Bundesland hat ein eigenes Parlament.", "Nur die großen Bundesländer haben ein eigenes Parlament."),
    ("Bayern, Sachsen und Thüringen nennen sich Freistaat.", "Berlin, Hamburg und Bremen nennen sich Freistaat."),
    ("Die Polizei ist meist Sache der Bundesländer.", "Für die Polizei ist allein der Bund zuständig."),
    ("Berlin ist zugleich Stadt und Bundesland.", "Berlin gehört zum Bundesland Brandenburg."),
]
KOM = [
    ("Gemeinderat", "gewählte Vertretung der Bürger in einer Gemeinde"), ("Stadtrat", "gewählte Vertretung der Bürger in einer Stadt"),
    ("Bürgermeister", "Leiter einer Gemeinde oder Stadt"), ("Landrat", "Leiter der Verwaltung eines Landkreises"), ("Kreistag", "gewählte Vertretung in einem Landkreis"),
    ("Landtag", "Parlament eines Flächenlandes"), ("Ministerpräsident", "Regierungschef in den meisten Bundesländern"), ("Senat", "Landesregierung in einem Stadtstaat"),
    ("Landesverfassung", "Verfassung eines Bundeslandes"), ("Kommunalwahl", "Wahl des Gemeinderats, Stadtrats oder Kreistags"),
]

UNITS = [
    U("bundeslaender-und-hauptstaedte", 1, "Bundesländer und Hauptstädte: Einbürgerungstest", "Länder und Hauptstädte",
      "Übungsfragen für den Einbürgerungstest zu den 16 Bundesländern: Landeshauptstädte, Stadtstaaten, Freistaaten, neue Bundesländer und Stimmen im Bundesrat.",
      "16 Länder, 16 Landeshauptstädte", "Hauptstädte wie Düsseldorf, Wiesbaden und Dresden, Stadtstaaten und Freistaaten, das größte Land und die Stimmen im Bundesrat.",
      "Die 16 Bundesländer und ihre Landeshauptstädte",
      ["Deutschland hat <b>16 Bundesländer</b>. Drei sind <b>Stadtstaaten</b>: Berlin, Hamburg und Bremen. Bayern, Sachsen und Thüringen heißen <b>Freistaat</b>.",
       "Achtung bei den <b>Landeshauptstädten</b>: Nicht immer ist die größte Stadt die Hauptstadt. In NRW ist es Düsseldorf (nicht Köln), in Hessen Wiesbaden (nicht Frankfurt).",
       "Seit 1990 gehören die <b>neuen Länder</b> Brandenburg, Mecklenburg-Vorpommern, Sachsen, Sachsen-Anhalt und Thüringen dazu. Im Test kommen drei Fragen zu Ihrem Land."],
      [("Ist Frankfurt am Main die Landeshauptstadt von Hessen?", ["Frankfurt ist die größte Stadt Hessens", "Landeshauptstadt ist aber Wiesbaden"], "Nein, das ist Wiesbaden")],
      ["Die größte Stadt mit der Landeshauptstadt verwechseln (Köln, Frankfurt, Leipzig, Nürnberg).", "Denken, Berlin gehöre zu Brandenburg; Berlin ist ein eigenes Land.",
       "Bremen mit Hamburg verwechseln: Bremen ist das kleinste Land."],
      [("Welche Fragen zum Bundesland kommen im Test?", "Drei Fragen zu dem Land, in dem man wohnt, zum Beispiel zur Landeshauptstadt, zum Wappen und zum Landesparlament."),
       ("Muss ich alle 16 Länder lernen?", "Für den Test vor allem das eigene Land. Für die allgemeinen Fragen ist ein Überblick über alle Länder hilfreich.")],
      dict(qa=LAND_QA, tf=LAND_TF, topic="die Bundesländer", w_roman=2, w_count=1),
      [(24, cap_maker), (12, big_city_trap), (10, votes_maker), (8, C.limit(zuord([x[:2] for x in FLAECHEN], "Welche Zuordnung von Land und Landeshauptstadt ist richtig?", "Welche Zuordnung von Land und Landeshauptstadt ist FALSCH?"), 150)), (10, C.pairs(C.px(WAPPEN), "Was zeigt das Wappen von %s?", "Zu welchem Bundesland gehört dieses Wappen: %s?"))]
      + C.grp(G_ART, 16, 10) + C.grp(G_HS, 14, 8)),
    U("lage-staedte-und-nachbarlaender", 2, "Lage, Städte und Nachbarländer: Einbürgerungstest", "Lage und Nachbarländer",
      "Übungsfragen für den Einbürgerungstest zur Lage der Bundesländer: Städte, Nachbarländer, Küsten und Grenzen Deutschlands.",
      "Neun Nachbarn, zwei Meere, 16 Länder", "Welche Stadt liegt wo, welches Land grenzt an welchen Staat, Länder mit Küste und Länder ohne Auslandsgrenze.",
      "Lage der Bundesländer, wichtige Städte und Nachbarländer Deutschlands",
      ["Deutschland hat <b>neun Nachbarländer</b>: Dänemark, Polen, Tschechien, Österreich, Schweiz, Frankreich, Luxemburg, Belgien und Niederlande.",
       "Im Norden liegen <b>Nordsee</b> und <b>Ostsee</b>. Küste haben Schleswig-Holstein, Niedersachsen und Mecklenburg-Vorpommern (dazu Bremen mit Bremerhaven).",
       "Große Städte liegen in bestimmten Ländern, zum Beispiel Köln in NRW, Leipzig in Sachsen und Nürnberg in Bayern."],
      [("An welche Länder grenzt das Saarland?", ["Das Saarland liegt im Südwesten", "Es grenzt an Frankreich und Luxemburg"], "Frankreich und Luxemburg")],
      ["Denken, Bayern grenze an Frankreich; das tun Baden-Württemberg, Rheinland-Pfalz und das Saarland.", "Halle (Sachsen-Anhalt) mit Hamburg oder Hannover verwechseln.",
       "Frankfurt am Main (Hessen) mit Frankfurt (Oder) in Brandenburg verwechseln."],
      [("Warum gibt es zwei Städte namens Frankfurt?", "Frankfurt am Main liegt in Hessen, Frankfurt (Oder) in Brandenburg an der Grenze zu Polen."),
       ("Welche Länder haben keine Grenze zum Ausland?", "Hessen, Thüringen, Sachsen-Anhalt und die Stadtstaaten Berlin, Hamburg und Bremen.")],
      dict(qa=LAND_QA, tf=LAND_TF, topic="die Bundesländer", w_roman=2, w_count=1, w_qa=10),
      [(30, city_maker), (24, border_maker), (8, cap_maker)] + C.grp(G_ART, 12, 8) + C.grp(G_OHNE, 10, 6)),
    U("landesparlamente-und-kommunen", 3, "Landesparlamente, Landesregierungen und Kommunen: Einbürgerungstest", "Landesparlamente und Kommunen",
      "Übungsfragen für den Einbürgerungstest zu Landtagen, Bürgerschaften und Abgeordnetenhaus, Ministerpräsidenten und Senaten, Aufgaben der Länder und der Kommunen.",
      "Landtag wählt Ministerpräsident", "Landtag, Abgeordnetenhaus und Bürgerschaft, Ministerpräsident und Senat, Landesverfassung, Gemeinderat, Bürgermeister und Landrat.",
      "Landesparlamente, Landesregierungen, Gemeinden und Landkreise",
      ["Jedes Land hat ein <b>Parlament</b>: meist den <b>Landtag</b>, in Berlin das <b>Abgeordnetenhaus</b>, in Hamburg und Bremen die <b>Bürgerschaft</b>.",
       "Das Parlament wählt den Regierungschef: meist den <b>Ministerpräsidenten</b>, in Berlin den Regierenden Bürgermeister, in Hamburg den Ersten Bürgermeister.",
       "In den <b>Kommunen</b> gibt es Gemeinderat oder Stadtrat und Bürgermeister, im Landkreis Kreistag und Landrat. Kommunen kümmern sich zum Beispiel um Kitas und Müllabfuhr."],
      [("Wie heißt das Landesparlament von Bremen?", ["Berlin hat das Abgeordnetenhaus", "Hamburg und Bremen haben eine Bürgerschaft"], "Bürgerschaft")],
      ["Denken, der Ministerpräsident werde direkt gewählt; ihn wählt der Landtag.", "Bundesrat und Landtag verwechseln.",
       "Denken, in den Stadtstaaten gebe es einen Ministerpräsidenten; dort heißen die Ämter anders."],
      [("Ab welchem Alter darf man bei Landtagswahlen wählen?", "Das bestimmt jedes Land selbst. In einigen Ländern ab 16, in anderen ab 18."),
       ("Was macht der Bürgermeister?", "Er oder sie leitet die Verwaltung der Gemeinde oder Stadt und wird meist direkt von den Bürgern gewählt.")],
      dict(qa=LAND_QA, tf=LAND_TF, topic="Länder und Kommunen", w_roman=2, w_count=1, w_qa=14),
      [(30, parl_maker), C.pr(KOM, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 18), (8, votes_maker), (14, zuord([(x[0], x[3]) for x in LAND], "Welche Zuordnung von Land und Regierungschef ist richtig?"))] + C.grp(G_ART, 10, 6) + C.grp(G_PARL, 12, 6) + C.grp(G_EB, 16, 10)),
]
