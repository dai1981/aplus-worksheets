# -*- coding: utf-8 -*-
"""Lesen B1 Teil 4: Meinungen in Leserbriefen / Kommentaren. Each argument: (sentence in the comment, short paraphrase)."""
from de_b1_c import mc, near, FN, MN, CITY, text

DAT = {'ein Handyverbot an Schulen': 'einem Handyverbot an Schulen', 'die Arbeit im Homeoffice': 'der Arbeit im Homeoffice', 'ein Tempolimit auf der Autobahn': 'einem Tempolimit auf der Autobahn', 'Einkaufen im Internet': 'dem Einkaufen im Internet', 'Schuluniformen': 'Schuluniformen', 'die Vier-Tage-Woche': 'der Vier-Tage-Woche', 'eine autofreie Innenstadt': 'einer autofreien Innenstadt', 'soziale Medien für Kinder unter 14 Jahren': 'sozialen Medien für Kinder unter 14 Jahren', 'offene Geschäfte am Sonntag': 'offenen Geschäften am Sonntag', 'ein kostenloser Nahverkehr': 'einem kostenlosen Nahverkehr', 'ein Veggie-Tag in der Kantine': 'einem Veggie-Tag in der Kantine', 'Hunde in Mietwohnungen': 'Hunden in Mietwohnungen'}
TOPICS0 = [
    ("ein Handyverbot an Schulen", "Sollen Handys an Schulen verboten werden?", [
        ("Ohne Handy können sich die Schüler im Unterricht viel besser konzentrieren.", "Die Schüler können sich besser konzentrieren."),
        ("In den Pausen sollen die Kinder miteinander reden und spielen, nicht auf den Bildschirm schauen.", "Die Kinder sprechen in den Pausen mehr miteinander."),
        ("Mit einem Verbot gibt es weniger Streit und Mobbing in Chatgruppen während der Schulzeit.", "Es gibt weniger Mobbing in der Schulzeit."),
        ("Viele Kinder schlafen schlecht, weil sie zu viel Zeit am Handy verbringen; die Schule kann hier ein Zeichen setzen.", "Die Schule kann ein Zeichen gegen zu viel Handyzeit setzen."),
        ("Wenn das Handy in der Tasche bleibt, schreibt auch niemand in der Klassenarbeit ab.", "Niemand kann bei Tests mit dem Handy abschreiben."),
    ], [
        ("Mein Sohn muss mich nach der Schule anrufen können, zum Beispiel wenn der Bus nicht kommt.", "Kinder müssen ihre Eltern erreichen können."),
        ("Die Schüler sollen lernen, vernünftig mit dem Handy umzugehen – ein Verbot lernt man nicht.", "Kinder sollen den richtigen Umgang mit dem Handy lernen."),
        ("Im Unterricht kann man mit dem Handy schnell etwas im Internet nachschlagen.", "Das Handy hilft beim Lernen im Unterricht."),
        ("Ein Verbot kann man kaum kontrollieren, die Lehrer haben dafür keine Zeit.", "Die Lehrer können ein Verbot nicht kontrollieren."),
        ("Für viele Jugendliche ist das Handy auch ein Wörterbuch und ein Kalender.", "Das Handy ist auch ein nützliches Werkzeug."),
    ]),
    ("die Arbeit im Homeoffice", "Ist Homeoffice besser als die Arbeit im Büro?", [
        ("Ich spare jeden Tag zwei Stunden, weil ich nicht mehr mit dem Zug fahren muss.", "Man spart viel Zeit für den Arbeitsweg."),
        ("Zu Hause kann ich ruhiger arbeiten als im lauten Großraumbüro.", "Zu Hause ist es ruhiger."),
        ("Ich kann meine Kinder von der Schule abholen und danach weiterarbeiten.", "Familie und Arbeit passen besser zusammen."),
        ("Weniger Pendler bedeutet weniger Verkehr und weniger Abgase.", "Es ist gut für die Umwelt."),
        ("Ich kann meine Pausen selbst planen und bin deshalb produktiver.", "Man kann die Arbeitszeit freier einteilen."),
    ], [
        ("Mir fehlen die Kolleginnen und Kollegen und die Gespräche in der Kaffeeküche.", "Man hat weniger Kontakt zu Kollegen."),
        ("Zu Hause höre ich nie richtig auf zu arbeiten, auch am Abend nicht.", "Arbeit und Freizeit sind nicht mehr getrennt."),
        ("In meiner kleinen Wohnung habe ich keinen richtigen Schreibtisch.", "Zu Hause fehlt ein guter Arbeitsplatz."),
        ("Wenn die Kinder zu Hause sind, kann ich mich überhaupt nicht konzentrieren.", "Zu Hause gibt es zu viele Störungen."),
        ("Neue Mitarbeiter lernen im Homeoffice viel langsamer, weil niemand neben ihnen sitzt.", "Neue Kollegen lernen langsamer."),
    ]),
    ("ein Tempolimit auf der Autobahn", "Brauchen wir ein Tempolimit von 130 km/h auf der Autobahn?", [
        ("Mit einem Tempolimit gibt es weniger schwere Unfälle.", "Es gibt weniger schwere Unfälle."),
        ("Wer langsamer fährt, braucht weniger Benzin und schützt das Klima.", "Es ist besser für das Klima."),
        ("Fast alle anderen Länder in Europa haben schon ein Tempolimit.", "Andere Länder haben das auch."),
        ("Wenn alle ähnlich schnell fahren, fließt der Verkehr ruhiger und es gibt weniger Stau.", "Der Verkehr wird ruhiger."),
        ("Ich fühle mich auf der Autobahn oft gestresst, wenn andere sehr schnell von hinten kommen.", "Das Fahren wird weniger stressig."),
    ], [
        ("Auf leeren Autobahnen in der Nacht ist schnelles Fahren kein Problem.", "Auf leeren Straßen ist schnelles Fahren sicher."),
        ("Ich muss beruflich viel fahren und brauche jede Minute.", "Viele Menschen brauchen beruflich Zeit."),
        ("Die meisten Unfälle passieren gar nicht auf der Autobahn, sondern auf Landstraßen.", "Die Autobahn ist nicht das Hauptproblem."),
        ("Jeder Fahrer sollte selbst entscheiden, wie schnell er fährt.", "Jeder soll selbst entscheiden."),
        ("Moderne Autos sind so sicher, dass man auch schneller fahren kann.", "Moderne Autos sind sicher genug."),
    ]),
    ("Einkaufen im Internet", "Sollte man mehr im Internet einkaufen?", [
        ("Online kann ich in Ruhe Preise vergleichen und spare oft Geld.", "Man kann Preise leicht vergleichen."),
        ("Ich kann rund um die Uhr bestellen, auch nachts nach der Arbeit.", "Man kann jederzeit einkaufen."),
        ("Für meine Mutter, die nicht mehr gut laufen kann, ist die Lieferung nach Hause ideal.", "Die Lieferung hilft Menschen, die nicht gut gehen können."),
        ("Im Internet finde ich auch seltene Dinge, die es in unserer kleinen Stadt nicht gibt.", "Im Internet gibt es eine größere Auswahl."),
        ("Ich habe keine Lust auf volle Geschäfte und lange Schlangen an der Kasse.", "Man vermeidet volle Geschäfte."),
    ], [
        ("Wenn alle online kaufen, müssen die kleinen Geschäfte in der Innenstadt schließen.", "Kleine Geschäfte gehen kaputt."),
        ("Kleidung möchte ich vorher anprobieren, sonst muss ich alles zurückschicken.", "Man kann die Sachen nicht anprobieren."),
        ("Die vielen Pakete und Lieferwagen sind schlecht für die Umwelt.", "Die vielen Pakete schaden der Umwelt."),
        ("Im Geschäft bekomme ich eine persönliche Beratung.", "Im Geschäft gibt es eine gute Beratung."),
        ("Ich habe Angst, dass jemand meine Bankdaten im Internet stiehlt.", "Die Daten sind im Internet nicht sicher."),
    ]),
    ("Schuluniformen", "Sollen Schüler eine Schuluniform tragen?", [
        ("Mit Uniform sieht man nicht, welche Familie viel Geld hat.", "Unterschiede zwischen Arm und Reich sieht man nicht."),
        ("Morgens müssen die Kinder nicht lange überlegen, was sie anziehen.", "Man spart morgens Zeit."),
        ("Eine Uniform stärkt das Gefühl, zu einer Schule zu gehören.", "Die Schüler fühlen sich als Gruppe."),
        ("Es gibt weniger Streit über teure Markenkleidung.", "Es gibt weniger Druck durch Markenkleidung."),
        ("Bei Ausflügen erkennt man die Kinder der Klasse sofort.", "Man erkennt die Kinder bei Ausflügen leicht."),
    ], [
        ("Kinder sollen selbst zeigen dürfen, wer sie sind und was ihnen gefällt.", "Kinder sollen ihren eigenen Stil zeigen."),
        ("Eine Uniform kostet viel Geld, das viele Familien nicht haben.", "Uniformen sind teuer."),
        ("Die Stoffe sind oft unbequem, besonders im Sommer.", "Uniformen sind unbequem."),
        ("Mobbing hört durch eine Uniform nicht auf, es hat andere Gründe.", "Uniformen lösen das Problem Mobbing nicht."),
        ("Kinder wachsen schnell, und dann braucht man jedes Jahr eine neue Uniform.", "Man muss oft neue Uniformen kaufen."),
    ]),
    ("die Vier-Tage-Woche", "Sollen alle nur noch vier Tage pro Woche arbeiten?", [
        ("Mit drei freien Tagen hätte ich mehr Zeit für meine Familie.", "Man hat mehr Zeit für die Familie."),
        ("Ausgeruhte Mitarbeiter machen weniger Fehler und sind seltener krank.", "Die Mitarbeiter sind gesünder."),
        ("Firmen finden leichter neue Leute, wenn sie eine Vier-Tage-Woche anbieten.", "Firmen finden leichter Personal."),
        ("Wenn weniger Menschen pendeln, gibt es weniger Stau.", "Es gibt weniger Verkehr."),
        ("In Ländern, die das getestet haben, war die Arbeit genauso gut gemacht.", "Tests in anderen Ländern waren erfolgreich."),
    ], [
        ("In der Pflege und im Krankenhaus geht das nicht, da müssen jeden Tag Leute da sein.", "In manchen Berufen ist das unmöglich."),
        ("Wenn ich an vier Tagen die gleiche Arbeit schaffen muss, werden die Tage sehr lang und anstrengend.", "Die Arbeitstage werden zu lang."),
        ("Viele kleine Firmen können sich das nicht leisten.", "Kleine Firmen können das nicht bezahlen."),
        ("Ich befürchte, dass mein Lohn dann sinkt.", "Man verdient vielleicht weniger."),
        ("Die Kunden erwarten, dass wir von Montag bis Freitag erreichbar sind.", "Die Kunden wollen fünf Tage Service."),
    ]),
    ("eine autofreie Innenstadt", "Sollen in der Innenstadt keine Autos mehr fahren?", [
        ("Ohne Autos ist die Luft in der Stadt viel sauberer.", "Die Luft wird sauberer."),
        ("Kinder können dann sicher auf den Straßen spielen und Rad fahren.", "Es ist sicherer für Kinder."),
        ("Statt Parkplätzen hätten wir Platz für Bäume, Bänke und Cafés.", "Es gibt mehr Platz für Grün und Cafés."),
        ("Es wäre endlich ruhiger, und ich könnte nachts mit offenem Fenster schlafen.", "Es wird ruhiger in der Stadt."),
        ("Mit guten Bussen und Bahnen braucht man in der Innenstadt kein Auto.", "Busse und Bahnen reichen aus."),
    ], [
        ("Für ältere Menschen ist es schwer, ohne Auto mit schweren Einkäufen nach Hause zu kommen.", "Ältere Menschen haben Probleme mit dem Transport."),
        ("Die Geschäfte verlieren Kunden, die mit dem Auto aus den Dörfern kommen.", "Geschäfte verlieren Kunden aus dem Umland."),
        ("Die Busse bei uns fahren abends nur jede Stunde.", "Der Nahverkehr ist nicht gut genug."),
        ("Handwerker und Lieferdienste müssen ja trotzdem in die Stadt fahren.", "Handwerker brauchen ihr Auto trotzdem."),
        ("Ich wohne in der Innenstadt und brauche mein Auto für die Arbeit.", "Manche Bewohner brauchen ihr Auto."),
    ]),
    ("soziale Medien für Kinder unter 14 Jahren", "Sollen Kinder unter 14 soziale Medien benutzen dürfen?", [
        ("So bleiben die Kinder mit ihren Freunden in Kontakt, auch in den Ferien.", "Kinder bleiben mit Freunden in Kontakt."),
        ("Kinder können dort kreativ sein, zum Beispiel eigene Videos machen.", "Kinder können kreativ sein."),
        ("Wenn alle in der Klasse dabei sind, fühlt sich ein Kind ohne Zugang ausgeschlossen.", "Kinder ohne Zugang fühlen sich ausgeschlossen."),
        ("Mit Eltern an der Seite lernen die Kinder früh, die Medien richtig zu benutzen.", "Mit Begleitung lernen Kinder den richtigen Umgang."),
        ("Es gibt dort auch viele gute Erklärvideos für die Schule.", "Es gibt nützliche Lernvideos."),
    ], [
        ("Kinder verstehen noch nicht, wie gefährlich es ist, private Fotos zu teilen.", "Kinder verstehen die Gefahren noch nicht."),
        ("Viele Kinder sitzen dann stundenlang vor dem Bildschirm und bewegen sich zu wenig.", "Kinder bewegen sich zu wenig."),
        ("In sozialen Medien gibt es viel Mobbing, und Eltern merken es oft zu spät.", "Es gibt viel Mobbing."),
        ("Die Werbung dort ist für Kinder kaum zu erkennen.", "Kinder erkennen die Werbung nicht."),
        ("Die Bilder von perfekten Menschen machen junge Mädchen und Jungen unsicher.", "Die perfekten Bilder machen Kinder unsicher."),
    ]),
    ("offene Geschäfte am Sonntag", "Sollen Geschäfte auch am Sonntag öffnen?", [
        ("Ich arbeite die ganze Woche und habe nur am Sonntag Zeit zum Einkaufen.", "Berufstätige haben mehr Zeit zum Einkaufen."),
        ("Touristen wollen auch am Sonntag einkaufen, das ist gut für die Stadt.", "Es ist gut für den Tourismus."),
        ("Viele Studenten würden gern am Sonntag ein bisschen Geld verdienen.", "Manche möchten am Sonntag arbeiten."),
        ("Die Geschäfte in der Stadt können so besser gegen das Internet bestehen.", "Die Geschäfte können mit dem Internet konkurrieren."),
        ("Ein Einkaufsbummel mit der Familie am Sonntag macht doch Spaß.", "Einkaufen mit der Familie macht Spaß."),
    ], [
        ("Der Sonntag ist für die Familie da, auch für die Verkäuferinnen und Verkäufer.", "Auch Verkäufer brauchen einen freien Familientag."),
        ("Sechs Tage zum Einkaufen sind wirklich genug.", "Sechs Tage reichen."),
        ("Die kleinen Läden haben nicht genug Personal für sieben Tage.", "Kleine Läden haben zu wenig Personal."),
        ("Ein ruhiger Tag pro Woche ist wichtig für alle.", "Alle brauchen einen ruhigen Tag."),
        ("Die Leute kaufen am Sonntag nicht mehr, sie verteilen ihre Einkäufe nur anders.", "Die Geschäfte verkaufen insgesamt nicht mehr."),
    ]),
    ("ein kostenloser Nahverkehr", "Sollen Busse und Bahnen in der Stadt kostenlos sein?", [
        ("Dann lassen viele Leute ihr Auto stehen.", "Weniger Menschen fahren Auto."),
        ("Für Familien mit wenig Geld wäre das eine große Hilfe.", "Es hilft Familien mit wenig Geld."),
        ("Man spart sich Fahrkartenautomaten und Kontrollen.", "Automaten und Kontrollen sind nicht mehr nötig."),
        ("Die Luft in der Stadt würde besser werden.", "Die Luft wird besser."),
        ("Auch ältere Menschen kämen leichter zum Arzt oder zum Markt.", "Ältere Menschen sind mobiler."),
    ], [
        ("Irgendjemand muss das bezahlen – am Ende sind es die Steuerzahler.", "Am Ende zahlen alle mit ihren Steuern."),
        ("Die Busse sind jetzt schon zu voll, kostenlos würden sie noch voller.", "Die Busse werden zu voll."),
        ("Statt kostenloser Fahrten brauchen wir zuerst mehr und pünktlichere Busse.", "Wichtiger sind mehr und pünktlichere Busse."),
        ("Was nichts kostet, ist den Leuten auch nichts wert.", "Kostenlose Angebote schätzt man nicht."),
        ("Auf dem Land nützt das nichts, da fährt der Bus nur zweimal am Tag.", "Auf dem Land hilft es kaum."),
    ]),
    ("ein Veggie-Tag in der Kantine", "Soll es in der Kantine einmal pro Woche nur vegetarisches Essen geben?", [
        ("Zu viel Fleisch ist ungesund, ein Tag ohne Fleisch tut allen gut.", "Weniger Fleisch ist gesünder."),
        ("Für das Klima ist es besser, weniger Fleisch zu essen.", "Es schützt das Klima."),
        ("Vielleicht entdecken viele Kollegen so neue leckere Gerichte.", "Man lernt neue Gerichte kennen."),
        ("Die Kantine kann so Geld sparen, weil Gemüse oft billiger ist.", "Die Kantine spart Geld."),
        ("Für die Kollegen, die kein Fleisch essen, gibt es dann endlich mehr Auswahl.", "Vegetarier haben mehr Auswahl."),
    ], [
        ("Ich möchte selbst entscheiden, was ich esse.", "Jeder soll selbst entscheiden."),
        ("Nach schwerer Arbeit brauche ich ein richtiges Stück Fleisch.", "Wer schwer arbeitet, braucht Fleisch."),
        ("Dann gehen viele Kollegen an diesem Tag einfach zur Imbissbude.", "Viele essen dann woanders."),
        ("Es wäre besser, jeden Tag ein gutes vegetarisches Gericht anzubieten, als es zu befehlen.", "Ein Angebot ist besser als eine Pflicht."),
        ("Meine Kinder essen schon zu Hause kaum Gemüse – das ändert ein Tag in der Kantine nicht.", "Ein Tag ändert die Gewohnheiten nicht."),
    ]),
    ("Hunde in Mietwohnungen", "Sollen Hunde in allen Mietwohnungen erlaubt sein?", [
        ("Für viele alte Menschen ist ein Hund der beste Freund.", "Hunde sind wichtig für einsame Menschen."),
        ("Mit einem Hund geht man jeden Tag spazieren und bleibt gesund.", "Hunde halten ihre Besitzer gesund."),
        ("Wer Miete zahlt, sollte selbst entscheiden, ob er ein Tier hat.", "Mieter sollen selbst entscheiden."),
        ("Kinder lernen mit einem Hund, Verantwortung zu übernehmen.", "Kinder lernen Verantwortung."),
        ("Ein gut erzogener Hund stört niemanden.", "Gut erzogene Hunde stören nicht."),
    ], [
        ("Wenn der Hund den ganzen Tag allein ist, bellt er, und die Nachbarn können nicht schlafen.", "Hunde können laut sein."),
        ("Manche Menschen haben Angst vor Hunden, zum Beispiel im engen Treppenhaus.", "Manche Nachbarn haben Angst."),
        ("Hunde können den Boden und die Türen kaputt machen.", "Hunde können die Wohnung beschädigen."),
        ("In einer kleinen Stadtwohnung hat ein großer Hund einfach zu wenig Platz.", "Kleine Wohnungen sind zu eng für Hunde."),
        ("Viele Menschen sind allergisch gegen Tierhaare.", "Manche Menschen haben Allergien."),
    ]),
]

TOPICS = [t + (DAT[t[0]],) for t in TOPICS0]
LEAD_PRO = ["Ich finde das eine sehr gute Idee.", "Ich bin klar dafür.", "Endlich denkt jemand darüber nach!", "Das kann ich nur unterstützen.", "Für mich ist die Sache klar: Ja!"]
LEAD_CON = ["Davon halte ich gar nichts.", "Ich bin dagegen.", "Das ist für mich keine gute Idee.", "Ich sehe das sehr kritisch.", "Für mich ist die Antwort klar: Nein!"]
LEAD_MIX = ["Ich sehe Vor- und Nachteile.", "Ich bin hin- und hergerissen.", "So einfach ist das nicht."]
LEAD_UND = ["Ich weiß wirklich noch nicht, was ich davon halten soll.", "Darüber muss ich noch nachdenken, bevor ich mich entscheide."]
STANCE = {"pro": "{E} ist dafür.", "con": "{E} ist dagegen.", "mix": "{E} sieht Vor- und Nachteile.", "und": "{E} ist noch unentschieden."}


def _name(R):
    g = R.choice("fm")
    return (R.choice(FN if g == "f" else MN), R.randint(19, 72), R.choice(CITY), g)


def comment(R, T, stance, lv):
    pro, con = list(T[2]), list(T[3])
    R.shuffle(pro)
    R.shuffle(con)
    implicit = R.random() < lv * 0.8
    if stance == "pro":
        args = pro[:2]
        s = ("" if implicit else R.choice(LEAD_PRO) + " ") + args[0][0] + " Außerdem: " + args[1][0]
        if lv > 0.5 and R.random() < 0.5:
            s += " Natürlich gibt es auch Kritik, zum Beispiel: „" + con[0][0] + "“ Aber das ist für mich nicht so wichtig."
            args = args + [("", "")]
    elif stance == "con":
        args = con[:2]
        s = ("" if implicit else R.choice(LEAD_CON) + " ") + args[0][0] + " Außerdem: " + args[1][0]
        if lv > 0.5 and R.random() < 0.5:
            s += " Klar, manche sagen: „" + pro[0][0] + "“ Das überzeugt mich aber nicht."
            args = args + [("", "")]
    elif stance == "mix":
        args = [pro[0], con[0]]
        s = R.choice(LEAD_MIX) + " Einerseits gilt: " + pro[0][0] + " Andererseits: " + con[0][0]
    else:
        args = [pro[0], con[0]]
        s = R.choice(LEAD_UND) + " Manche sagen: " + pro[0][0] + " Andere meinen: " + con[0][0]
    return s, [a for a in args if a[0]]


def stance_maker(R, lv):
    T = R.choice(TOPICS)
    st = R.choice(["pro", "con", "pro", "con", "mix", "und"])
    s, _ = comment(R, T, st, lv)
    n, age, city, g = _name(R)
    q = ("Thema: <b>%s</b>%s Was meint %s zu %s?" % (T[1], text("<b>%s, %d, aus %s:</b> %s" % (n, age, city, s)), n, T[4])).replace(" zu dem ", " zum ").replace(" zu der ", " zur ")
    E = "Sie" if g == "f" else "Er"
    e = {"pro": "%s ist klar dafür. Gegenargumente sind für %s nicht so wichtig.", "con": "%s ist klar dagegen. Die Argumente dafür überzeugen %s nicht.",
         "mix": "%s nennt einen Vorteil und einen Nachteil und entscheidet sich nicht.", "und": "%s sagt, dass %s sich noch nicht entschieden hat."}[st]
    e = e % ((n, "sie" if g == "f" else "ihn") if st in ("pro", "con") else (n,) if st == "mix" else (n, E.lower()))
    opts = [v.format(E=E) for v in STANCE.values()]
    good = STANCE[st].format(E=E)
    return mc(q, good, [x for x in opts if x != good], e)


def argument_maker(R, lv):
    T = R.choice(TOPICS)
    st = R.choice(["pro", "con"])
    s, args = comment(R, T, st, lv)
    n, age, city, g = _name(R)
    a = R.choice(args[:2])
    side = T[2] if st == "pro" else T[3]
    other = T[3] if st == "pro" else T[2]
    used = {x[1] for x in args}
    # wrong choices: arguments of the same side that are not in the comment, and arguments of the other side not in the comment
    pool = [x[1] for x in side if x[1] not in used] + [x[1] for x in other if x[1] not in used and x[0][:20] not in s]
    q = "Thema: <b>%s</b>%s Welches Argument nennt %s?" % (T[1], text("<b>%s, %d, aus %s:</b> %s" % (n, age, city, s)), n)
    return mc(q, a[1], near(R, a[1], pool), "%s schreibt: „%s“" % (n, a[0]))


def who_maker(R, lv):
    T = R.choice(TOPICS)
    k = R.choice(["pro", "con"])
    none = R.random() < 0.15
    others = ["con", "mix", "und"] if k == "pro" else ["pro", "mix", "und"]
    stances = ([k] if not none else []) + R.sample(others, 3 if none else 2)
    R.shuffle(stances)
    names = []
    while len(names) < 3:
        x = _name(R)
        if x[0] not in [y[0] for y in names]:
            names.append(x)
    body = ""
    for (n, age, city, g), st in zip(names, stances):
        s, _ = comment(R, T, st, lv * 0.6)
        body += "<p><b>%s, %d, aus %s:</b> %s</p>" % (n, age, city, s)
    q = "Thema: <b>%s</b>%s Wer ist %s?" % (T[1], text(body), "dafür" if k == "pro" else "dagegen")
    if none:
        return mc(q, "niemand", [x[0] for x in names], "Keine der drei Personen ist klar %s." % ("dafür" if k == "pro" else "dagegen"))
    i = stances.index(k)
    return mc(q, names[i][0], [x[0] for j, x in enumerate(names) if j != i] + ["niemand"], "%s ist %s." % (names[i][0], "dafür" if k == "pro" else "dagegen"))


MAKERS = dict(stance=stance_maker, argument=argument_maker, who=who_maker)
