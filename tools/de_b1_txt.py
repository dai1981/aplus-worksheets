# -*- coding: utf-8 -*-
"""Lesen: kurze Texte mit Fragen (Mitteilungen, Briefe, E-Mails). A text is built from facts; each fact can be asked
directly, as a true statement or as a false statement. Wrong choices never appear in the text."""
import re
from de_b1_c import mc, near, person, full, date, hm, WD, MON, FN, eur, text, plain, liebe, geehrt, herrn


def F(q, a, alts, st, keep=False):
    return dict(q=q, a=a, alts=list(alts), st=st, keep=keep)


def wd_alts(d):
    return [x for x in WD if x != d]


def num_alts(n, step=1, lo=1):
    out = [n + k * step for k in (-2, -1, 1, 2, 3) if n + k * step >= lo]
    return out


def hm_alts(h, m=0):
    return [hm(h + d, m) for d in (-2, -1, 1, 2) if 6 <= h + d <= 21] + [hm(h, 30 if m != 30 else 0)]


# ---------------------------------------------------------------- scenarios: (text, facts)
def wasser(R):
    d, w = date(R), R.choice(WD[:5])
    a = R.randint(8, 11)
    b = a + R.randint(2, 5)
    why = R.choice([("Reparaturen an den Wasserleitungen", "Wasserleitungen werden repariert"), ("den Austausch der Wasserzähler", "die Wasserzähler werden ausgetauscht"),
                    ("Arbeiten an der Hauptleitung", "an der Hauptleitung wird gearbeitet")])
    tip = R.choice(["Bitte füllen Sie vorher Wasser in Flaschen oder Eimer.", "Bitte benutzen Sie in dieser Zeit keine Waschmaschine und keine Spülmaschine."])
    hm_ = person(R, "m")
    tel = "0%d %d" % (R.randint(30, 89), R.randint(100000, 999999))
    t = ("<b>Information der Hausverwaltung</b><br>Liebe Mieterinnen und Mieter,<br>am %s, dem %s, gibt es von %s bis %s kein Wasser im ganzen Haus. "
         "Der Grund: %s. %s Bei Fragen wenden Sie sich bitte an unseren Hausmeister, %s, Telefon %s.<br>Vielen Dank für Ihr Verständnis!"
         % (w, d, hm(a), hm(b), why[1][:1].upper() + why[1][1:], tip, herrn(hm_), tel))
    return t, [
        F("An welchem Tag gibt es kein Wasser?", w, wd_alts(w), "Das Wasser ist am %s abgestellt."),
        F("Bis wann gibt es kein Wasser?", hm(b), hm_alts(b), "Ab %s gibt es wieder Wasser."),
        F("Ab wann ist das Wasser abgestellt?", hm(a), hm_alts(a), "Das Wasser wird um %s abgestellt."),
        F("Warum gibt es kein Wasser?", why[1], [x[1] for x in [("", "die Heizung wird erneuert"), ("", "das Treppenhaus wird gestrichen"),
                                                                 ("", "der Aufzug wird repariert"), ("", "die Fenster werden geputzt")]] +
          ["Wasserleitungen werden repariert", "die Wasserzähler werden ausgetauscht", "an der Hauptleitung wird gearbeitet"], "Es gibt kein Wasser, denn %s."),
        F("Wen können die Mieter bei Fragen anrufen?", "den Hausmeister", ["die Polizei", "die Stadtwerke", "den Vermieter", "die Feuerwehr"], "Bei Fragen soll man %s anrufen."),
    ]


def zaehler(R):
    d = date(R)
    w = R.choice(WD[:6])
    a = R.choice([7, 8, 9, 13, 14])
    b = a + R.choice([3, 4])
    firm = R.choice(["Stadtwerke", "Firma Wärmetechnik", "Energieversorger"])
    t = ("<b>Ablesung der Zähler</b><br>Sehr geehrte Bewohnerinnen und Bewohner,<br>am %s, %s, kommt ein Mitarbeiter der %s zwischen %s und %s "
         "und liest die Zähler für Strom und Heizung ab. Bitte sorgen Sie dafür, dass der Mitarbeiter in Ihre Wohnung kommen kann. "
         "Sind Sie nicht zu Hause, dann geben Sie bitte Ihren Schlüssel einem Nachbarn oder lesen Sie die Zähler selbst ab und werfen die Karte "
         "bis zum %s in unseren Briefkasten im Erdgeschoss." % (w, d, firm, hm(a), hm(b), date(R)))
    return t, [
        F("Was wird abgelesen?", "Strom und Heizung", ["Wasser und Gas", "nur das Wasser", "Telefon und Internet", "nur der Strom"], "Abgelesen werden die Zähler für %s."),
        F("An welchem Tag kommt der Mitarbeiter?", w, wd_alts(w), "Der Mitarbeiter kommt am %s."),
        F("Wann kommt der Mitarbeiter frühestens?", hm(a), hm_alts(a), "Der Mitarbeiter kommt frühestens um %s."),
        F("Was kann man tun, wenn man nicht zu Hause ist?", "die Zähler selbst ablesen", ["einen neuen Termin online buchen", "die Stadtwerke anrufen",
                                                                                        "die Wohnungstür offen lassen", "eine E-Mail an die Polizei schreiben"],
          "Wer nicht zu Hause ist, kann %s."),
        F("Wo ist der Briefkasten für die Karte?", "im Erdgeschoss", ["im Keller", "im ersten Stock", "beim Hausmeister", "vor dem Haus"], "Der Briefkasten ist %s."),
    ]


def sperrmuell(R):
    d, w = date(R), R.choice(WD[2:5])
    dl = R.choice(WD[:WD.index(w)])
    h = R.choice([6, 7])
    ok = R.sample(["alte Möbel", "Matratzen", "Teppiche", "Fahrräder", "Kinderwagen"], 2)
    no = R.choice(["Elektrogeräte", "Farbeimer", "Autoreifen", "Bauschutt"])
    t = ("<b>Sperrmüll in der Lindenstraße</b><br>Am %s, dem %s, wird der Sperrmüll abgeholt. Stellen Sie die Sachen bitte ab %s vor das Haus, "
         "aber nicht vor die Garageneinfahrt. Erlaubt sind zum Beispiel %s und %s. %s dürfen nicht zum Sperrmüll – bringen Sie diese bitte zum Wertstoffhof. "
         "Wer etwas abholen lassen möchte, muss sich bis %s bei der Stadtreinigung anmelden." % (w, d, hm(h), ok[0], ok[1], no, dl))
    return t, [
        F("An welchem Tag wird der Sperrmüll abgeholt?", w, wd_alts(w), "Der Sperrmüll wird am %s abgeholt."),
        F("Ab wann darf man die Sachen vor das Haus stellen?", hm(h), [hm(x) for x in (5, 8, 9, 18, 20) if x != h], "Man darf die Sachen ab %s vor das Haus stellen."),
        F("Was darf man nicht zum Sperrmüll stellen?", no, ok, "%s darf man nicht zum Sperrmüll stellen.", keep=True),
        F("Wo darf man die Sachen nicht hinstellen?", "vor die Garageneinfahrt", ["vor das Haus", "an den Straßenrand", "neben den Hauseingang"], "Man darf die Sachen nicht %s stellen."),
        F("Was muss man vorher machen?", "sich bei der Stadtreinigung anmelden", ["die Sachen zum Wertstoffhof bringen", "eine Gebühr im Rathaus bezahlen",
                                                                              "den Hausmeister fragen", "die Nachbarn informieren"], "Vorher muss man %s."),
    ]


def ausflug(R):
    k = "%d%s" % (R.randint(1, 4), R.choice("abc"))
    d, w = date(R), R.choice(WD[:5])
    ziel = R.choice([("in den Zoo", "Zoo"), ("ins Naturkundemuseum", "Museum"), ("auf einen Bauernhof", "Bauernhof"), ("in den Kletterpark", "Kletterpark")])
    cost = R.choice([5, 6, 8, 10, 12])
    back = R.choice([13, 14, 15])
    mit = R.sample(["ein Lunchpaket", "eine Regenjacke", "feste Schuhe", "eine Trinkflasche"], 2)
    dl = R.choice(WD[:5])
    lehr = person(R)
    t = ("<b>Elternbrief der Klasse %s</b><br>Liebe Eltern,<br>am %s, dem %s, macht unsere Klasse einen Ausflug %s. Wir fahren um 8:15 Uhr mit dem Bus ab der Schule "
         "und sind gegen %s zurück. Der Ausflug kostet %s pro Kind. Bitte geben Sie Ihrem Kind %s und %s mit. "
         "Geben Sie bitte das Geld und die unterschriebene Einverständniserklärung bis %s bei mir ab.<br>Viele Grüße<br>%s"
         % (k, w, d, ziel[0], hm(back), eur(cost), mit[0], mit[1], dl, full(lehr)))
    return t, [
        F("Wohin fährt die Klasse?", ziel[1], [x for x in ("Zoo", "Museum", "Bauernhof", "Kletterpark", "Schwimmbad") if x != ziel[1]], "Die Klasse fährt in den / ins / auf den %s."),
        F("Wann kommen die Kinder zurück?", "gegen " + hm(back), ["gegen " + hm(x) for x in (11, 12, 16, 17)], "Die Kinder kommen %s zurück."),
        F("Wie viel kostet der Ausflug pro Kind?", eur(cost), [eur(x) for x in (3, 4, 7, 9, 15, 20) if x != cost], "Der Ausflug kostet %s pro Kind."),
        F("Wie fährt die Klasse?", "mit dem Bus", ["mit dem Zug", "mit der Straßenbahn", "mit dem Fahrrad", "mit dem Auto der Eltern"], "Die Klasse fährt %s."),
        F("Was sollen die Kinder mitbringen?", mit[0], [x for x in ["ein Lunchpaket", "eine Regenjacke", "feste Schuhe", "eine Trinkflasche", "einen Fotoapparat", "Geld für Souvenirs"] if x not in mit],
          "Die Kinder sollen %s mitbringen."),
        F("Bis wann sollen die Eltern das Geld abgeben?", "bis " + dl, ["bis " + x for x in WD[:5] if x != dl], "Die Eltern sollen das Geld %s abgeben."),
    ]


def elternabend(R):
    d, w = date(R), R.choice(WD[:4])
    h = R.choice([18, 19])
    m = R.choice([0, 30])
    raum = R.randint(101, 240)
    th = R.sample(["die Klassenfahrt im Frühling", "die neuen Hausaufgaben-Regeln", "die Wahl der Elternvertreter", "das Sommerfest", "den Schwimmunterricht"], 2)
    p = person(R)
    t = ("<b>Einladung zum Elternabend</b><br>Liebe Eltern der Klasse %d%s,<br>ich lade Sie herzlich zum Elternabend ein. Er findet am %s, dem %s, um %s im Raum %d statt. "
         "Wir sprechen über %s und %s. Bitte sagen Sie mir bis Freitag Bescheid, ob Sie kommen können. Für kleine Geschwister gibt es leider keine Betreuung.<br>Mit freundlichen Grüßen<br>%s"
         % (R.randint(1, 9), R.choice("abc"), w, d, hm(h, m), raum, th[0], th[1], full(p)))
    alls = ["die Klassenfahrt im Frühling", "die neuen Hausaufgaben-Regeln", "die Wahl der Elternvertreter", "das Sommerfest", "den Schwimmunterricht"]
    return t, [
        F("Wann beginnt der Elternabend?", hm(h, m), hm_alts(h, m), "Der Elternabend beginnt um %s."),
        F("Wo findet der Elternabend statt?", "im Raum %d" % raum, ["im Raum %d" % x for x in num_alts(raum, 10)], "Der Elternabend ist %s."),
        F("Worüber spricht man beim Elternabend?", th[0], [x for x in alls if x not in th], "Beim Elternabend spricht man über %s."),
        F("Was sollen die Eltern bis Freitag tun?", "Bescheid sagen, ob sie kommen", ["das Geld für die Klassenfahrt bezahlen", "die Hausaufgaben kontrollieren",
                                                                                 "Kuchen für das Fest backen", "einen Termin online buchen"], "Bis Freitag sollen die Eltern %s."),
    ]


def kita(R):
    a = R.randint(2, 20)
    b = a + R.randint(1, 3)
    mo = R.choice(MON)
    why = R.choice(["eine Fortbildung der Erzieherinnen", "Renovierungsarbeiten in den Gruppenräumen", "den Betriebsausflug des Teams"])
    dl = "%d. %s" % (max(1, a - R.randint(5, 10)), mo) if a > 11 else "Ende des Vormonats"
    t = ("<b>Kita Sonnenschein – wichtige Information</b><br>Liebe Eltern,<br>vom %d. bis %d. %s bleibt unsere Kita geschlossen. Der Grund ist %s. "
         "Wenn Sie in dieser Zeit keine Betreuung für Ihr Kind finden, können Sie eine Notbetreuung in der Kita Regenbogen bekommen. "
         "Dafür müssen Sie Ihr Kind bis %s im Büro anmelden. Bitte bringen Sie eine Bestätigung Ihres Arbeitgebers mit."
         % (a, b, mo, why, dl))
    return t, [
        F("Wie lange ist die Kita geschlossen?", "%d Tage" % (b - a + 1), ["%d Tage" % x for x in (b - a, b - a + 2, b - a + 3, 7) if x > 1 and x != b - a + 1],
          "Die Kita ist %s geschlossen."),
        F("Warum ist die Kita geschlossen?", why, [x for x in ["eine Fortbildung der Erzieherinnen", "Renovierungsarbeiten in den Gruppenräumen", "den Betriebsausflug des Teams",
                                                              "eine Krankheit im Team", "einen Streik", "die Sommerferien"] if x != why], "Grund für die Schließung ist %s."),
        F("Wo gibt es eine Notbetreuung?", "in der Kita Regenbogen", ["in der Kita Sonnenschein", "in der Grundschule", "beim Jugendamt", "im Familienzentrum"], "Die Notbetreuung gibt es %s."),
        F("Was brauchen die Eltern für die Notbetreuung?", "eine Bestätigung vom Arbeitgeber", ["ein Attest vom Kinderarzt", "den Mietvertrag", "einen Ausweis des Kindes", "eine Kopie des Impfpasses"],
          "Für die Notbetreuung braucht man %s."),
    ]


DOCS = ["Ihre Versichertenkarte", "Ihren Personalausweis", "Ihren Impfpass", "den Überweisungsschein", "Ihren Medikamentenplan"]


def praxis(R):
    a = R.randint(1, 18)
    b = a + R.randint(7, 13)
    mo = R.choice(MON)
    dr = R.choice(["Becker", "Yilmaz", "Novak", "Schulz", "Haddad", "Wagner"])
    vt = R.choice([x for x in ["Krüger", "Lange", "Brandt", "Sommer", "Keller"]])
    str_ = R.choice(["Bahnhofstraße", "Goethestraße", "Marktplatz", "Schillerstraße"])
    nr = R.randint(2, 60)
    rez = R.choice(WD[:5])
    t = ("<b>Praxis Dr. %s – Urlaub</b><br>Unsere Praxis ist vom %d. bis %d. %s wegen Urlaub geschlossen. In dieser Zeit vertritt uns die Praxis Dr. %s, %s %d. "
         "Rezepte für Ihre Dauermedikamente können Sie noch bis %s vor dem Urlaub abholen. In Notfällen rufen Sie bitte die Nummer 116 117 an. "
         "Ab dem %d. %s sind wir wieder für Sie da." % (dr, a, b, mo, vt, str_, nr, rez, b + 1, mo))
    return t, [
        F("Welcher Arzt vertritt Dr. %s?" % dr, "Dr. " + vt, ["Dr. " + x for x in ["Krüger", "Lange", "Brandt", "Sommer", "Keller"] if x != vt], "Die Vertretung macht %s."),
        F("Wo ist die Vertretungspraxis?", "%s %d" % (str_, nr), ["%s %d" % (str_, x) for x in num_alts(nr, 3)] + ["Rathausplatz %d" % nr], "Die Vertretung ist in der / am %s."),
        F("Bis wann kann man Rezepte abholen?", "bis " + rez, ["bis " + x for x in WD[:5] if x != rez], "Rezepte kann man %s abholen."),
        F("Welche Nummer ruft man in Notfällen an?", "116 117", ["112 112", "110 110", "115 115", "117 116"], "In Notfällen ruft man %s an."),
        F("Ab wann ist die Praxis wieder geöffnet?", "ab dem %d. %s" % (b + 1, mo), ["ab dem %d. %s" % (x, mo) for x in (a, b, b + 2, b + 3)], "Die Praxis ist %s wieder geöffnet."),
    ]


def termin(R):
    p = person(R)
    w = R.choice(WD[:5])
    d = date(R)
    h = R.randint(8, 15)
    m = R.choice([0, 15, 30, 45])
    place = R.choice([("Bürgerbüro", "Zimmer 1.12", "Ihren alten Personalausweis und ein biometrisches Passfoto", "einen neuen Personalausweis"),
                      ("Jobcenter", "Raum 214", "Ihren Lebenslauf und Ihre Zeugnisse", "ein Beratungsgespräch"),
                      ("Ausländerbehörde", "Zimmer 3.05", "Ihren Pass und Ihre Meldebescheinigung", "die Verlängerung Ihres Aufenthaltstitels"),
                      ("Familienkasse", "Raum 108", "die Geburtsurkunde Ihres Kindes", "Ihren Antrag auf Kindergeld")])
    t = ("<b>Terminbestätigung</b><br>%s,<br>hiermit bestätigen wir Ihren Termin für %s am %s, %s, um %s im %s, %s. "
         "Bitte bringen Sie %s mit. Kommen Sie bitte 10 Minuten vor dem Termin. Wenn Sie den Termin nicht wahrnehmen können, sagen Sie ihn bitte "
         "spätestens 24 Stunden vorher ab.<br>Mit freundlichen Grüßen<br>Ihr %s" % (geehrt(p), place[3], w, d, hm(h, m), place[0], place[1], place[2], place[0]))
    return t, [
        F("Wann ist der Termin?", hm(h, m), hm_alts(h, m), "Der Termin ist um %s."),
        F("Wo ist der Termin?", place[1], [x for x in ["Zimmer 1.12", "Raum 214", "Zimmer 3.05", "Raum 108", "Zimmer 2.10"] if x != place[1]], "Der Termin ist in %s."),
        F("Wann soll %s da sein?" % full(p), "10 Minuten vor dem Termin", ["genau zum Termin", "eine Stunde vor dem Termin", "5 Minuten nach dem Termin", "30 Minuten vor dem Termin"],
          "%s soll %s da sein." % (full(p), "%s")),
        F("Bis wann muss man absagen?", "24 Stunden vorher", ["eine Woche vorher", "am selben Tag", "48 Stunden vorher", "zwei Stunden vorher"], "Absagen muss man spätestens %s."),
        F("Worum geht es bei dem Termin?", place[3], [x[3] for x in [("", "", "", "einen neuen Personalausweis"), ("", "", "", "ein Beratungsgespräch"),
                                                                    ("", "", "", "die Verlängerung Ihres Aufenthaltstitels"), ("", "", "", "Ihren Antrag auf Kindergeld"),
                                                                    ("", "", "", "die Anmeldung Ihres Autos")] if x[3] != place[3]], "Bei dem Termin geht es um %s."),
    ]


def paket(R):
    p = person(R)
    nb = person(R)
    kind = R.randint(0, 1)
    tage = R.choice([5, 7, 10])
    ab = R.choice(WD[:5])
    if kind == 0:
        t = ("<b>Benachrichtigung</b><br>%s, wir haben Sie heute leider nicht angetroffen. Ihr Paket haben wir bei Ihrem Nachbarn abgegeben: %s, 3. Stock. "
             "Bitte holen Sie es dort in den nächsten Tagen ab.<br>Ihr Paketdienst" % (liebe(p), full(nb)))
        return t, [
            F("Wo ist das Paket?", "beim Nachbarn", ["in der Postfiliale", "vor der Wohnungstür", "im Paketshop", "beim Hausmeister"], "Das Paket ist %s."),
            F("In welchem Stock wohnt der Nachbar?", "im 3. Stock", ["im 1. Stock", "im 2. Stock", "im 4. Stock", "im Erdgeschoss"], "Der Nachbar wohnt %s."),
            F("Was soll %s tun?" % full(p), "das Paket beim Nachbarn abholen", ["einen neuen Termin vereinbaren", "zur Postfiliale gehen", "den Paketdienst anrufen", "eine Vollmacht schreiben"],
              "%s soll %s." % (full(p), "%s")),
        ]
    t = ("<b>Benachrichtigung</b><br>%s, wir konnten Ihnen Ihr Paket heute nicht übergeben. Sie können es ab %s in der Postfiliale am Marktplatz abholen. "
         "Das Paket liegt dort %d Werktage. Bringen Sie bitte diese Karte und Ihren Ausweis mit. Eine andere Person kann das Paket mit einer Vollmacht abholen.<br>Ihr Paketdienst"
         % (liebe(p), ab, tage))
    return t, [
        F("Ab wann kann man das Paket abholen?", "ab " + ab, ["ab " + x for x in WD[:5] if x != ab], "Man kann das Paket %s abholen."),
        F("Wie lange liegt das Paket in der Filiale?", "%d Werktage" % tage, ["%d Werktage" % x for x in (3, 4, 6, 14) if x != tage], "Das Paket liegt %s in der Filiale."),
        F("Was muss man mitbringen?", "die Karte und den Ausweis", ["nur das Handy", "eine Rechnung", "den Mietvertrag", "Bargeld"], "Man muss %s mitbringen."),
        F("Was braucht eine andere Person zum Abholen?", "eine Vollmacht", ["einen Pass", "eine Kreditkarte", "einen Termin", "eine Rechnung"], "Eine andere Person braucht %s."),
    ]


def einladung(R):
    host = R.choice(FN)
    w = R.choice(["Freitag", "Samstag"])
    h = R.choice([15, 16, 18, 19, 20])
    an = R.choice([("ihren 30. Geburtstag", 30), ("ihren 40. Geburtstag", 40), ("ihren 25. Geburtstag", 25)])
    ort = R.choice([("im Garten", "im Garten"), ("in der Wohnung", "in ihrer Wohnung"), ("im Gemeinschaftsraum", "im Gemeinschaftsraum des Hauses")])
    bring = R.choice(["einen Salat oder einen Kuchen", "etwas zu trinken", "gute Laune und Musik"])
    bus = R.randint(3, 99)
    hs = R.choice(["Rosenplatz", "Mühlenweg", "Stadtpark", "Schulstraße"])
    t = ("<b>Von:</b> %s<br><b>Betreff:</b> Einladung!<br>Hallo zusammen,<br>ich feiere am %s %s und lade euch herzlich ein! Wir treffen uns ab %s %s. "
         "Bitte bringt %s mit – für Getränke und Würstchen sorge ich. Mit dem Bus Linie %d seid ihr in 15 Minuten da, steigt an der Haltestelle „%s“ aus. "
         "Sagt mir bitte bis Mittwoch Bescheid, ob ihr kommt.<br>Liebe Grüße<br>%s" % (host, w, an[0], hm(h), ort[1], bring, bus, hs, host))
    return t, [
        F("Was wird gefeiert?", "ein Geburtstag", ["eine Hochzeit", "ein Umzug", "ein Abschied", "eine Prüfung"], "Gefeiert wird %s."),
        F("Wann beginnt das Fest?", "um " + hm(h), ["um " + hm(x) for x in (14, 17, 21, 12) if x != h], "Das Fest beginnt %s."),
        F("Was sollen die Gäste mitbringen?", bring, [x for x in ["einen Salat oder einen Kuchen", "etwas zu trinken", "gute Laune und Musik", "Würstchen für den Grill", "ein teures Geschenk"] if x != bring],
          "Die Gäste sollen %s mitbringen."),
        F("Mit welcher Buslinie kommt man zum Fest?", "mit der Linie %d" % bus, ["mit der Linie %d" % x for x in num_alts(bus, 4)], "Man fährt %s."),
        F("An welcher Haltestelle steigt man aus?", hs, [x for x in ["Rosenplatz", "Mühlenweg", "Stadtpark", "Schulstraße", "Hauptbahnhof"] if x != hs], "Man steigt an der Haltestelle %s aus."),
        F("Bis wann soll man Bescheid sagen?", "bis Mittwoch", ["bis Montag", "bis Dienstag", "bis Donnerstag", "bis Freitag"], "Man soll %s Bescheid sagen."),
    ]


def umleitung(R):
    line = R.randint(2, 48)
    a = R.randint(1, 15)
    b = a + R.randint(5, 20)
    mo = R.choice(MON)
    hs = R.sample(["Rathaus", "Stadtbad", "Marktplatz", "Krankenhaus", "Universität", "Schillerplatz"], 2)
    t = ("<b>Verkehrsinformation</b><br>Wegen Bauarbeiten fährt die Straßenbahn Linie %d vom %d. bis %d. %s nicht zwischen den Haltestellen „%s“ und „%s“. "
         "In dieser Zeit fahren Ersatzbusse. Die Ersatzbusse fahren alle 10 Minuten, am Abend alle 20 Minuten. Bitte planen Sie etwa 15 Minuten mehr Zeit ein. "
         "Fahrräder dürfen in den Ersatzbussen nicht mitgenommen werden." % (line, a, b, mo, hs[0], hs[1]))
    return t, [
        F("Warum fährt die Straßenbahn nicht?", "wegen Bauarbeiten", ["wegen eines Unfalls", "wegen eines Streiks", "wegen des Wetters", "wegen eines Festes"], "Die Straßenbahn fährt %s nicht."),
        F("Wie oft fahren die Ersatzbusse am Tag?", "alle 10 Minuten", ["alle 5 Minuten", "alle 15 Minuten", "alle 20 Minuten", "alle 30 Minuten"], "Am Tag fahren die Ersatzbusse %s."),
        F("Wie viel mehr Zeit soll man einplanen?", "etwa 15 Minuten", ["etwa 5 Minuten", "etwa 30 Minuten", "etwa eine Stunde", "etwa 10 Minuten"], "Man soll %s mehr Zeit einplanen."),
        F("Was darf man in den Ersatzbussen nicht mitnehmen?", "Fahrräder", ["Kinderwagen", "Hunde", "Koffer", "Rollstühle"], "In den Ersatzbussen darf man keine %s mitnehmen."),
        F("Welche Linie ist betroffen?", "Linie %d" % line, ["Linie %d" % x for x in num_alts(line, 3)], "Betroffen ist die %s."),
    ]


def miete(R):
    alt = R.randrange(500, 900, 10)
    plus = R.randrange(20, 70, 5)
    mo = R.choice(MON[:11])
    why = R.choice(["die gestiegenen Heizkosten", "die neue Heizung", "die neuen Fenster", "die höheren Kosten für die Müllabfuhr"])
    t = ("<b>Anpassung der Nebenkosten</b><br>Sehr geehrte Mieterin, sehr geehrter Mieter,<br>ab dem 1. %s erhöhen sich Ihre monatlichen Nebenkosten um %s. "
         "Der Grund sind %s. Ihre neue Warmmiete beträgt damit %s. Wenn Sie einen Dauerauftrag haben, ändern Sie ihn bitte rechtzeitig. "
         "Die genaue Abrechnung finden Sie in der Anlage.<br>Mit freundlichen Grüßen<br>Ihre Hausverwaltung" % (mo, eur(plus), why, eur(alt + plus)))
    return t, [
        F("Ab wann gilt die neue Miete?", "ab dem 1. " + mo, ["ab dem 1. " + x for x in MON if x != mo], "Die neue Miete gilt %s."),
        F("Um wie viel steigen die Nebenkosten?", eur(plus), [eur(x) for x in num_alts(plus, 5, 10)], "Die Nebenkosten steigen um %s."),
        F("Wie hoch ist die neue Warmmiete?", eur(alt + plus), [eur(alt), eur(alt + plus + 10), eur(alt + 2 * plus), eur(alt - plus)], "Die neue Warmmiete ist %s."),
        F("Was sollen die Mieter ändern?", "ihren Dauerauftrag", ["ihren Mietvertrag", "ihre Adresse", "ihren Stromvertrag", "ihre Bankkarte"], "Die Mieter sollen %s ändern."),
    ]


def kurs(R):
    raum = R.randint(101, 320)
    alt = R.randint(101, 320)
    if alt == raum:
        return None
    w = R.choice(WD[:5])
    pd = date(R)
    fee = R.choice([0, 0, 25, 50])
    t = ("<b>An alle Teilnehmenden des Integrationskurses B1</b><br>Ab nächster Woche findet unser Kurs nicht mehr im Raum %d, sondern im Raum %d statt. "
         "Der Unterricht beginnt wie immer um 8:30 Uhr. Am %s schreiben wir einen Modelltest. Die Prüfung „Deutsch-Test für Zuwanderer“ ist am %s. "
         "Bitte bringen Sie zur Prüfung Ihren Ausweis oder Pass mit. %s Wer an einem Tag nicht kommen kann, muss sich im Büro entschuldigen."
         % (alt, raum, w, pd, "Die Prüfung ist für Sie kostenlos." if not fee else "Die Prüfungsgebühr beträgt %s." % eur(fee)))
    return t, [
        F("In welchem Raum ist der Kurs ab nächster Woche?", "im Raum %d" % raum, ["im Raum %d" % x for x in num_alts(raum, 7) if x != alt], "Ab nächster Woche ist der Kurs %s."),
        F("Wann schreiben die Teilnehmenden einen Modelltest?", "am " + w, ["am " + x for x in WD[:5] if x != w], "Der Modelltest ist %s."),
        F("Was muss man zur Prüfung mitbringen?", "einen Ausweis oder Pass", ["ein Wörterbuch", "ein Passfoto", "das Kursbuch", "eine Bescheinigung vom Arbeitgeber"], "Zur Prüfung muss man %s mitbringen."),
        F("Was muss man tun, wenn man nicht kommen kann?", "sich im Büro entschuldigen", ["den Lehrer anrufen", "eine E-Mail an die Prüfung schreiben", "einen neuen Kurs buchen", "die Prüfung absagen"],
          "Wer nicht kommen kann, muss %s."),
        F("Wann beginnt der Unterricht?", "um 8:30 Uhr", ["um 8 Uhr", "um 9 Uhr", "um 9:30 Uhr", "um 7:30 Uhr"], "Der Unterricht beginnt %s."),
    ]


def firma(R):
    w = R.choice(WD[:5])
    h = R.choice([10, 13, 14])
    ort = R.choice(["in der Kantine", "im Konferenzraum im 3. Stock", "in Halle B"])
    t = ("<b>Mitteilung an alle Mitarbeiterinnen und Mitarbeiter</b><br>Am %s findet um %s eine Betriebsversammlung %s statt. Die Teilnahme gilt als Arbeitszeit. "
         "Themen sind die neuen Schichtpläne und der Umbau des Parkplatzes. Während des Umbaus ab dem 1. %s können Sie den Parkplatz an der Nordseite nicht benutzen. "
         "Bitte parken Sie dann im Parkhaus am Bahnhof. Die Firma bezahlt die Parkkosten. Die Kantine ist am Tag der Versammlung schon ab 11 Uhr geöffnet."
         % (w, hm(h), ort, R.choice(MON)))
    return t, [
        F("Wo findet die Versammlung statt?", ort, [x for x in ["in der Kantine", "im Konferenzraum im 3. Stock", "in Halle B", "im Parkhaus", "im Büro des Chefs"] if x != ort],
          "Die Versammlung findet %s statt."),
        F("Was gilt für die Teilnahme?", "Sie gilt als Arbeitszeit.", ["Sie ist freiwillig und unbezahlt.", "Man muss sie nacharbeiten.", "Man bekommt einen Tag Urlaub.", "Sie kostet Geld."],
          "Für die Teilnahme gilt: %s"),
        F("Wo sollen die Mitarbeiter während des Umbaus parken?", "im Parkhaus am Bahnhof", ["an der Nordseite", "vor der Kantine", "auf der Straße", "beim Supermarkt"],
          "Während des Umbaus soll man %s parken."),
        F("Wer bezahlt die Parkkosten?", "die Firma", ["die Mitarbeiter", "die Stadt", "der Betriebsrat", "niemand"], "Die Parkkosten bezahlt %s."),
        F("Ab wann ist die Kantine am Tag der Versammlung geöffnet?", "ab 11 Uhr", ["ab 12 Uhr", "ab 9 Uhr", "ab 10 Uhr", "ab 13 Uhr"], "Die Kantine ist %s geöffnet."),
    ]


def bibliothek(R):
    a = R.choice([9, 10])
    b = R.choice([18, 19, 20])
    zu = R.choice(WD[:2])
    w = R.choice([3, 4])
    fee = R.choice([("0,50 €", 0.5), ("1 €", 1.0)])
    t = ("<b>Stadtbibliothek – neue Öffnungszeiten</b><br>Ab nächsten Monat haben wir länger für Sie geöffnet: Dienstag bis Samstag von %s bis %s. Am %s ist die Bibliothek geschlossen. "
         "Bücher können Sie %d Wochen ausleihen, DVDs nur eine Woche. Wenn Sie zu spät zurückgeben, kostet das %s pro Tag. Außerhalb der Öffnungszeiten können Sie Bücher in den Rückgabekasten am Eingang werfen. "
         "Der Bibliotheksausweis ist für Kinder kostenlos." % (hm(a), hm(b), zu, w, fee[0]))
    return t, [
        F("Bis wann ist die Bibliothek geöffnet?", "bis " + hm(b), ["bis " + hm(x) for x in (17, 21, 22, 16) if x != b], "Die Bibliothek ist %s geöffnet."),
        F("Wie lange kann man Bücher ausleihen?", "%d Wochen" % w, ["%d Wochen" % x for x in (2, 5, 6) if x != w] + ["eine Woche"], "Bücher kann man %s ausleihen."),
        F("Wie lange kann man DVDs ausleihen?", "eine Woche", ["zwei Wochen", "drei Tage", "vier Wochen", "einen Monat"], "DVDs kann man %s ausleihen."),
        F("Was kostet es, wenn man zu spät zurückgibt?", fee[0] + " pro Tag", [x + " pro Tag" for x in ("0,50 €", "1 €", "2 €", "0,20 €") if x != fee[0]], "Zu spät zurückgeben kostet %s."),
        F("Für wen ist der Ausweis kostenlos?", "für Kinder", ["für Studenten", "für alle", "für Rentner", "für Familien"], "Der Ausweis ist %s kostenlos."),
    ]


SCEN_DTZ = [wasser, zaehler, sperrmuell, ausflug, elternabend, kita, praxis, termin, paket, einladung, umleitung, miete, kurs, firma, bibliothek]


def _st(f, v):
    s = f["st"] % v
    s = re.sub(r"in den / ins / auf den (\w+)", lambda m: {"Zoo": "in den Zoo", "Museum": "ins Museum", "Bauernhof": "auf den Bauernhof",
                                                          "Kletterpark": "in den Kletterpark", "Schwimmbad": "ins Schwimmbad"}[m.group(1)], s)
    s = re.sub(r"in der / am (\S+)", lambda m: ("am " if m.group(1) in ("Marktplatz", "Rathausplatz") else "in der ") + m.group(1), s)
    s = s.replace("in der Marktplatz", "am Marktplatz")
    return s[:1].upper() + s[1:]


def facts_maker(scens, kinds=(3, 2, 1)):
    def mk(R, lv):
        sc = R.choice(scens)
        r = sc(R)
        if not r:
            return None
        t, facts = r
        pt = plain(t)
        for f in facts:
            f["alts"] = [a for a in f["alts"] if a != f["a"] and (f["keep"] or a not in pt)]
        kind = R.choices(["q", "true", "false"], weights=kinds)[0]
        head = text(t) + " "
        if kind == "q":
            f = R.choice([f for f in facts if len(f["alts"]) >= 3])
            return mc(head + f["q"], f["a"], near(R, f["a"], f["alts"]), "Im Text steht: " + _st(f, f["a"]))
        if kind == "true":
            f = R.choice(facts)
            good = _st(f, f["a"])
            bad = [_st(g, a) for g in facts if g is not f for a in g["alts"]]
            bad += [_st(f, a) for a in f["alts"][:2]]
            return mc(head + "Was steht im Text?", good, near(R, good, bad), "Richtig ist: „%s“" % good)
        f = R.choice([f for f in facts if f["alts"]])
        wrong = _st(f, R.choice(f["alts"]))
        goods = [_st(g, g["a"]) for g in facts if g is not f]
        if len(goods) < 3:
            return None
        return mc(head + "Was steht <b>nicht</b> im Text?", wrong, near(R, wrong, goods),
                  "Im Text steht nicht „%s“, sondern: „%s“" % (wrong, _st(f, f["a"])))
    return mk
