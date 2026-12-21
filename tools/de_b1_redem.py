# -*- coding: utf-8 -*-
"""Redemittel for writing and speaking (DTZ / Goethe B1): which sentence fits the situation,
the register, the letter, the discussion and the presentation."""
from de_b1_c import mc, person, FN, MN

# function -> correct sentences
FUN = {
    "einladen": ["Hast du Lust, am Samstag zu mir zu kommen?", "Ich möchte dich herzlich zu meiner Feier einladen.", "Komm doch am Freitag zum Abendessen vorbei!",
                 "Wollen wir am Wochenende zusammen grillen?", "Ich würde mich freuen, wenn du zu meiner Party kommst."],
    "zusagen": ["Vielen Dank für die Einladung, ich komme gern.", "Super, da bin ich dabei!", "Ich freue mich schon auf den Abend und komme sehr gern.",
                "Klar, am Samstag habe ich Zeit. Ich komme!", "Danke, das passt mir gut. Ich bin pünktlich da."],
    "absagen": ["Leider kann ich am Samstag nicht kommen.", "Es tut mir leid, aber an dem Tag habe ich schon etwas vor.", "Schade, da habe ich leider keine Zeit.",
                "Ich muss dir leider absagen, weil ich arbeiten muss.", "Vielen Dank für die Einladung, aber ich kann leider nicht."],
    "entschuldigen": ["Entschuldigen Sie bitte die Verspätung.", "Es tut mir sehr leid, dass ich den Termin vergessen habe.", "Bitte entschuldige, dass ich mich so spät melde.",
                      "Das war mein Fehler. Es tut mir leid.", "Ich möchte mich für das Missverständnis entschuldigen."],
    "bitten": ["Könnten Sie mir bitte helfen?", "Wäre es möglich, dass Sie mir die Unterlagen schicken?", "Kannst du mir bitte kurz dein Fahrrad leihen?",
               "Ich hätte eine Bitte: Könnten Sie das Fenster schließen?", "Würden Sie mir bitte den Weg zum Bahnhof erklären?"],
    "beschweren": ["Ich möchte mich über den Lärm beschweren.", "Leider bin ich mit dem Service überhaupt nicht zufrieden.", "Das Gerät funktioniert nicht, das ärgert mich sehr.",
                   "So geht das nicht weiter. Ich erwarte eine Lösung.", "Ich bin enttäuscht, weil die Lieferung schon zwei Wochen zu spät ist."],
    "verschieben": ["Können wir den Termin auf nächste Woche verschieben?", "Leider passt mir der Termin nicht. Geht es auch am Donnerstag?", "Wäre ein anderer Termin möglich?",
                    "Ich muss unser Treffen leider auf einen anderen Tag legen.", "Könnten wir uns statt um 10 Uhr erst um 14 Uhr treffen?"],
    "vorschlagen": ["Wie wäre es, wenn wir zusammen ins Kino gehen?", "Ich schlage vor, dass wir uns um 8 Uhr am Bahnhof treffen.", "Wir könnten doch am Sonntag wandern gehen.",
                    "Was hältst du davon, einen Kuchen zu backen?", "Lass uns doch zuerst die Einladungen schreiben."],
    "zustimmen": ["Da hast du völlig recht.", "Das finde ich auch.", "Genau, das sehe ich genauso.", "Das ist eine gute Idee, da stimme ich dir zu.", "Einverstanden, so machen wir es."],
    "widersprechen": ["Das sehe ich anders.", "Da bin ich nicht deiner Meinung.", "Ich glaube nicht, dass das eine gute Idee ist.", "Das stimmt so nicht ganz.",
                      "Da muss ich dir leider widersprechen."],
    "meinung": ["Meiner Meinung nach ist das zu teuer.", "Ich finde, dass Kinder mehr Sport machen sollten.", "Ich bin der Ansicht, dass man das Rad nehmen sollte.",
                "Aus meiner Sicht ist das der beste Weg.", "Ich denke, dass wir mehr Zeit brauchen."],
    "nachfragen": ["Entschuldigung, das habe ich nicht verstanden. Können Sie das wiederholen?", "Was meinen Sie genau damit?", "Wie bitte? Könnten Sie etwas langsamer sprechen?",
                   "Habe ich richtig verstanden, dass der Kurs am Montag beginnt?", "Können Sie mir das noch einmal erklären?"],
    "danken": ["Vielen Dank für Ihre Hilfe.", "Herzlichen Dank, das ist sehr nett von dir!", "Ich möchte mich für das schöne Geschenk bedanken.",
               "Danke, dass du mir beim Umzug geholfen hast.", "Das war wirklich sehr freundlich von Ihnen, danke!"],
    "gratulieren": ["Herzlichen Glückwunsch zum Geburtstag!", "Ich gratuliere dir zur bestandenen Prüfung!", "Alles Gute zur Hochzeit!", "Glückwunsch zur neuen Stelle!",
                    "Ich wünsche dir alles Gute zum neuen Lebensjahr!"],
    "information": ["Ich hätte gern einige Informationen über den Kurs.", "Können Sie mir sagen, wann der Kurs beginnt?", "Ich möchte wissen, wie viel die Anmeldung kostet.",
                    "Gibt es noch freie Plätze im Abendkurs?", "Ich interessiere mich für Ihr Angebot und habe einige Fragen."],
}
FUN_DE = dict(einladen="Sie laden jemanden ein", zusagen="Sie nehmen eine Einladung an", absagen="Sie sagen eine Einladung ab", entschuldigen="Sie entschuldigen sich",
              bitten="Sie bitten jemanden um etwas", beschweren="Sie beschweren sich", verschieben="Sie möchten einen Termin verschieben",
              vorschlagen="Sie machen einen Vorschlag", zustimmen="Sie sind derselben Meinung", widersprechen="Sie sind anderer Meinung",
              meinung="Sie sagen Ihre Meinung", nachfragen="Sie haben etwas nicht verstanden", danken="Sie bedanken sich", gratulieren="Sie gratulieren",
              information="Sie möchten Informationen")
SITU = [  # (situation, fitting sentences, function)
    ("Sie feiern Ihren Geburtstag und möchten eine Freundin einladen.", ["Ich möchte dich herzlich zu meiner Feier einladen.", "Ich würde mich freuen, wenn du zu meiner Party kommst."], "einladen"),
    ("Sie möchten einen Freund zum Grillen einladen.", ["Wollen wir am Wochenende zusammen grillen?"], "einladen"),
    ("Ihr Freund lädt Sie zu seiner Party ein. Sie haben Zeit.", ["Vielen Dank für die Einladung, ich komme gern.", "Super, da bin ich dabei!", "Klar, am Samstag habe ich Zeit. Ich komme!"], "zusagen"),
    ("Ihre Freundin lädt Sie zum Grillfest ein, aber Sie müssen arbeiten.", ["Ich muss dir leider absagen, weil ich arbeiten muss.", "Leider kann ich am Samstag nicht kommen."], "absagen"),
    ("Ein Kollege lädt Sie ein. Sie haben schon einen anderen Termin.", ["Es tut mir leid, aber an dem Tag habe ich schon etwas vor.", "Schade, da habe ich leider keine Zeit."], "absagen"),
    ("Sie kommen 20 Minuten zu spät zum Kurs.", ["Entschuldigen Sie bitte die Verspätung."], "entschuldigen"),
    ("Sie haben einen Termin beim Arzt vergessen.", ["Es tut mir sehr leid, dass ich den Termin vergessen habe."], "entschuldigen"),
    ("Sie haben die Nachricht eines Freundes sehr spät beantwortet.", ["Bitte entschuldige, dass ich mich so spät melde."], "entschuldigen"),
    ("Sie brauchen Hilfe beim Ausfüllen eines Formulars.", ["Könnten Sie mir bitte helfen?"], "bitten"),
    ("Im Kursraum ist es kalt. Sie möchten, dass jemand das Fenster schließt.", ["Ich hätte eine Bitte: Könnten Sie das Fenster schließen?"], "bitten"),
    ("Sie brauchen kurz das Fahrrad Ihres Mitbewohners.", ["Kannst du mir bitte kurz dein Fahrrad leihen?"], "bitten"),
    ("Ihr Nachbar hört jede Nacht laut Musik.", ["Ich möchte mich über den Lärm beschweren."], "beschweren"),
    ("Ihre Bestellung kommt schon zwei Wochen zu spät.", ["Ich bin enttäuscht, weil die Lieferung schon zwei Wochen zu spät ist."], "beschweren"),
    ("Ein neues Gerät ist kaputt angekommen.", ["Das Gerät funktioniert nicht, das ärgert mich sehr."], "beschweren"),
    ("Sie können am Dienstag nicht zum Termin kommen.", ["Leider passt mir der Termin nicht. Geht es auch am Donnerstag?", "Wäre ein anderer Termin möglich?"], "verschieben"),
    ("Sie möchten das Treffen am Vormittag auf den Nachmittag legen.", ["Könnten wir uns statt um 10 Uhr erst um 14 Uhr treffen?"], "verschieben"),
    ("Sie planen mit einem Freund das Wochenende.", ["Wie wäre es, wenn wir zusammen ins Kino gehen?", "Wir könnten doch am Sonntag wandern gehen."], "vorschlagen"),
    ("Sie und Ihre Kollegen planen ein Abschiedsfest.", ["Lass uns doch zuerst die Einladungen schreiben.", "Ich schlage vor, dass wir uns um 8 Uhr am Bahnhof treffen."], "vorschlagen"),
    ("Ihr Partner sagt: „Wir sollten mehr mit dem Rad fahren.“ Sie finden das auch.", ["Da hast du völlig recht.", "Genau, das sehe ich genauso."], "zustimmen"),
    ("Ihre Kollegin hat eine gute Idee für das Fest.", ["Das ist eine gute Idee, da stimme ich dir zu.", "Einverstanden, so machen wir es."], "zustimmen"),
    ("Ihr Partner möchte das Fest in einem teuren Restaurant machen. Sie finden das nicht gut.", ["Das sehe ich anders.", "Ich glaube nicht, dass das eine gute Idee ist."], "widersprechen"),
    ("Sie sollen in der Prüfung Ihre Meinung zu Fahrrädern in der Stadt sagen.", ["Aus meiner Sicht ist das der beste Weg.", "Ich bin der Ansicht, dass man das Rad nehmen sollte."], "meinung"),
    ("Die Sachbearbeiterin spricht sehr schnell. Sie haben nichts verstanden.", ["Wie bitte? Könnten Sie etwas langsamer sprechen?", "Entschuldigung, das habe ich nicht verstanden. Können Sie das wiederholen?"], "nachfragen"),
    ("Sie sind nicht sicher, wann der Kurs beginnt.", ["Habe ich richtig verstanden, dass der Kurs am Montag beginnt?"], "nachfragen"),
    ("Ihre Nachbarin hat Ihnen beim Umzug geholfen.", ["Danke, dass du mir beim Umzug geholfen hast.", "Vielen Dank für Ihre Hilfe."], "danken"),
    ("Ein Kollege hat Ihnen ein Geschenk gemacht.", ["Ich möchte mich für das schöne Geschenk bedanken.", "Herzlichen Dank, das ist sehr nett von dir!"], "danken"),
    ("Ihre Freundin hat Geburtstag.", ["Herzlichen Glückwunsch zum Geburtstag!", "Ich wünsche dir alles Gute zum neuen Lebensjahr!"], "gratulieren"),
    ("Ihr Kollege hat die Prüfung bestanden.", ["Ich gratuliere dir zur bestandenen Prüfung!"], "gratulieren"),
    ("Ihre Schwester hat eine neue Arbeit gefunden.", ["Glückwunsch zur neuen Stelle!"], "gratulieren"),
    ("Sie interessieren sich für einen Deutschkurs.", ["Ich hätte gern einige Informationen über den Kurs.", "Gibt es noch freie Plätze im Abendkurs?", "Können Sie mir sagen, wann der Kurs beginnt?"], "information"),
]
NEAR = {"zusagen": ["absagen", "danken"], "absagen": ["zusagen", "entschuldigen"], "zustimmen": ["widersprechen", "meinung"], "widersprechen": ["zustimmen", "meinung"],
        "entschuldigen": ["danken", "absagen"], "bitten": ["vorschlagen", "information"], "verschieben": ["absagen", "bitten"], "einladen": ["vorschlagen", "zusagen"]}


def situation(R, lv):
    if R.random() < 0.55:
        ctx, goods, f = R.choice(SITU)
        good = R.choice(goods)
        q = "%s Was sagen oder schreiben Sie?" % ctx
    else:
        f = R.choice(list(FUN))
        good = R.choice(FUN[f])
        q = "Welcher Satz passt? <i>%s.</i>" % FUN_DE[f]
    others = NEAR.get(f, []) + [x for x in FUN if x != f and x not in NEAR.get(f, [])]
    wr = [R.choice(FUN[o]) for o in others]
    return mc(q, good, wr[:3] if R.random() < 0.6 else R.sample(wr, 3), "Passend: „%s“ (%s)." % (good, FUN_DE[f]))


def funktion(R, lv):
    f = R.choice(list(FUN))
    s = R.choice(FUN[f])
    others = NEAR.get(f, []) + [x for x in FUN if x != f and x not in NEAR.get(f, [])]
    return mc("Wozu benutzt man diesen Satz? <b>„%s“</b>" % s, FUN_DE[f], [FUN_DE[o] for o in others[:5]], "„%s“ → %s." % (s, FUN_DE[f]))


# register
FORMAL_ANREDE = ["Sehr geehrte Damen und Herren,", "Sehr geehrte Frau Wagner,", "Sehr geehrter Herr Krause,"]
INFORMAL_ANREDE = {"f": ["Liebe Anna,", "Hallo Anna,", "Liebe Sara,"], "m": ["Lieber Thomas,", "Hallo Paul,", "Lieber Paul,"]}
FORMAL_GRUSS = ["Mit freundlichen Grüßen", "Freundliche Grüße"]
INFORMAL_GRUSS = ["Liebe Grüße", "Bis bald", "Ganz liebe Grüße", "Tschüss und bis morgen"]
EMPF = [("Ihren Vermieter", True, "m"), ("die Sprachschule", True, "x"), ("eine Behörde", True, "x"), ("Ihre Chefin", True, "f"), ("eine Firma", True, "x"),
        ("den Klassenlehrer Ihres Sohnes", True, "m"), ("Ihre beste Freundin", False, "f"), ("Ihren Bruder", False, "m"), ("einen guten Freund", False, "m"),
        ("Ihre Cousine", False, "f"), ("eine Freundin aus dem Kurs", False, "f")]
FORMAL_G = {"m": ["Sehr geehrter Herr Krause,", "Sehr geehrter Herr Wagner,"], "f": ["Sehr geehrte Frau Krause,", "Sehr geehrte Frau Wagner,"], "x": ["Sehr geehrte Damen und Herren,"]}
REG = [("Könnten Sie mir bitte die Unterlagen schicken?", "Kannst du mir mal die Sachen schicken?", True),
       ("Ich würde mich über eine baldige Antwort freuen.", "Schreib mir schnell zurück!", True),
       ("Leider kann ich an dem Termin nicht teilnehmen.", "Ich kann echt nicht kommen, sorry.", True),
       ("Hiermit melde ich mich für den Kurs an.", "Ich bin beim Kurs dabei, okay?", True),
       ("Bitte entschuldigen Sie die Verspätung.", "Sorry, dass ich zu spät bin.", True),
       ("Für Rückfragen stehe ich Ihnen gern zur Verfügung.", "Wenn was ist, ruf einfach an.", True)]


def register(R, lv):
    k = R.random()
    to, formal, g = R.choice(EMPF)
    if k < 0.35:
        good = R.choice(FORMAL_G[g] if formal else INFORMAL_ANREDE[g])
        wr = (INFORMAL_ANREDE["f"] + INFORMAL_ANREDE["m"] if formal else FORMAL_ANREDE) + ["Hey Leute,", "Hallo Sie,", "Sehr liebe Frau Wagner,"]
        R.shuffle(wr)
        return mc("Sie schreiben an %s. Welche Anrede passt?" % to, good, wr, "An %s schreibt man %s: „%s“." % (to, "formell" if formal else "informell", good))
    if k < 0.6:
        good = R.choice(FORMAL_GRUSS if formal else INFORMAL_GRUSS)
        wr = (INFORMAL_GRUSS if formal else FORMAL_GRUSS) + ["Tschüss, Ihr", "Mit freundlichem Gruß und Kuss"]
        R.shuffle(wr)
        return mc("Sie schreiben an %s. Welcher Gruß passt am Ende?" % to, good, wr, "%s Brief → „%s“." % ("Formeller" if formal else "Informeller", good))
    f, inf, _ = R.choice(REG)
    if R.random() < 0.5:
        others = [x[1] for x in REG if x[1] != inf]
        return mc("Welcher Satz passt in einen <b>formellen</b> Brief?", f, [inf] + R.sample(others, 2), "Formell: „%s“ (Sie-Form, höflich, ohne Umgangssprache)." % f)
    others = [x[0] for x in REG if x[0] != f]
    return mc("Welcher Satz passt in eine <b>informelle</b> E-Mail an eine Freundin?", inf, [f] + R.sample(others, 2), "Informell: „%s“ (du-Form, Umgangssprache)." % inf)


# discussion and presentation (Goethe Sprechen Teil 2 and 3)
PRAES = [("Einleitung", ["In meiner Präsentation geht es um das Thema …", "Ich möchte heute über … sprechen.", "Mein Thema ist …"]),
         ("Gliederung", ["Zuerst erzähle ich von meinen Erfahrungen, dann …", "Meine Präsentation besteht aus drei Teilen.", "Zum Schluss sage ich meine Meinung."]),
         ("eigene Erfahrung", ["Ich habe selbst erlebt, dass …", "Als ich in Deutschland angekommen bin, …", "Aus eigener Erfahrung weiß ich, dass …"]),
         ("Situation im Heimatland", ["In meinem Heimatland ist das ganz anders.", "Bei uns ist es üblich, dass …", "In meinem Land machen das viele Menschen so."]),
         ("Vor- und Nachteile", ["Ein großer Vorteil ist, dass …", "Ein Nachteil ist allerdings, dass …", "Auf der einen Seite …, auf der anderen Seite …"]),
         ("Schluss", ["Zum Schluss möchte ich sagen, dass …", "Abschließend kann man sagen, dass …", "Vielen Dank für Ihre Aufmerksamkeit."])]


def praesentation(R, lv):
    i = R.randrange(len(PRAES))
    part, ss = PRAES[i]
    s = R.choice(ss)
    if R.random() < 0.5:
        return mc("Zu welchem Teil einer Präsentation passt der Satz <b>„%s“</b>?" % s, part, [p for p, _ in PRAES if p != part], "„%s“ gehört zum Teil „%s“." % (s, part))
    wr = [R.choice(x[1]) for j, x in enumerate(PRAES) if j != i]
    return mc("Sie halten eine Präsentation. Welcher Satz passt zum Teil <b>%s</b>?" % part, s, wr, "%s: „%s“." % (part, s))


# writing checklist: which content point is missing
TASKS = [("Ihre Freundin hat Sie zu ihrer Hochzeit eingeladen. Sie können nicht kommen.",
          ["Bedanken Sie sich für die Einladung.", "Sagen Sie, warum Sie nicht kommen können.", "Machen Sie einen Vorschlag für ein Treffen."],
          ["Vielen Dank für die Einladung zu eurer Hochzeit!", "Leider kann ich nicht kommen, weil ich an dem Tag in Spanien bin.", "Sollen wir uns danach mal zum Essen treffen?"]),
         ("Sie können nicht zum Deutschkurs kommen. Schreiben Sie Ihrer Kursleiterin.",
          ["Entschuldigen Sie sich.", "Nennen Sie den Grund.", "Fragen Sie nach den Hausaufgaben."],
          ["Bitte entschuldigen Sie, dass ich morgen nicht zum Kurs komme.", "Ich habe einen Termin im Bürgeramt.", "Können Sie mir sagen, welche Hausaufgaben wir machen sollen?"]),
         ("Ihr Freund hat eine neue Wohnung. Er hat Sie um Hilfe beim Umzug gebeten.",
          ["Sagen Sie zu.", "Fragen Sie nach der Uhrzeit.", "Bieten Sie an, etwas mitzubringen."],
          ["Natürlich helfe ich dir beim Umzug!", "Um wie viel Uhr soll ich kommen?", "Ich kann Getränke und Brötchen mitbringen."]),
         ("Sie haben im Internet eine Jacke gekauft. Sie ist zu klein. Schreiben Sie an den Shop.",
          ["Beschreiben Sie das Problem.", "Fragen Sie nach einer anderen Größe.", "Fragen Sie, wie Sie die Jacke zurückschicken können."],
          ["Die Jacke, die ich bestellt habe, ist leider zu klein.", "Haben Sie die Jacke auch in Größe L?", "Wie kann ich die Jacke zurückschicken?"]),
         ("Ihre Nachbarin fährt in den Urlaub. Sie möchten ihre Blumen gießen.",
          ["Bieten Sie Ihre Hilfe an.", "Fragen Sie, wie oft Sie gießen sollen.", "Fragen Sie nach dem Schlüssel."],
          ["Ich kann gern Ihre Blumen gießen, während Sie im Urlaub sind.", "Wie oft soll ich die Blumen gießen?", "Wann kann ich den Schlüssel bei Ihnen abholen?"]),
         ("Sie suchen eine Wohnung und schreiben auf eine Anzeige.",
          ["Stellen Sie sich kurz vor.", "Fragen Sie nach den Nebenkosten.", "Bitten Sie um einen Besichtigungstermin."],
          ["Ich heiße Mehmet Kaya und arbeite als Koch in einem Restaurant.", "Wie hoch sind die Nebenkosten?", "Wann kann ich die Wohnung besichtigen?"]),
         ("Ihr Kollege hat Geburtstag. Sie schreiben ihm eine Karte.",
          ["Gratulieren Sie.", "Wünschen Sie ihm etwas.", "Laden Sie ihn zu einem Kaffee ein."],
          ["Herzlichen Glückwunsch zum Geburtstag!", "Ich wünsche dir viel Gesundheit und Glück.", "Darf ich dich morgen in der Pause zu einem Kaffee einladen?"]),
         ("Sie sind krank und können nicht zur Arbeit. Schreiben Sie Ihrem Chef.",
          ["Informieren Sie ihn.", "Sagen Sie, wie lange Sie fehlen.", "Sagen Sie, wer Ihre Aufgaben übernehmen kann."],
          ["Leider bin ich krank und kann heute nicht arbeiten.", "Der Arzt hat mich bis Freitag krankgeschrieben.", "Frau Novak kann meine Termine übernehmen."]),
         ("Sie möchten im Sportverein Fußball spielen.",
          ["Schreiben Sie, warum Sie schreiben.", "Fragen Sie nach den Trainingszeiten.", "Fragen Sie nach dem Mitgliedsbeitrag."],
          ["Ich möchte gern in Ihrem Verein Fußball spielen.", "Wann ist das Training?", "Wie hoch ist der Mitgliedsbeitrag?"]),
         ("Ihre Freundin hat Ihnen ein Buch geliehen. Sie haben es verloren.",
          ["Entschuldigen Sie sich.", "Erklären Sie, was passiert ist.", "Machen Sie einen Vorschlag."],
          ["Es tut mir wirklich leid.", "Ich habe das Buch im Zug liegen lassen.", "Ich kaufe dir ein neues Buch, wenn du möchtest."]),
         ("In Ihrem Haus ist es nachts oft laut. Schreiben Sie an die Hausverwaltung.",
          ["Beschreiben Sie das Problem.", "Sagen Sie, seit wann es das Problem gibt.", "Bitten Sie um eine Lösung."],
          ["Im zweiten Stock wird fast jede Nacht laute Musik gespielt.", "Das Problem gibt es seit drei Wochen.", "Bitte sprechen Sie mit den Mietern."]),
         ("Ihr Kurs macht einen Ausflug. Sie organisieren ihn.",
          ["Nennen Sie das Ziel.", "Sagen Sie, wann und wo Sie sich treffen.", "Sagen Sie, was man mitbringen soll."],
          ["Wir fahren am Samstag an den See.", "Wir treffen uns um 9 Uhr am Hauptbahnhof.", "Bringt bitte etwas zu essen und eine Jacke mit."])]


def schreibcheck(R, lv):
    task, points, sents = R.choice(TASKS)
    miss = R.randrange(3)
    shown = [s for j, s in enumerate(sents) if j != miss]
    q = "Aufgabe: %s<br>%s<br>Text: <i>%s</i><br>Welcher Inhaltspunkt fehlt noch?" % (task, "<br>".join("• " + p for p in points), " ".join(shown))
    wr = [p for j, p in enumerate(points) if j != miss]
    others = [p for t in TASKS if t[0] != task for p in t[1]]
    R.shuffle(others)
    return mc(q, points[miss], wr + others, "Im Text fehlt: „%s“ – zum Beispiel: „%s“" % (points[miss], sents[miss]))


MAKERS = dict(situation=situation, funktion=funktion, register=register, praesentation=praesentation, schreibcheck=schreibcheck)


# short exchanges: (what the other person says, good reply, typical wrong replies)
DIALOG = [
    ("Hast du am Samstag Zeit? Wir grillen im Garten.", "Ja, gern! Soll ich etwas mitbringen?", ["Nein, ich habe keinen Garten.", "Am Samstag ist Samstag.", "Grillen ist ein Verb."]),
    ("Entschuldigung, ist dieser Platz noch frei?", "Ja, bitte, setzen Sie sich.", ["Ja, ich bin frei.", "Nein, ich bezahle.", "Der Platz ist groß."]),
    ("Können Sie mir sagen, wie spät es ist?", "Es ist kurz nach drei.", ["Ja, ich kann.", "Die Uhr ist neu.", "Es ist spät, gute Nacht."]),
    ("Wie war dein Urlaub?", "Wunderbar, wir hatten jeden Tag Sonne.", ["Im Juli.", "Mit dem Zug.", "Zwei Wochen lang, danke."]),
    ("Wie lange lernst du schon Deutsch?", "Seit ungefähr einem Jahr.", ["Jeden Tag zwei Stunden.", "In einem Jahr.", "Sehr lange Wörter."]),
    ("Darf ich hier rauchen?", "Nein, leider ist Rauchen hier verboten.", ["Ja, ich rauche nicht.", "Nein, danke, ich bin satt.", "Rauchen ist ungesund, bitte."]),
    ("Ich habe die Prüfung bestanden!", "Herzlichen Glückwunsch! Das freut mich sehr.", ["Gute Besserung!", "Das tut mir leid.", "Viel Erfolg!"]),
    ("Mir geht es heute nicht gut. Ich habe Kopfschmerzen.", "Oh, gute Besserung! Möchtest du eine Tablette?", ["Herzlichen Glückwunsch!", "Prima, das ist toll.", "Viel Spaß dabei!"]),
    ("Morgen habe ich mein Vorstellungsgespräch.", "Viel Erfolg! Ich drücke dir die Daumen.", ["Gute Besserung!", "Herzliches Beileid.", "Guten Appetit!"]),
    ("Könnten Sie das bitte noch einmal erklären?", "Natürlich, ich erkläre es noch einmal langsam.", ["Nein, ich habe keine Zeit für Erklärungen.", "Ja, Sie können das.", "Danke, ich verstehe alles."]),
    ("Was möchten Sie trinken?", "Ein Wasser, bitte.", ["Ein Schnitzel mit Pommes.", "Ich trinke nicht gern Essen.", "Die Rechnung, bitte."]),
    ("Zahlen Sie bar oder mit Karte?", "Mit Karte, bitte.", ["Ja, gern.", "Mit dem Bus.", "Zwanzig Euro Trinkgeld."]),
    ("Wann fährt der nächste Zug nach Hamburg?", "Um 14:20 Uhr von Gleis 5.", ["Mit dem ICE.", "Hamburg ist eine schöne Stadt.", "Seit zehn Minuten."]),
    ("Kann ich bei Ihnen einen Termin bekommen?", "Ja, passt Ihnen Dienstag um 10 Uhr?", ["Ja, der Termin ist gut gelaufen.", "Nein, ich bin der Arzt.", "Termine sind wichtig."]),
    ("Tut mir leid, ich bin zu spät.", "Kein Problem, wir haben gerade erst angefangen.", ["Bitte schön.", "Gern geschehen.", "Herzlich willkommen zurück!"]),
    ("Vielen Dank für Ihre Hilfe!", "Gern geschehen.", ["Entschuldigung.", "Gute Besserung.", "Das macht nichts."]),
    ("Wo kann ich mich für den Kurs anmelden?", "Im Sekretariat im ersten Stock.", ["Am Montag um neun.", "Der Kurs ist sehr gut.", "Mit meinem Ausweis."]),
    ("Wie komme ich zum Bahnhof?", "Gehen Sie geradeaus und dann die zweite Straße links.", ["Mit dem Fahrrad bin ich schnell.", "Der Bahnhof ist alt.", "Um acht Uhr."]),
    ("Sollen wir uns um sieben vor dem Kino treffen?", "Gut, abgemacht. Bis dann!", ["Ich gehe nicht gern zu Fuß.", "Das Kino ist sieben Jahre alt.", "Ja, das war ein schöner Film."]),
    ("Leider kann ich morgen nicht kommen.", "Schade! Vielleicht klappt es nächste Woche.", ["Super, dann bis morgen!", "Gern geschehen.", "Herzlich willkommen!"]),
    ("Was machst du beruflich?", "Ich arbeite als Krankenpfleger im Klinikum.", ["Ich mache heute frei.", "Ich wohne in Köln.", "Mein Beruf ist schön, danke."]),
    ("Wie gefällt dir die neue Wohnung?", "Sehr gut, sie ist hell und ruhig.", ["Sie kostet 700 Euro.", "Im dritten Stock.", "Seit April."]),
    ("Haben Sie die Jacke auch in Größe M?", "Einen Moment, ich schaue im Lager nach.", ["Ja, sie ist sehr warm.", "Die Jacke ist aus Italien.", "M ist ein Buchstabe."]),
    ("Kann ich die Hose umtauschen?", "Ja, mit dem Kassenbon innerhalb von 14 Tagen.", ["Ja, die Hose ist blau.", "Nein, ich trage keine Hosen.", "Die Umkleidekabine ist dort hinten."]),
    ("Darf ich kurz Ihr Telefon benutzen?", "Natürlich, bitte schön.", ["Ja, ich telefoniere gern.", "Nein, danke, ich habe Hunger.", "Mein Telefon ist neu."]),
    ("Was hältst du von meinem Vorschlag?", "Ich finde die Idee gut, aber sie ist etwas teuer.", ["Ich halte den Vorschlag in der Hand.", "Um fünf Uhr.", "Bei mir zu Hause."]),
    ("Kommst du mit ins Schwimmbad?", "Leider nicht, ich muss noch arbeiten.", ["Das Schwimmbad ist groß.", "Ja, ich bin gestern geschwommen.", "Nein, danke, ich bin satt."]),
    ("Würden Sie bitte das Fenster schließen? Es zieht.", "Ja, natürlich, sofort.", ["Nein, ich bin nicht müde.", "Das Fenster ist aus Glas.", "Gern geschehen."]),
    ("Ich habe meinen Schlüssel verloren.", "Oh nein! Wo hast du ihn zuletzt gehabt?", ["Herzlichen Glückwunsch!", "Super, das freut mich.", "Viel Spaß damit!"]),
    ("Wie lange dauert die Reparatur?", "Ungefähr drei Tage.", ["Seit drei Tagen.", "Vor drei Tagen.", "Für drei Euro."]),
    ("Seit wann wohnen Sie in Deutschland?", "Seit 2021.", ["Bis 2030.", "In Frankfurt.", "Mit meiner Familie."]),
    ("Hätten Sie Lust, im Chor mitzusingen?", "Gern, wann probt der Chor?", ["Ich habe keinen Durst.", "Der Chor ist laut.", "Ja, ich habe gestern gesungen."]),
    ("Ich habe nächste Woche Geburtstag.", "Wie schön! Feierst du?", ["Gute Besserung!", "Herzliches Beileid.", "Gute Reise!"]),
    ("Brauchen Sie eine Tüte?", "Nein, danke, ich habe eine Tasche dabei.", ["Ja, ich brauche Brot.", "Die Tüte ist schön.", "Danke, gleichfalls."]),
    ("Guten Appetit!", "Danke, gleichfalls!", ["Bitte schön.", "Gute Besserung!", "Gern geschehen."]),
    ("Schönes Wochenende!", "Danke, dir auch!", ["Bitte schön.", "Gute Besserung!", "Entschuldigung."]),
    ("Kann ich Ihnen helfen?", "Ja, ich suche die Abteilung für Kinderkleidung.", ["Ja, ich helfe Ihnen gern.", "Nein, ich bin Verkäuferin.", "Gern geschehen."]),
    ("Sprechen Sie Englisch?", "Ein bisschen, aber lieber Deutsch.", ["Ja, ich spreche gern.", "Englisch ist eine Sprache.", "Nein, ich höre gern Musik."]),
    ("Ist das Ihre Tasche?", "Ja, danke, die habe ich vergessen!", ["Ja, die Tasche ist teuer.", "Nein, ich habe keinen Hund.", "Bitte schön."]),
    ("Wir müssen das Fest noch planen. Was schlägst du vor?", "Wie wäre es, wenn jeder etwas zu essen mitbringt?", ["Ich schlage gern Tennisbälle.", "Das Fest war schön.", "Ja, genau."]),
]


def dialog(R, lv):
    said, good, wr = R.choice(DIALOG)
    other = [x[1] for x in DIALOG if x[1] != good]
    import re as _re
    du = _re.search(r"\b(du|dir|dich|dein\w*|Kommst|Hast|schlägst)\b", said + " " + good)
    sie = _re.search(r"\b(Sie|Ihnen|Ihr|Ihre|Würden|Hätten|Könnten)\b", said + " " + good)
    inf = ["Ihre neue Kollegin %s" % R.choice(FN), "Ihre Freundin %s" % R.choice(FN), "Ihr Freund %s" % R.choice(MN), "Ihr Bruder", "Ihre Cousine %s" % R.choice(FN)]
    form = ["Eine Verkäuferin", "Ein Mann an der Haltestelle", "Ihr Kursleiter", "Eine Frau im Zug", "Die Sekretärin", "Ein Herr im Wartezimmer"]
    if "Kann ich Ihnen helfen" in said or "Brauchen Sie eine Tüte" in said or "Zahlen Sie" in said or "Größe M" in said:
        form = ["Eine Verkäuferin", "Ein Verkäufer", "Die Mitarbeiterin an der Kasse"]
    who = R.choice(inf if du and not sie else form if sie and not du else inf + form)
    pool = wr + R.sample(other, 2) if R.random() < 0.3 else wr
    return mc("%s sagt: „%s“ Was antworten Sie?" % (who, said), good, pool, "Passende Antwort: „%s“" % good)


MAKERS["dialog"] = dialog
