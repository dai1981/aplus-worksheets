# -*- coding: utf-8 -*-
"""Lesen: Wegweiser, Informationstafeln und Kursprogramme (DTZ Lesen Teil 1 style)."""
from de_b1_c import mc, table, WD, hm, span

FLOORS = ["Untergeschoss", "Erdgeschoss", "1. Stock", "2. Stock", "3. Stock", "4. Stock", "5. Stock"]

KAUF = [
    ("Damenmode", ["ein Kleid für Ihre Mutter kaufen", "eine Bluse für Ihre Frau kaufen", "einen Rock für Ihre Schwester kaufen"]),
    ("Herrenmode", ["ein Hemd für Ihren Vater kaufen", "einen Anzug für Ihren Mann kaufen", "eine Krawatte für Ihren Bruder kaufen"]),
    ("Kindermode", ["eine Winterjacke für Ihren Sohn kaufen", "Strumpfhosen für Ihre kleine Tochter kaufen"]),
    ("Schuhe", ["neue Sportschuhe kaufen", "Stiefel für den Winter kaufen", "Hausschuhe kaufen"]),
    ("Spielwaren", ["ein Puzzle für Ihre Nichte kaufen", "eine Puppe als Geschenk kaufen", "ein Brettspiel für die Familie kaufen"]),
    ("Sportartikel", ["einen Fußball kaufen", "eine Yogamatte kaufen", "einen Fahrradhelm kaufen", "Hanteln kaufen"]),
    ("Haushaltswaren", ["einen Kochtopf kaufen", "neue Teller und Tassen kaufen", "eine Bratpfanne kaufen"]),
    ("Elektrogeräte", ["einen Wasserkocher kaufen", "einen Staubsauger kaufen", "einen Föhn kaufen"]),
    ("Computer und Handys", ["ein Ladekabel für Ihr Handy kaufen", "einen Drucker kaufen", "eine Hülle für Ihr Tablet kaufen"]),
    ("Bücher und Schreibwaren", ["ein Wörterbuch kaufen", "Hefte und Stifte für die Schule kaufen", "einen Kalender kaufen"]),
    ("Lebensmittel", ["Obst und Gemüse kaufen", "Brot, Milch und Käse kaufen"]),
    ("Drogerie und Parfümerie", ["ein Parfüm kaufen", "eine Zahnbürste und Zahnpasta kaufen", "Shampoo kaufen"]),
    ("Uhren und Schmuck", ["eine Armbanduhr kaufen", "Ohrringe als Geschenk kaufen", "eine Batterie für Ihre Uhr wechseln lassen"]),
    ("Koffer und Taschen", ["einen Koffer für die Reise kaufen", "eine Handtasche kaufen", "einen Rucksack kaufen"]),
    ("Bettwaren und Handtücher", ["eine Bettdecke kaufen", "neue Handtücher kaufen", "ein Kopfkissen kaufen"]),
    ("Restaurant", ["zu Mittag essen", "mit Ihrer Familie etwas Warmes essen"]),
    ("Kundenservice", ["eine kaputte Ware umtauschen", "einen Gutschein kaufen", "eine Rechnung reklamieren"]),
    ("Fotoservice", ["Passfotos machen lassen", "Fotos vom Urlaub ausdrucken lassen"]),
    ("Reisebüro", ["eine Reise nach Spanien buchen", "Flugtickets kaufen"]),
    ("Schlüsseldienst", ["einen Schlüssel nachmachen lassen", "ein neues Türschloss kaufen"]),
    ("Gardinen und Teppiche", ["einen Teppich für das Wohnzimmer kaufen", "neue Vorhänge kaufen"]),
    ("Musikinstrumente", ["Saiten für Ihre Gitarre kaufen", "ein Keyboard für Ihre Tochter kaufen"]),
]

RATHAUS = [
    ("Bürgerbüro", ["sich nach dem Umzug in der neuen Wohnung anmelden", "einen neuen Personalausweis beantragen", "einen Reisepass beantragen"]),
    ("Standesamt", ["Ihre Hochzeit anmelden", "eine Geburtsurkunde für Ihr Baby bekommen"]),
    ("Ausländerbehörde", ["Ihren Aufenthaltstitel verlängern", "eine Arbeitserlaubnis beantragen"]),
    ("Kfz-Zulassungsstelle", ["Ihr Auto anmelden", "ein neues Kennzeichen für Ihr Auto bekommen"]),
    ("Wohngeldstelle", ["Wohngeld beantragen", "Fragen zu Ihrem Wohngeld klären"]),
    ("Kita-Büro", ["einen Platz im Kindergarten für Ihren Sohn suchen", "Ihre Tochter für die Kita anmelden"]),
    ("Fundbüro", ["Ihren verlorenen Schlüssel abholen", "eine gefundene Geldbörse abgeben"]),
    ("Stadtkasse", ["eine Rechnung der Stadt bar bezahlen", "die Hundesteuer bezahlen"]),
    ("Schulamt", ["Ihr Kind in der Grundschule anmelden", "Fragen zum Schulwechsel Ihres Kindes stellen"]),
    ("Ordnungsamt", ["ein Straßenfest anmelden", "einen Strafzettel für falsches Parken klären"]),
    ("Bauamt", ["eine Genehmigung für einen Anbau beantragen", "Fragen zu einer Garage auf Ihrem Grundstück stellen"]),
    ("Seniorenberatung", ["Hilfe für Ihre alte Mutter suchen", "Informationen über Pflegedienste bekommen"]),
]

CENTER = [
    ("Apotheke", ["ein Medikament gegen Husten holen", "Ihr Rezept einlösen"]),
    ("Optiker", ["eine neue Brille bestellen", "Kontaktlinsen kaufen"]),
    ("Friseur", ["sich die Haare schneiden lassen"]),
    ("Postfiliale", ["ein Paket abschicken", "Briefmarken kaufen"]),
    ("Bank", ["Geld abheben", "ein Konto eröffnen"]),
    ("Reinigung", ["einen Mantel reinigen lassen", "ein Hemd bügeln lassen"]),
    ("Bäckerei", ["Brötchen kaufen", "einen Geburtstagskuchen bestellen"]),
    ("Handyladen", ["einen neuen Handyvertrag abschließen", "Ihr kaputtes Handydisplay reparieren lassen"]),
    ("Blumenladen", ["einen Blumenstrauß kaufen", "Pflanzen für den Balkon kaufen"]),
    ("Schuhmacher", ["Ihre Schuhe reparieren lassen", "neue Absätze an Ihre Stiefel machen lassen"]),
    ("Buchhandlung", ["einen Roman kaufen", "ein Kinderbuch bestellen"]),
    ("Supermarkt", ["Lebensmittel für die Woche einkaufen", "Getränke für eine Party kaufen"]),
    ("Tierhandlung", ["Futter für Ihre Katze kaufen", "ein Spielzeug für Ihren Hund kaufen"]),
    ("Copyshop", ["Ihre Bewerbung ausdrucken", "Kopien von Ihren Zeugnissen machen"]),
    ("Arztpraxis", ["sich gegen Grippe impfen lassen", "einen Termin wegen Rückenschmerzen haben"]),
    ("Reisebüro", ["einen Urlaub in der Türkei buchen", "Bahntickets für eine lange Reise kaufen"]),
]

HOSP = [
    ("Notaufnahme", ["sich nach einem Unfall mit einer Wunde sofort behandeln lassen"]),
    ("Kinderklinik", ["Ihren kranken Sohn zur Untersuchung bringen", "Ihre kleine Tochter mit hohem Fieber untersuchen lassen"]),
    ("Geburtsstation", ["Ihre Schwester nach der Geburt ihres Babys besuchen"]),
    ("Radiologie", ["Ihren Arm röntgen lassen"]),
    ("Patientenaufnahme", ["sich für Ihre geplante Operation anmelden"]),
    ("Cafeteria", ["einen Kaffee trinken und ein Brötchen essen"]),
    ("Augenklinik", ["Ihre Augen untersuchen lassen"]),
    ("Physiotherapie", ["Übungen für Ihr Knie nach der Operation machen"]),
    ("Blutabnahme", ["sich Blut abnehmen lassen"]),
    ("Kiosk", ["eine Zeitung und Blumen für Ihren Opa kaufen"]),
]


def _board(R, items, n_floor, per):
    floors = sorted(R.sample(range(len(FLOORS)), n_floor))
    pick = R.sample(items, min(len(items), n_floor * per))
    rows, where = [], {}
    k = 0
    for f in floors:
        m = per if k + per <= len(pick) else len(pick) - k
        names = []
        for d in pick[k:k + m]:
            names.append(d[0])
            where[d[0]] = FLOORS[f]
        k += m
        if names:
            rows.append((FLOORS[f], ", ".join(names)))
    return rows[::-1], where, pick


def floor_maker(items, title):
    def mk(R, lv):
        nf = 4 + int(lv * 2.5)
        rows, where, pick = _board(R, items, nf, 2 + (lv > 0.5))
        d = R.choice(pick)
        need = R.choice(d[1])
        ans = where[d[0]]
        floors = [r[0] for r in rows if r[0] != ans]
        q = "<b>%s</b>%s Sie möchten %s. Wohin gehen Sie?" % (title, table(rows), need)
        return mc(q, ans, R.sample(floors, len(floors)), "Sie möchten %s. Dafür gehen Sie zu „%s“: %s." % (need, d[0], ans))
    return mk


def rathaus_maker(R, lv):
    n = 6 + int(lv * 4)
    offices = R.sample(RATHAUS, n)
    rows, room = [], {}
    used = set()
    for o in offices:
        while True:
            f = R.randint(0, 4)
            r = f * 100 + R.randint(1, 30)
            if r not in used:
                used.add(r)
                break
        room[o[0]] = (f, r)
    for o in sorted(offices, key=lambda x: room[x[0]][1]):
        f, r = room[o[0]]
        rows.append((o[0], "Zimmer %d" % r, "Erdgeschoss" if f == 0 else "%d. Stock" % f))
    o = R.choice(offices)
    need = R.choice(o[1])
    ans = "Zimmer %d" % room[o[0]][1]
    others = ["Zimmer %d" % room[x[0]][1] for x in offices if x is not o]
    q = "<b>Rathaus – Wegweiser</b>%s Sie möchten %s. Wohin gehen Sie?" % (table(rows, ["Amt", "Zimmer", "Etage"]), need)
    return mc(q, ans, R.sample(others, len(others)), "Sie möchten %s. Dafür ist das %s zuständig: %s." % (need, o[0], ans))


EBENE = ["Ebene −1", "Ebene 0", "Ebene 1", "Ebene 2", "Ebene 3"]


def center_maker(R, lv):
    n = 6 + int(lv * 5)
    shops = R.sample(CENTER, n)
    where = {s[0]: R.choice(EBENE) for s in shops}
    rows = []
    for e in EBENE[::-1]:
        names = [s[0] for s in shops if where[s[0]] == e]
        if names:
            rows.append((e, ", ".join(names)))
    if len(rows) < 4:
        return None
    s = R.choice(shops)
    need = R.choice(s[1])
    ans = where[s[0]]
    others = [r[0] for r in rows if r[0] != ans]
    q = "<b>Einkaufszentrum am Markt</b>%s Sie möchten %s. Wohin gehen Sie?" % (table(rows), need)
    return mc(q, ans, others, "Sie möchten %s. Das geht in diesem Geschäft: %s (%s)." % (need, s[0], ans))


def hosp_maker(R, lv):
    n = 6 + int(lv * 3)
    st = R.sample(HOSP, min(n, len(HOSP)))
    where = {}
    for s in st:
        where[s[0]] = "Haus %s, %s" % (R.choice("ABC"), R.choice(["Erdgeschoss", "1. Stock", "2. Stock", "3. Stock"]))
    if len(set(where.values())) < 4:
        return None
    rows = [(s[0], where[s[0]]) for s in st]
    s = R.choice(st)
    need = R.choice(s[1])
    ans = where[s[0]]
    others = list({where[x[0]] for x in st if where[x[0]] != ans})
    R.shuffle(others)
    q = "<b>Klinikum – Wegweiser</b>%s Sie möchten %s. Wohin gehen Sie?" % (table(rows, ["Bereich", "Ort"]), need)
    return mc(q, ans, others, "Für diesen Wunsch ist der Bereich „%s“ richtig. Er ist in %s." % (s[0], ans))


# ---------------------------------------------------------------- course programme (Volkshochschule)
COURSES = [("Spanisch", "einen Spanischkurs"), ("Englisch", "einen Englischkurs"), ("Kochen", "einen Kochkurs"),
           ("Computer", "einen Computerkurs"), ("Yoga", "einen Yogakurs"), ("Nähen", "einen Nähkurs"), ("Fotografie", "einen Fotokurs"),
           ("Tanzen", "einen Tanzkurs"), ("Gitarre", "einen Gitarrenkurs"), ("Schwimmen", "einen Schwimmkurs"), ("Deutsch B1", "einen Deutschkurs auf B1-Niveau"),
           ("Bewerbungstraining", "ein Bewerbungstraining"), ("Erste Hilfe", "einen Erste-Hilfe-Kurs")]
TIMES = [("vormittags", 9, 12), ("nachmittags", 14, 17), ("abends", 18, 21)]


def vhs_maker(R, lv):
    subj, subj_txt = R.choice(COURSES)
    days = R.sample(WD[:6], 4)
    when = [R.choice(TIMES) for _ in range(4)]
    # exactly one matches day-part and weekday constraint
    tgt = 0
    rows = []
    pick_time = when[tgt]
    for i in range(4):
        rows.append([subj if i < 3 else R.choice([c[0] for c in COURSES if c[0] != subj]), days[i], when[i]])
    # constraint: the person can only on certain time of day, and not on some day
    constraint = R.choice(["tod", "day"])
    rooms = R.sample(range(101, 320), 4)
    if constraint == "tod":
        part = pick_time[0]
        for i in (1, 2):
            if rows[i][2][0] == part:
                rows[i][2] = R.choice([t for t in TIMES if t[0] != part])
        need = "Sie möchten %s machen. Sie haben nur %s Zeit." % (subj_txt, part)
        why = "Nur dieser %s-Kurs findet %s statt." % (subj, part)
    else:
        d = days[tgt]
        need = "Sie möchten %s machen. Sie haben nur am %s Zeit." % (subj_txt, d)
        why = "Nur dieser %s-Kurs ist am %s." % (subj, d)
    tab = []
    order = list(range(4))
    R.shuffle(order)
    for i in order:
        c, d, t = rows[i]
        h = R.randint(t[1], t[2] - 2)
        tab.append((c, d, span(h, h + 2), "Raum %d" % rooms[i]))
    ans = "Raum %d" % rooms[tgt]
    others = ["Raum %d" % rooms[i] for i in range(1, 4)]
    q = "<b>Volkshochschule – Kursprogramm</b>%s %s In welchen Raum gehen Sie?" % (table(tab, ["Kurs", "Tag", "Zeit", "Raum"]), need)
    return mc(q, ans, others, why + " Er ist in %s." % ans)


# ---------------------------------------------------------------- opening hours
OPEN = [("Bürgerbüro", "Termine ohne Anmeldung"), ("Stadtbibliothek", "Ausleihe"), ("Arztpraxis Dr. %s", "Sprechstunde"),
        ("Jobcenter", "Beratung"), ("Wertstoffhof", "Annahme von Sperrmüll"), ("Schwimmbad", "Frühschwimmen")]


def hours_maker(R, lv):
    place, what = R.choice(OPEN)
    if "%s" in place:
        place = place % R.choice(["Becker", "Yilmaz", "Weber", "Novak", "Schulz", "Haddad"])
    days = WD[:6]
    rows, open_ = [], {}
    for d in days:
        if R.random() < 0.25 and d != "Montag":
            rows.append((d, "geschlossen"))
            open_[d] = None
        else:
            a = R.randint(7, 10)
            b = R.randint(12, 14) if R.random() < 0.5 else R.randint(16, 19)
            rows.append((d, span(a, b)))
            open_[d] = (a, b)
    kind = R.randint(0, 2)
    od = [d for d in days if open_[d]]
    cd = [d for d in days if not open_[d]]
    if kind == 0 and cd:
        ans = cd[0]
        q = "An welchem Tag ist hier geschlossen?"
        wr = R.sample(od, len(od))
        e = "Am %s steht „geschlossen“." % ans
    elif kind == 1:
        late = [d for d in od if open_[d][1] >= 17]
        early = [d for d in od if open_[d][1] < 17]
        if not late or len(early) < 3:
            return None
        ans = R.choice(late)
        q = "Sie arbeiten bis 16 Uhr. An welchem Tag können Sie nach der Arbeit kommen?"
        wr = R.sample(early, len(early))
        e = "Am %s ist bis %s geöffnet." % (ans, hm(open_[ans][1]))
    else:
        d = R.choice(od)
        a, b = open_[d]
        ans = span(a, b)
        q = "Wann können Sie am %s kommen?" % d
        wr = [span(x, y) for x, y in sorted({open_[x] for x in od if open_[x] != (a, b)})] + [span(a + 1, b - 1), span(a, b + 2)]
        R.shuffle(wr)
        e = "Am %s: %s." % (d, ans)
    return mc("<b>%s – Öffnungszeiten (%s)</b>%s %s" % (place, what, table(rows), q), ans, wr, e)


MAKERS = dict(kaufhaus=floor_maker(KAUF, "Kaufhaus Zentrum – Wegweiser"), rathaus=rathaus_maker, center=center_maker,
              hosp=hosp_maker, vhs=vhs_maker, hours=hours_maker)
