# -*- coding: utf-8 -*-
"""Lesen B1: Blogtexte (Teil 1), Zeitungsartikel (Teil 2) und Regeln (Teil 5). Uses the fact engine of de_b1_txt."""
from de_b1_c import person, hm, WD, MON, CITY, FN, MN, eur
from de_b1_txt import F, num_alts, hm_alts

JOBS = [("Krankenpfleger", "Krankenpflegerin", "im Krankenhaus"), ("Koch", "Köchin", "in einem Hotel"), ("Verkäufer", "Verkäuferin", "in einem Möbelhaus"),
        ("Elektriker", "Elektrikerin", "in einer kleinen Firma"), ("Busfahrer", "Busfahrerin", "bei den Stadtwerken"), ("Erzieher", "Erzieherin", "in einer Kita"),
        ("Mechaniker", "Mechanikerin", "in einer Autowerkstatt"), ("Lagerist", "Lageristin", "bei einem Paketdienst")]
TRANS = ["mit dem Zug", "mit dem Fahrrad", "mit dem Bus", "zu Fuß", "mit dem Auto"]


def blog_umzug(R):
    p = person(R)
    von, nach = R.sample(CITY, 2)
    j = R.choice(JOBS)
    job = j[1] if p["g"] == "f" else j[0]
    mo = R.choice(MON)
    zi = R.randint(2, 4)
    tr = R.choice(TRANS)
    mins = R.choice([10, 15, 20, 25])
    nb = R.choice(["sehr freundlich", "noch ein bisschen fremd", "laut, aber nett"])
    miss = R.choice(["meine Freunde", "das Meer", "meine Lieblingsbäckerei", "die Berge"])
    t = ("<b>Mein Blog – Neu in %s</b><br>Hallo, ich bin %s! Seit %s wohne ich nicht mehr in %s, sondern in %s. Ich habe hier eine Stelle als %s %s gefunden. "
         "Unsere neue Wohnung hat %d Zimmer und liegt ganz nah am Park. Zur Arbeit fahre ich jetzt %s, das dauert nur %d Minuten. "
         "Die Nachbarn sind %s. Am meisten vermisse ich %s. Aber jeden Sonntag telefoniere ich lange mit meiner Familie."
         % (nach, p["first"], mo, von, nach, job, j[2], zi, tr, mins, nb, miss))
    n = p["first"]
    return t, [
        F("Wo wohnt %s jetzt?" % n, "in " + nach, ["in " + c for c in CITY if c not in (nach, von)], "%s wohnt jetzt in %%s." % n),
        F("Als was arbeitet %s?" % n, "als " + job, ["als " + (x[1] if p["g"] == "f" else x[0]) for x in JOBS if x != j], "%s arbeitet %%s." % n),
        F("Wie viele Zimmer hat die Wohnung?", "%d Zimmer" % zi, ["%d Zimmer" % x for x in (1, 2, 3, 4, 5) if x != zi], "Die Wohnung hat %s."),
        F("Wie kommt %s zur Arbeit?" % n, tr, [x for x in TRANS if x != tr], "%s fährt %%s zur Arbeit." % n if tr != "zu Fuß" else "%s geht %%s zur Arbeit." % n),
        F("Wie lange dauert der Weg zur Arbeit?", "%d Minuten" % mins, ["%d Minuten" % x for x in (5, 30, 40, 45, 60) if x != mins], "Der Weg zur Arbeit dauert %s."),
        F("Was vermisst %s am meisten?" % n, miss, [x for x in ["meine Freunde", "das Meer", "meine Lieblingsbäckerei", "die Berge", "meinen alten Job"] if x != miss],
          "%s vermisst am meisten %%s." % n),
    ]


def blog_reise(R):
    p = person(R)
    ziel = R.choice([("an die Ostsee", "Ostsee"), ("in den Schwarzwald", "Schwarzwald"), ("nach Wien", "Wien"), ("an den Bodensee", "Bodensee"), ("nach Prag", "Prag")])
    mit = R.choice([("meiner Schwester", "Schwester"), ("zwei Freundinnen", "Freundinnen"), ("meinen Kindern", "Kindern"), ("meinem Kollegen", "Kollegen")])
    tage = R.randint(3, 10)
    wo = R.choice(["in einer Jugendherberge", "auf einem Campingplatz", "in einer Ferienwohnung", "in einem kleinen Hotel"])
    wet = R.choice(["Am Anfang hat es viel geregnet, aber dann war es sonnig.", "Es war die ganze Zeit warm und sonnig.", "Leider war es oft windig und kalt."])
    best = R.choice(["eine Bootsfahrt", "ein Konzert im Freien", "eine Wanderung zu einem Wasserfall", "ein Abendessen mit Einheimischen"])
    tr = R.choice(["mit dem Zug", "mit dem Bus", "mit dem Auto"])
    prob = R.choice(["Leider habe ich am zweiten Tag mein Handy verloren.", "Leider hatte der Zug auf der Rückfahrt drei Stunden Verspätung.", "Leider war ich einen Tag krank."])
    t = ("<b>Reiseblog</b><br>Letzten Monat bin ich mit %s %s gefahren. Wir sind %s gereist und waren %d Tage dort. Gewohnt haben wir %s. %s "
         "Das Schönste war %s. %s Trotzdem war es ein toller Urlaub, und ich möchte unbedingt wiederkommen.<br>%s" % (mit[0], ziel[0], tr, tage, wo, wet, best, prob, p["first"]))
    return t, [
        F("Wohin ist %s gefahren?" % p["first"], ziel[0], [x for x in ["an die Ostsee", "in den Schwarzwald", "nach Wien", "an den Bodensee", "nach Prag", "in die Alpen"] if x != ziel[0]],
          "%s ist %%s gefahren." % p["first"]),
        F("Mit wem ist %s gefahren?" % p["first"], "mit " + mit[0], ["mit " + x for x in ["meiner Schwester", "zwei Freundinnen", "meinen Kindern", "meinem Kollegen", "meinen Eltern"] if x != mit[0]],
          "%s ist %%s gefahren." % p["first"]),
        F("Wie lange war die Reise?", "%d Tage" % tage, ["%d Tage" % x for x in num_alts(tage, 1, 2)] + ["zwei Wochen"], "Die Reise dauerte %s."),
        F("Wo haben sie gewohnt?", wo, [x for x in ["in einer Jugendherberge", "auf einem Campingplatz", "in einer Ferienwohnung", "in einem kleinen Hotel", "bei Freunden"] if x != wo],
          "Sie haben %s gewohnt."),
        F("Was war das Schönste?", best, [x for x in ["eine Bootsfahrt", "ein Konzert im Freien", "eine Wanderung zu einem Wasserfall", "ein Abendessen mit Einheimischen", "ein Besuch im Museum"] if x != best],
          "Das Schönste war %s."),
        F("Wie sind sie gereist?", tr, [x for x in ["mit dem Zug", "mit dem Bus", "mit dem Auto", "mit dem Flugzeug", "mit dem Fahrrad"] if x != tr], "Sie sind %s gereist."),
    ]


def blog_kurs(R):
    p = person(R)
    k = R.choice([("einen Kochkurs", "Kochkurs", "italienisch kochen"), ("einen Tanzkurs", "Tanzkurs", "Salsa tanzen"), ("einen Fotokurs", "Fotokurs", "gute Fotos machen"),
                  ("einen Nähkurs", "Nähkurs", "Kleidung selbst nähen"), ("einen Gitarrenkurs", "Gitarrenkurs", "Gitarre spielen")])
    w = R.choice(WD[:5])
    n = R.randint(6, 14)
    cost = R.randrange(60, 200, 10)
    lehr = R.choice(["sehr geduldig", "streng, aber lustig", "jung und sehr kreativ"])
    t = ("<b>Mein neues Hobby</b><br>Seit drei Wochen mache ich %s an der Volkshochschule. Ich wollte schon lange %s lernen. Der Kurs ist jeden %s am Abend, "
         "und wir sind %d Personen. Unsere Lehrerin ist %s. Der Kurs kostet %s für zehn Termine – das finde ich günstig. "
         "Ich habe dort schon nette Leute kennengelernt. Mit zwei von ihnen treffe ich mich jetzt auch am Wochenende.<br>%s" % (k[0], k[2], w, n, lehr, eur(cost), p["first"]))
    return t, [
        F("Was für einen Kurs macht %s?" % p["first"], k[1], [x[1] for x in [("", "Kochkurs"), ("", "Tanzkurs"), ("", "Fotokurs"), ("", "Nähkurs"), ("", "Gitarrenkurs"), ("", "Yogakurs")] if x[1] != k[1]],
          "%s macht einen %%s." % p["first"]),
        F("An welchem Tag ist der Kurs?", "am " + w, ["am " + x for x in WD if x != w], "Der Kurs ist %s."),
        F("Wie viele Personen sind im Kurs?", "%d Personen" % n, ["%d Personen" % x for x in num_alts(n, 2, 3)], "Im Kurs sind %s."),
        F("Wie viel kostet der Kurs?", eur(cost), [eur(x) for x in num_alts(cost, 20, 40)], "Der Kurs kostet %s."),
        F("Wie ist die Lehrerin?", lehr, [x for x in ["sehr geduldig", "streng, aber lustig", "jung und sehr kreativ", "oft unfreundlich", "nicht pünktlich"] if x != lehr], "Die Lehrerin ist %s."),
        F("Wen trifft %s am Wochenende?" % p["first"], "zwei Personen aus dem Kurs", ["ihre Lehrerin" if p["g"] == "f" else "seine Lehrerin", "ihre Familie" if p["g"] == "f" else "seine Familie",
                                                                                     "alte Schulfreunde", "Kollegen aus der Arbeit"], "Am Wochenende trifft %s %%s." % p["first"]),
    ]


def blog_job(R):
    p = person(R)
    j = R.choice(JOBS)
    job = j[1] if p["g"] == "f" else j[0]
    h = R.choice([6, 7, 8])
    kol = R.randint(5, 30)
    chef = R.choice(["sehr freundlich", "ziemlich streng", "noch sehr jung"])
    hard = R.choice(["die vielen neuen Wörter", "das frühe Aufstehen", "die lauten Maschinen", "die Schichtarbeit"])
    t = ("<b>Mein erster Arbeitstag</b><br>Gestern war mein erster Tag als %s %s. Ich war sehr nervös und bin schon um %s aufgestanden. "
         "In meinem Team arbeiten %d Kolleginnen und Kollegen. Mein Chef ist %s und hat mir alles in Ruhe erklärt. "
         "Am schwierigsten fand ich %s. Mittags haben wir zusammen in der Kantine gegessen. Ich glaube, die Arbeit wird mir gefallen.<br>%s"
         % (job, j[2], hm(h - 1 if h > 6 else 5), kol, chef, hard, p["first"]))
    return t, [
        F("Als was arbeitet %s?" % p["first"], "als " + job, ["als " + (x[1] if p["g"] == "f" else x[0]) for x in JOBS if x != j], "%s arbeitet %%s." % p["first"]),
        F("Wie viele Personen arbeiten im Team?", "%d" % kol, ["%d" % x for x in num_alts(kol, 3, 2)], "Im Team arbeiten %s Personen."),
        F("Wie ist der Chef?", chef, [x for x in ["sehr freundlich", "ziemlich streng", "noch sehr jung", "oft schlecht gelaunt", "nie im Büro"] if x != chef], "Der Chef ist %s."),
        F("Was fand " + p["first"] + " am schwierigsten?", hard, [x for x in ["die vielen neuen Wörter", "das frühe Aufstehen", "die lauten Maschinen", "die Schichtarbeit", "den langen Weg"] if x != hard],
          "Am schwierigsten fand %s %%s." % p["first"]),
        F("Wo hat %s mittags gegessen?" % p["first"], "in der Kantine", ["zu Hause", "in einem Restaurant", "im Park", "am Arbeitsplatz"], "Mittags hat %s %%s gegessen." % p["first"]),
    ]


def blog_fest(R):
    p = person(R)
    an = R.choice([("den 70. Geburtstag meiner Oma", "Geburtstag der Oma"), ("die Hochzeit meines Bruders", "Hochzeit des Bruders"), ("die Silberhochzeit meiner Eltern", "Silberhochzeit der Eltern")])
    g = R.randint(20, 90)
    ort = R.choice(["in einem Restaurant am See", "im Garten meiner Tante", "in einem gemieteten Saal", "auf einem Bauernhof"])
    es = R.choice(["türkische Spezialitäten", "ein großes Buffet", "Grillfleisch und Salate", "Pizza und Kuchen"])
    bis = R.choice([23, 24, 1, 2])
    t = ("<b>Ein schönes Familienfest</b><br>Am Samstag haben wir %s gefeiert. Es waren %d Gäste da, manche sind sogar aus dem Ausland gekommen. "
         "Wir haben %s gefeiert. Zum Essen gab es %s. Mein Cousin hat Musik gemacht und alle haben getanzt. Das Fest ging bis %s – ich war am nächsten Tag ziemlich müde!<br>%s"
         % (an[0], g, ort, es, hm(bis) if bis > 12 else "%d Uhr nachts" % bis, p["first"]))
    return t, [
        F("Was wurde gefeiert?", an[1], [x for x in ["Geburtstag der Oma", "Hochzeit des Bruders", "Silberhochzeit der Eltern", "Taufe eines Babys", "Abschied eines Kollegen"] if x != an[1]],
          "Gefeiert wurde: %s."),
        F("Wie viele Gäste waren da?", "%d" % g, ["%d" % x for x in num_alts(g, 10, 10)], "Es waren %s Gäste da."),
        F("Wo wurde gefeiert?", ort, [x for x in ["in einem Restaurant am See", "im Garten meiner Tante", "in einem gemieteten Saal", "auf einem Bauernhof", "in der Wohnung"] if x != ort],
          "Gefeiert wurde %s."),
        F("Was gab es zu essen?", es, [x for x in ["türkische Spezialitäten", "ein großes Buffet", "Grillfleisch und Salate", "Pizza und Kuchen", "Suppe und Brot"] if x != es], "Zu essen gab es %s."),
        F("Wer hat Musik gemacht?", "der Cousin", ["die Oma", "eine Band", "der Bruder", "ein DJ"], "Musik gemacht hat %s."),
    ]


SCEN_BLOG = [blog_umzug, blog_reise, blog_kurs, blog_job, blog_fest]


# ---------------------------------------------------------------- newspaper articles (Teil 2)
def art_rad(R):
    c = R.choice(CITY)
    km = R.randint(8, 40)
    mio = R.randint(2, 15)
    j = R.choice([2027, 2028, 2029])
    pro = R.randint(20, 45)
    t = ("<b>%s bekommt neue Radwege</b><br>Die Stadt %s baut in den nächsten Jahren %d Kilometer neue Radwege. Das kostet etwa %d Millionen Euro. "
         "Bis %d sollen die Arbeiten fertig sein. Der Grund: Immer mehr Menschen fahren mit dem Rad zur Arbeit – in den letzten fünf Jahren waren es %d Prozent mehr. "
         "Nicht alle sind zufrieden: Viele Geschäfte in der Innenstadt haben Angst, dass ihre Kunden keine Parkplätze mehr finden. "
         "Die Bürgermeisterin plant deshalb zwei neue Parkhäuser am Stadtrand." % (c, c, km, mio, j, pro))
    return t, [
        F("Wie viele Kilometer Radwege werden gebaut?", "%d Kilometer" % km, ["%d Kilometer" % x for x in num_alts(km, 5, 3)], "Es werden %s Radwege gebaut."),
        F("Wie viel kosten die Radwege?", "etwa %d Millionen Euro" % mio, ["etwa %d Millionen Euro" % x for x in num_alts(mio, 2, 1)], "Die Radwege kosten %s."),
        F("Bis wann sollen die Arbeiten fertig sein?", "bis %d" % j, ["bis %d" % x for x in (2026, 2030, 2031, j + 1, j - 1) if x != j], "Die Arbeiten sollen %s fertig sein."),
        F("Wer ist mit dem Plan nicht zufrieden?", "viele Geschäfte in der Innenstadt", ["die Bürgermeisterin", "die Radfahrer", "die Busfahrer", "die Schulen"],
          "Mit dem Plan nicht zufrieden sind %s."),
        F("Was plant die Bürgermeisterin?", "zwei neue Parkhäuser", ["eine neue Buslinie", "mehr Parkplätze in der Innenstadt", "kostenlose Fahrräder", "eine Straßenbahn"],
          "Die Bürgermeisterin plant %s."),
    ]


def art_studie(R):
    pr = R.randint(55, 85)
    h = R.choice([2, 3, 4])
    n = R.choice([1000, 1500, 2000, 3000])
    a1, a2 = R.choice([(12, 17), (13, 18), (14, 19)])
    LB = ["sehen sie Videos an", "schreiben sie Nachrichten", "spielen sie Computerspiele", "hören sie Musik"]
    lieb = R.choice(LB)
    t = ("<b>Jugendliche und ihr Handy</b><br>Für eine neue Studie wurden %s Jugendliche zwischen %d und %d Jahren befragt. %d Prozent von ihnen sagen, dass sie mehr als %d Stunden "
         "am Tag ihr Handy benutzen. Am liebsten %s. Interessant ist: Viele Jugendliche wünschen sich selbst mehr Zeit ohne Handy. "
         "Die Forscher empfehlen den Eltern, nicht nur Regeln zu machen, sondern mit ihren Kindern über die Handynutzung zu sprechen."
         % ("{:,}".format(n).replace(",", "."), a1, a2, pr, h, lieb))
    return t, [
        F("Wie viele Jugendliche wurden befragt?", "{:,}".format(n).replace(",", "."), ["{:,}".format(x).replace(",", ".") for x in (500, 1200, 2500, 5000, 800) if x != n],
          "Befragt wurden %s Jugendliche."),
        F("Wie alt waren die Jugendlichen?", "zwischen %d und %d Jahren" % (a1, a2), ["zwischen %d und %d Jahren" % (x, x + 5) for x in (10, 11, 15, 16)], "Die Jugendlichen waren %s alt."),
        F("Wie viele Jugendliche benutzen das Handy mehr als %d Stunden am Tag?" % h, "%d Prozent" % pr, ["%d Prozent" % x for x in num_alts(pr, 7, 20)],
          "%%s der Jugendlichen benutzen das Handy mehr als %d Stunden am Tag." % h),
        F("Was machen die Jugendlichen am liebsten mit dem Handy?", lieb, [x for x in LB if x != lieb], "Am liebsten %s."),
        F("Was wünschen sich viele Jugendliche?", "mehr Zeit ohne Handy", ["ein neues Handy", "mehr Regeln von den Eltern", "mehr Computerspiele", "kein Internet in der Schule"],
          "Viele Jugendliche wünschen sich %s."),
        F("Was empfehlen die Forscher den Eltern?", "mit den Kindern über das Handy sprechen", ["das Handy verbieten", "strenge Regeln machen", "selbst kein Handy benutzen", "das Internet abschalten"],
          "Die Forscher empfehlen den Eltern, %s."),
    ]


def art_kita(R):
    firm = R.choice(["ein Möbelhersteller", "eine Bäckerei-Kette", "ein Krankenhaus", "eine Versicherung"])
    c = R.choice(CITY)
    pl = R.randint(20, 60)
    a = R.choice([6, 7])
    b = R.choice([18, 19, 20])
    cost = R.choice([0, 50, 100, 150])
    t = ("<b>Kita direkt am Arbeitsplatz</b><br>In %s hat %s eine eigene Kita eröffnet. Es gibt %d Plätze für Kinder von einem bis sechs Jahren. "
         "Die Kita ist von %s bis %s geöffnet – so können auch Eltern mit Schichtarbeit ihre Kinder bringen. Für die Mitarbeiter %s. "
         "Die Firma hofft, so leichter neue Mitarbeiter zu finden. Schon jetzt gibt es eine Warteliste." % (c, firm, pl, hm(a), hm(b),
                                                                                                         "ist der Platz kostenlos" if not cost else "kostet ein Platz %s im Monat" % eur(cost)))
    return t, [
        F("Wie viele Plätze hat die Kita?", "%d Plätze" % pl, ["%d Plätze" % x for x in num_alts(pl, 10, 10)], "Die Kita hat %s."),
        F("Ab wann ist die Kita geöffnet?", "ab " + hm(a), ["ab " + hm(x) for x in (5, 8, 9) if x != a], "Die Kita ist %s geöffnet."),
        F("Warum hat die Kita so lange geöffnet?", "wegen der Eltern mit Schichtarbeit", ["wegen der vielen Kinder", "wegen der Warteliste", "wegen der Stadt", "wegen der Ferien"],
          "Die Kita ist so lange offen %s."),
        F("Was hofft die Firma?", "leichter neue Mitarbeiter zu finden", ["mehr Geld zu verdienen", "weniger Kinder zu betreuen", "eine Schule zu eröffnen", "neue Kunden zu finden"],
          "Die Firma hofft, %s."),
        F("Was gibt es schon jetzt?", "eine Warteliste", ["eine zweite Kita", "freie Plätze", "eine Schule", "einen Spielplatz"], "Schon jetzt gibt es %s."),
    ]


def art_tafel(R):
    c = R.choice(CITY)
    kg = R.randrange(200, 900, 50)
    hel = R.randint(15, 80)
    w = sorted(R.sample(WD[:5], 2), key=WD.index)
    t = ("<b>Lebensmittel retten statt wegwerfen</b><br>Jede Woche holen Helferinnen und Helfer in %s etwa %d Kilo Lebensmittel aus Supermärkten und Bäckereien ab. "
         "Die Lebensmittel sind noch gut, können aber nicht mehr verkauft werden. Am %s und am %s verteilt der Verein sie an Menschen mit wenig Geld. "
         "Zurzeit arbeiten %d Freiwillige mit. Der Verein sucht dringend noch Leute mit Führerschein, die ein Auto fahren können." % (c, kg, w[0], w[1], hel))
    return t, [
        F("Wie viele Lebensmittel holen die Helfer jede Woche?", "etwa %d Kilo" % kg, ["etwa %d Kilo" % x for x in num_alts(kg, 100, 100)], "Jede Woche holen sie %s Lebensmittel."),
        F("Woher kommen die Lebensmittel?", "aus Supermärkten und Bäckereien", ["von Bauernhöfen", "aus Restaurants", "von privaten Familien", "aus der Schulkantine"],
          "Die Lebensmittel kommen %s."),
        F("Wie viele Freiwillige arbeiten mit?", "%d" % hel, ["%d" % x for x in num_alts(hel, 5, 5)], "Es arbeiten %s Freiwillige mit."),
        F("Wen sucht der Verein?", "Leute mit Führerschein", ["Köche", "Leute mit Geld", "Verkäufer", "Studenten"], "Der Verein sucht %s."),
        F("Warum werden die Lebensmittel nicht mehr verkauft?", "Man kann sie nicht mehr verkaufen, aber sie sind noch gut.", ["Sie sind schon schlecht.", "Sie sind zu teuer.",
                                                                                                                            "Niemand mag sie.", "Sie kommen aus dem Ausland."],
          "Über die Lebensmittel steht im Text: %s"),
    ]


SCEN_ART = [art_rad, art_studie, art_kita, art_tafel]


# ---------------------------------------------------------------- rules (Teil 5)
def reg_haus(R):
    a, b = R.choice([(13, 15), (12, 14), (13, 14)])
    n = R.choice([22, 22, 21])
    grill = R.choice(["nur mit Elektrogrill erlaubt", "verboten"])
    wasch = R.choice([20, 21, 22])
    t = ("<b>Hausordnung</b><br>1. Ruhezeiten: Bitte vermeiden Sie Lärm von %s bis %s und von %s bis 6 Uhr. "
         "2. Grillen auf dem Balkon ist %s. 3. Die Waschmaschine im Keller darf bis %s benutzt werden. "
         "4. Fahrräder gehören in den Fahrradkeller, nicht in den Hausflur. 5. Der Müll muss getrennt werden: Papier, Glas, Verpackungen und Restmüll. "
         "6. Die Haustür bleibt ab %s abgeschlossen." % (hm(a), hm(b), hm(n), grill, hm(wasch), hm(n)))
    return t, [
        F("Bis wann ist mittags Ruhezeit?", "bis " + hm(b), ["bis " + hm(x) for x in (12, 14, 15, 16) if x != b], "Die Mittagsruhe dauert %s."),
        F("Ab wann ist am Abend Ruhezeit?", "ab " + hm(n), ["ab " + hm(x) for x in (20, 21, 22, 23) if x != n], "Abends ist %s Ruhezeit."),
        F("Wo dürfen Fahrräder stehen?", "im Fahrradkeller", ["im Hausflur", "vor der Wohnungstür", "im Treppenhaus", "im Waschkeller"], "Fahrräder dürfen %s stehen."),
        F("Bis wann darf man die Waschmaschine benutzen?", "bis " + hm(wasch), ["bis " + hm(x) for x in (18, 19, 20, 21, 22, 23) if x != wasch], "Die Waschmaschine darf man %s benutzen."),
        F("Was gilt für das Grillen auf dem Balkon?", "Es ist " + grill + ".", ["Es ist " + x + "." for x in ["nur mit Elektrogrill erlaubt", "verboten", "immer erlaubt", "nur am Wochenende erlaubt"] if x != grill],
          "Grillen auf dem Balkon: %s"),
    ]


def reg_bad(R):
    k = R.choice([6, 7, 8])
    p = R.choice([4, 5, 6])
    kids = R.choice([("2,50 €", "Kinder"), ("3 €", "Kinder")])
    t = ("<b>Hallenbad – Badeordnung</b><br>Kinder unter %d Jahren dürfen nur mit einer erwachsenen Person ins Bad. Vor dem Schwimmen müssen alle duschen. "
         "Essen ist nur im Bistro erlaubt, nicht am Beckenrand. Das Springen vom Beckenrand ist verboten. Ein Erwachsener zahlt %s, Kinder zahlen %s. "
         "Spätestens 30 Minuten vor Schließung müssen alle das Wasser verlassen. Für Wertsachen gibt es Schließfächer – dafür brauchen Sie eine 1-Euro-Münze."
         % (k, eur(p), kids[0]))
    return t, [
        F("Ab welchem Alter dürfen Kinder allein ins Bad?", "ab %d Jahren" % k, ["ab %d Jahren" % x for x in (5, 6, 7, 8, 10, 12) if x != k], "Kinder dürfen %s allein ins Bad."),
        F("Wo darf man essen?", "nur im Bistro", ["am Beckenrand", "überall", "in der Umkleide", "auf der Liegewiese"], "Essen darf man %s."),
        F("Was kostet der Eintritt für Erwachsene?", eur(p), [eur(x) for x in (3, 4, 5, 6, 7, 8) if x != p], "Erwachsene zahlen %s."),
        F("Wann müssen alle aus dem Wasser?", "30 Minuten vor Schließung", ["10 Minuten vor Schließung", "eine Stunde vor Schließung", "genau bei Schließung", "15 Minuten vor Schließung"],
          "Alle müssen %s aus dem Wasser."),
        F("Was braucht man für ein Schließfach?", "eine 1-Euro-Münze", ["einen Ausweis", "eine 2-Euro-Münze", "eine Karte vom Personal", "nichts"], "Für ein Schließfach braucht man %s."),
        F("Was muss man vor dem Schwimmen tun?", "duschen", ["essen", "bezahlen", "einen Test machen", "sich anmelden"], "Vor dem Schwimmen muss man %s."),
    ]


def reg_kurs(R):
    fehl = R.choice([2, 3, 4])
    min_ = R.choice([10, 15])
    fee = R.choice([10, 15, 20])
    t = ("<b>Regeln für unsere Kurse</b><br>Bitte melden Sie sich ab, wenn Sie nicht kommen können – per E-Mail oder Telefon. Wer mehr als %d Mal ohne Entschuldigung fehlt, "
         "bekommt am Ende kein Zertifikat. Wer mehr als %d Minuten zu spät kommt, kann erst nach der Pause teilnehmen. Handys müssen im Unterricht ausgeschaltet sein. "
         "Eine Abmeldung vom Kurs ist bis eine Woche vor Kursbeginn kostenlos, danach kostet sie %s." % (fehl, min_, eur(fee)))
    return t, [
        F("Wie oft darf man ohne Entschuldigung fehlen, damit man ein Zertifikat bekommt?", "höchstens %d Mal" % fehl, ["höchstens %d Mal" % x for x in (1, 2, 3, 4, 5, 6) if x != fehl],
          "Man darf %s ohne Entschuldigung fehlen."),
        F("Was passiert, wenn man mehr als %d Minuten zu spät kommt?" % min_, "Man kann erst nach der Pause teilnehmen.", ["Man muss nach Hause gehen.", "Man muss eine Strafe bezahlen.",
                                                                                                                       "Man bekommt kein Zertifikat.", "Man muss die Lehrerin anrufen."],
          "Bei Verspätung gilt: %s"),
        F("Wie meldet man sich ab, wenn man nicht kommen kann?", "per E-Mail oder Telefon", ["nur persönlich", "nur mit einem Brief", "über die Lehrerin", "gar nicht"],
          "Man meldet sich %s ab."),
        F("Was kostet eine späte Abmeldung vom Kurs?", eur(fee), [eur(x) for x in (5, 10, 15, 20, 25, 30) if x != fee], "Eine späte Abmeldung kostet %s."),
    ]


def reg_bib(R):
    w = R.choice([2, 3, 4])
    n = R.choice([10, 15, 20])
    t = ("<b>Benutzungsordnung der Stadtbibliothek</b><br>Mit Ihrem Ausweis können Sie bis zu %d Medien gleichzeitig ausleihen. Die Leihfrist beträgt %d Wochen. "
         "Sie können die Frist online zweimal verlängern, wenn niemand das Medium reserviert hat. In den Lesesälen sind Getränke in Flaschen erlaubt, Essen nicht. "
         "Telefonieren ist nur im Eingangsbereich erlaubt. Verlorene Medien müssen ersetzt werden." % (n, w))
    return t, [
        F("Wie viele Medien darf man gleichzeitig ausleihen?", "bis zu %d" % n, ["bis zu %d" % x for x in (5, 10, 15, 20, 30) if x != n], "Man darf %s Medien ausleihen."),
        F("Wie lange darf man Medien behalten?", "%d Wochen" % w, ["%d Wochen" % x for x in (1, 2, 3, 4, 6) if x != w], "Die Leihfrist ist %s."),
        F("Wie oft kann man online verlängern?", "zweimal", ["einmal", "dreimal", "beliebig oft", "gar nicht"], "Man kann %s online verlängern."),
        F("Was ist in den Lesesälen erlaubt?", "Getränke in Flaschen", ["Essen", "Telefonieren", "laute Musik", "Essen und Trinken"], "In den Lesesälen sind %s erlaubt."),
        F("Wo darf man telefonieren?", "im Eingangsbereich", ["in den Lesesälen", "überall", "in der Kinderabteilung", "nirgends"], "Telefonieren darf man nur %s."),
    ]


def reg_jh(R):
    a = R.choice([7, 7, 8])
    b = R.choice([9, 10])
    ruhe = R.choice([22, 23])
    ab = R.choice([10, 11])
    t = ("<b>Jugendherberge – Hausregeln</b><br>Frühstück gibt es von %s bis %s im Speisesaal. Ab %s ist Nachtruhe. Bitte verlassen Sie am Abreisetag Ihr Zimmer bis %s. "
         "Bettwäsche bekommen Sie an der Rezeption; Handtücher müssen Sie selbst mitbringen oder dort leihen. Rauchen ist im ganzen Haus verboten. "
         "Ihr Gepäck können Sie nach dem Auschecken kostenlos im Gepäckraum lassen." % (hm(a), hm(b), hm(ruhe), hm(ab)))
    return t, [
        F("Bis wann gibt es Frühstück?", "bis " + hm(b), ["bis " + hm(x) for x in (8, 9, 10, 11) if x != b], "Frühstück gibt es %s."),
        F("Ab wann ist Nachtruhe?", "ab " + hm(ruhe), ["ab " + hm(x) for x in (21, 22, 23, 24) if x != ruhe], "Nachtruhe ist %s."),
        F("Bis wann muss man das Zimmer am Abreisetag verlassen?", "bis " + hm(ab), ["bis " + hm(x) for x in (9, 10, 11, 12) if x != ab], "Man muss das Zimmer %s verlassen."),
        F("Wo bekommt man Bettwäsche?", "an der Rezeption", ["im Zimmer", "im Speisesaal", "im Gepäckraum", "beim Hausmeister"], "Bettwäsche bekommt man %s."),
        F("Was kostet der Gepäckraum?", "nichts", ["2 Euro", "5 Euro pro Tag", "1 Euro pro Stück", "10 Euro"], "Der Gepäckraum kostet %s."),
    ]


SCEN_REG = [reg_haus, reg_bad, reg_kurs, reg_bib, reg_jh]
