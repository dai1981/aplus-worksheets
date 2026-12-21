# -*- coding: utf-8 -*-
"""Lesen: Anzeigen zuordnen (DTZ Lesen Teil 2, Goethe B1 Lesen Teil 3 style).
Each question shows 3 or 4 short ads; exactly one fits the person's wishes (or none)."""
from de_b1_c import mc, MON, WD, eur, CITY

PART = ["Bahnhofsnähe", "Stadtrand", "Altstadt", "Nähe Park"]


def _wohnung():
    def gen(R):
        return dict(z=R.randint(1, 4), m=R.randrange(380, 1450, 10), bal=R.random() < 0.5, tier=R.random() < 0.5,
                    ab=R.randint(0, 11), et=R.randint(0, 5), lift=R.random() < 0.4, lage=R.choice(PART))
    needs = [
        ("Ihre Familie braucht mindestens drei Zimmer.", lambda a: a["z"] >= 3, lambda R, a: a.update(z=R.randint(1, 2))),
        ("Sie suchen eine kleine Wohnung mit höchstens zwei Zimmern.", lambda a: a["z"] <= 2, lambda R, a: a.update(z=R.randint(3, 4))),
        ("Sie möchten im Sommer draußen sitzen.", lambda a: a["bal"], lambda R, a: a.update(bal=False)),
        ("Sie haben eine Katze.", lambda a: a["tier"], lambda R, a: a.update(tier=False)),
        ("Ihr Vater wohnt bei Ihnen und kann keine Treppen steigen.", lambda a: a["et"] == 0 or a["lift"],
         lambda R, a: a.update(et=R.randint(1, 5), lift=False)),
        ("Sie fahren jeden Tag mit dem Zug zur Arbeit und möchten nahe am Bahnhof wohnen.", lambda a: a["lage"] == "Bahnhofsnähe",
         lambda R, a: a.update(lage=R.choice(PART[1:]))),
    ]

    def need_price(R, tgt):
        n = (tgt["m"] // 50 + 1) * 50
        return ("Sie können höchstens %s im Monat (warm) bezahlen." % eur(n), lambda a, n=n: a["m"] <= n,
                lambda R, a, n=n: a.update(m=n + R.randrange(30, 300, 10)))

    def need_date(R, tgt):
        mo = tgt["ab"]
        return ("Sie müssen spätestens am 1. %s einziehen." % MON[mo], lambda a, mo=mo: a["ab"] <= mo,
                lambda R, a, mo=mo: a.update(ab=mo + R.randint(1, 3)) if mo < 11 else None)

    def render(a):
        et = "Erdgeschoss" if a["et"] == 0 else "%d. Stock%s" % (a["et"], " mit Aufzug" if a["lift"] else ", kein Aufzug")
        return "%d-Zimmer-Wohnung, %s, %s, %s. Frei ab 1. %s. %s warm. %s." % (
            a["z"], et, a["lage"], "mit Balkon" if a["bal"] else "ohne Balkon", MON[min(a["ab"], 11)], eur(a["m"]),
            "Haustiere erlaubt" if a["tier"] else "Keine Haustiere")
    return dict(intro="Sie suchen eine neue Wohnung.", gen=gen, needs=needs, dyn=[need_price, need_date], render=render, what="Wohnung")


JOBS = [("Küche", "Küchenhilfe im Restaurant", "Sie haben schon in einer Küche gearbeitet und möchten wieder in einer Küche arbeiten."),
        ("Lager", "Lagerhelfer/in", "Sie möchten in einem Lager arbeiten."),
        ("Reinigung", "Reinigungskraft für Büros", "Sie möchten als Reinigungskraft arbeiten."),
        ("Verkauf", "Verkäufer/in im Supermarkt", "Sie möchten im Verkauf arbeiten."),
        ("Pflege", "Pflegehelfer/in im Seniorenheim", "Sie möchten alten Menschen helfen."),
        ("Fahrer", "Fahrer/in für Paketdienst", "Sie fahren gern Auto und möchten als Fahrer/in arbeiten.")]
ZEIT = ["Vollzeit", "Teilzeit, nur vormittags", "Teilzeit, nur nachmittags", "nur am Wochenende", "Nachtschicht"]


def _job():
    def gen(R):
        j = R.choice(JOBS)
        return dict(j=j[0], jt=j[1], zeit=R.choice(ZEIT), fs=R.random() < 0.5 if j[0] != "Fahrer" else True,
                    de=R.choice(["A2", "B1", "B2"]), lohn=R.randrange(13, 19) + R.choice([0, 0.5]), firma=R.choice(["Sonnenhof", "Nordstern", "Lindner", "Becker & Sohn", "Stadtmitte", "Hansa", "Grünwald"]))

    def need_job(R, tgt):
        j = [x for x in JOBS if x[0] == tgt["j"]][0]
        return (j[2], lambda a, k=j[0]: a["j"] == k, lambda R, a, k=j[0]: _set_job(R, a, k))

    def need_zeit(R, tgt):
        z = tgt["zeit"]
        txt = {"Vollzeit": "Sie möchten Vollzeit arbeiten.", "Teilzeit, nur vormittags": "Sie können nur vormittags arbeiten, weil Ihre Kinder nachmittags zu Hause sind.",
               "Teilzeit, nur nachmittags": "Sie können nur nachmittags arbeiten, weil Sie vormittags einen Deutschkurs besuchen.",
               "nur am Wochenende": "Sie studieren und können nur am Wochenende arbeiten.", "Nachtschicht": "Sie möchten nachts arbeiten."}[z]
        return (txt, lambda a, z=z: a["zeit"] == z, lambda R, a, z=z: a.update(zeit=R.choice([x for x in ZEIT if x != z])))

    def need_de(R, tgt):
        if tgt["de"] != "A2":
            return None
        return ("Ihr Deutsch ist noch auf A2-Niveau.", lambda a: a["de"] == "A2", lambda R, a: a.update(de=R.choice(["B1", "B2"])))

    def need_fs(R, tgt):
        if tgt["fs"]:
            return None
        return ("Sie haben keinen Führerschein.", lambda a: not a["fs"], lambda R, a: a.update(fs=True))

    def need_lohn(R, tgt):
        n = int(tgt["lohn"])
        return ("Sie möchten mindestens %s pro Stunde verdienen." % eur(n), lambda a, n=n: a["lohn"] >= n,
                lambda R, a, n=n: a.update(lohn=n - R.randint(1, 2)))

    def render(a):
        return "Firma %s sucht %s, %s. %s. Deutschkenntnisse %s. %s pro Stunde. Bewerbung per E-Mail." % (
            a["firma"], a["jt"], a["zeit"], "Führerschein Klasse B nötig" if a["fs"] else "Kein Führerschein nötig", a["de"], eur(a["lohn"]))
    return dict(intro="Sie suchen eine Arbeitsstelle.", gen=gen, needs=[], dyn=[need_job, need_zeit, need_de, need_fs, need_lohn], render=render, what="Stelle")


def _set_job(R, a, k):
    j = R.choice([x for x in JOBS if x[0] != k])
    a.update(j=j[0], jt=j[1])
    if j[0] == "Fahrer":
        a["fs"] = True


def _kurs():
    def gen(R):
        return dict(n=R.choice(["A1", "A2", "B1", "B2"]), t=R.choice(["vormittags", "abends", "samstags"]), kb=R.random() < 0.5,
                    p=R.randrange(60, 400, 10), o=R.choice(["Volkshochschule Mitte", "Sprachschule Lingua", "Bildungszentrum Nord", "Familienzentrum Süd"]))

    def need_n(R, tgt):
        prev = {"A1": "Sie sprechen noch kein Deutsch.", "A2": "Sie haben den A1-Kurs schon gemacht.",
                "B1": "Sie haben schon das Zertifikat A2 und möchten B1 lernen.", "B2": "Sie haben schon B1 und möchten weiterlernen."}[tgt["n"]]
        return (prev, lambda a, n=tgt["n"]: a["n"] == n, lambda R, a, n=tgt["n"]: a.update(n=R.choice([x for x in ("A1", "A2", "B1", "B2") if x != n])))

    def need_t(R, tgt):
        if tgt["t"] == "vormittags":
            return ("Sie arbeiten nachmittags und abends.", lambda a: a["t"] == "vormittags", lambda R, a: a.update(t=R.choice(["abends", "samstags"])))
        if tgt["t"] == "abends":
            return ("Sie arbeiten von Montag bis Freitag tagsüber und am Wochenende besuchen Sie Ihre Familie.", lambda a: a["t"] == "abends",
                    lambda R, a: a.update(t=R.choice(["vormittags", "samstags"])))
        return ("Sie haben nur am Wochenende Zeit.", lambda a: a["t"] == "samstags", lambda R, a: a.update(t=R.choice(["vormittags", "abends"])))

    def need_kb(R, tgt):
        if not tgt["kb"]:
            return None
        return ("Sie haben ein kleines Kind und niemand kann es während des Kurses betreuen.", lambda a: a["kb"], lambda R, a: a.update(kb=False))

    def need_p(R, tgt):
        n = (tgt["p"] // 50 + 1) * 50
        return ("Der Kurs darf höchstens %s kosten." % eur(n), lambda a, n=n: a["p"] <= n, lambda R, a, n=n: a.update(p=n + R.randrange(20, 150, 10)))

    def render(a):
        return "%s: Deutschkurs %s, %s. %s. Kosten: %s." % (a["o"], a["n"], {"vormittags": "Mo–Fr 9:00–12:00 Uhr", "abends": "Mo–Do 18:00–20:30 Uhr", "samstags": "Sa 9:00–15:00 Uhr"}[a["t"]],
                                                         "Mit Kinderbetreuung" if a["kb"] else "Keine Kinderbetreuung", eur(a["p"]))
    return dict(intro="Sie suchen einen Deutschkurs.", gen=gen, needs=[], dyn=[need_n, need_t, need_kb, need_p], render=render, what="Kurs")


ITEMS = [("Kinderwagen", "einen Kinderwagen"), ("Fahrrad", "ein Fahrrad"), ("Kühlschrank", "einen Kühlschrank"), ("Sofa", "ein Sofa"),
         ("Waschmaschine", "eine Waschmaschine"), ("Schreibtisch", "einen Schreibtisch"), ("Kinderbett", "ein Kinderbett"),
         ("Fernseher", "einen Fernseher"), ("Laptop", "einen Laptop"), ("Kleiderschrank", "einen Kleiderschrank"), ("Esstisch mit vier Stühlen", "einen Esstisch mit Stühlen")]


def _verkauf():
    def gen(R):
        i = R.choice(ITEMS)
        return dict(i=i[0], ia=i[1], p=R.randrange(20, 400, 5), lief=R.random() < 0.5, zu=R.choice(["wie neu", "gut erhalten", "defekt, für Bastler"]))

    def need_i(R, tgt):
        ia = tgt["ia"]
        return ("Sie suchen %s." % ia, lambda a, i=tgt["i"]: a["i"] == i, lambda R, a, i=tgt["i"]: _set_item(R, a, i))

    def need_p(R, tgt):
        n = (tgt["p"] // 25 + 1) * 25
        return ("Sie möchten höchstens %s bezahlen." % eur(n), lambda a, n=n: a["p"] <= n, lambda R, a, n=n: a.update(p=n + R.randrange(10, 120, 5)))

    def need_l(R, tgt):
        if not tgt["lief"]:
            return None
        return ("Sie haben kein Auto und können nichts abholen.", lambda a: a["lief"], lambda R, a: a.update(lief=False))

    def need_z(R, tgt):
        if tgt["zu"].startswith("defekt"):
            return None
        return ("Es muss sofort funktionieren.", lambda a: not a["zu"].startswith("defekt"), lambda R, a: a.update(zu="defekt, für Bastler"))

    def render(a):
        return "Verkaufe %s, %s. Preis: %s. %s. Tel. nach 18 Uhr." % (a["i"], a["zu"], eur(a["p"]), "Lieferung möglich" if a["lief"] else "Nur Abholung")
    return dict(intro="Sie möchten etwas Gebrauchtes kaufen.", gen=gen, needs=[], dyn=[need_i, need_p, need_l, need_z], render=render, what="Angebot")


def _set_item(R, a, i):
    x = R.choice([y for y in ITEMS if y[0] != i])
    a.update(i=x[0], ia=x[1])


ACT = [("Schwimmkurs", "Ihr Kind möchte schwimmen lernen."), ("Fußballtraining", "Ihr Kind möchte Fußball spielen."),
       ("Malkurs", "Ihr Kind malt sehr gern."), ("Gitarrenunterricht", "Ihr Kind möchte Gitarre lernen."),
       ("Theatergruppe", "Ihr Kind möchte Theater spielen."), ("Tanzkurs", "Ihr Kind tanzt gern.")]
AGES = [(3, 5), (6, 9), (8, 12), (10, 14), (12, 16)]


def _kinder():
    def gen(R):
        a = R.choice(ACT)
        return dict(a=a[0], ag=R.choice(AGES), d=R.choice(WD[:6]), p=R.choice([0, 0, 15, 20, 25, 30, 40]), o=R.choice(["Jugendzentrum", "Sportverein", "Musikschule", "Familienzentrum", "Gemeindehaus"]))

    def need_a(R, tgt):
        t = [x for x in ACT if x[0] == tgt["a"]][0][1]
        return (t, lambda a, k=tgt["a"]: a["a"] == k, lambda R, a, k=tgt["a"]: a.update(a=R.choice([x[0] for x in ACT if x[0] != k])))

    def need_age(R, tgt):
        lo, hi = tgt["ag"]
        age = R.randint(lo, hi)
        return ("Ihr Kind ist %d Jahre alt." % age, lambda a, x=age: a["ag"][0] <= x <= a["ag"][1],
                lambda R, a, x=age: a.update(ag=R.choice([g for g in AGES if not g[0] <= x <= g[1]])))

    def need_d(R, tgt):
        return ("Ihr Kind hat nur am %s Zeit." % tgt["d"], lambda a, d=tgt["d"]: a["d"] == d, lambda R, a, d=tgt["d"]: a.update(d=R.choice([x for x in WD[:6] if x != d])))

    def need_p(R, tgt):
        if tgt["p"]:
            return None
        return ("Das Angebot soll nichts kosten.", lambda a: a["p"] == 0, lambda R, a: a.update(p=R.choice([15, 20, 25, 30])))

    def render(a):
        return "%s im %s für Kinder von %d bis %d Jahren, jeden %s, 16:00–17:30 Uhr. %s." % (
            a["a"], a["o"], a["ag"][0], a["ag"][1], a["d"], "Kostenlos" if not a["p"] else "%s im Monat" % eur(a["p"]))
    return dict(intro="Sie suchen ein Freizeitangebot für Ihr Kind.", gen=gen, needs=[], dyn=[need_a, need_age, need_d, need_p], render=render, what="Angebot")


FACH = ["Mathe", "Deutsch", "Englisch", "Physik"]


def _nachhilfe():
    def gen(R):
        lo = R.choice([1, 3, 5, 7, 9])
        return dict(f=R.choice(FACH), kl=(lo, lo + 3), haus=R.random() < 0.5, p=R.randrange(12, 30), on=R.random() < 0.3)

    def need_f(R, tgt):
        return ("Ihr Sohn hat Probleme in %s." % tgt["f"], lambda a, f=tgt["f"]: a["f"] == f, lambda R, a, f=tgt["f"]: a.update(f=R.choice([x for x in FACH if x != f])))

    def need_kl(R, tgt):
        k = R.randint(*tgt["kl"])
        return ("Er geht in die %d. Klasse." % k, lambda a, k=k: a["kl"][0] <= k <= a["kl"][1],
                lambda R, a, k=k: a.update(kl=R.choice([(lo, lo + 3) for lo in (1, 3, 5, 7, 9) if not lo <= k <= lo + 3])))

    def need_h(R, tgt):
        if not tgt["haus"]:
            return None
        return ("Die Nachhilfe soll bei Ihnen zu Hause stattfinden.", lambda a: a["haus"], lambda R, a: a.update(haus=False))

    def need_p(R, tgt):
        n = tgt["p"] + R.randint(0, 3)
        return ("Sie möchten höchstens %s pro Stunde zahlen." % eur(n), lambda a, n=n: a["p"] <= n, lambda R, a, n=n: a.update(p=n + R.randint(2, 8)))

    def render(a):
        return "Nachhilfe in %s für die Klassen %d bis %d. %s. %s pro Stunde." % (a["f"], a["kl"][0], a["kl"][1],
                                                                                "Ich komme zu Ihnen nach Hause" if a["haus"] else "Unterricht in meiner Wohnung", eur(a["p"]))
    return dict(intro="Sie suchen Nachhilfe für Ihren Sohn.", gen=gen, needs=[], dyn=[need_f, need_kl, need_h, need_p], render=render, what="Angebot")


CATS = {"wohnung": _wohnung(), "job": _job(), "kurs": _kurs(), "verkauf": _verkauf(), "kinder": _kinder(), "nachhilfe": _nachhilfe()}
L = "ABCD"


def ads_maker(cats):
    def mk(R, lv):
        C = CATS[R.choice(cats)]
        tgt = C["gen"](R)
        cand = list(C["needs"]) + [x for x in (f(R, tgt) for f in C["dyn"]) if x]
        cand = [c for c in cand if c[1](tgt)]
        k = 2 if lv < 0.35 else 3
        if len(cand) < k:
            return None
        nd = R.sample(cand, k)
        none = R.random() < 0.18
        nads = 3 if none or R.random() < 0.3 else 4
        ads = []
        if not none:
            ads.append(dict(tgt))
        for i in range(nads - len(ads)):
            a = None
            for _ in range(40):           # a different ad that fits first ...
                b = C["gen"](R)
                if all(n[1](b) for n in nd):
                    a = b
                    break
            if a is None:
                a = dict(tgt)
            bad = nd[i % k] if not none or i < k else R.choice(nd)
            bad[2](R, a)
            if bad[1](a) or all(n[1](a) for n in nd):
                return None
            ads.append(a)
        R.shuffle(ads)
        fits = [i for i, a in enumerate(ads) if all(n[1](a) for n in nd)]
        if len(fits) != (0 if none else 1):
            return None
        rows = "".join("<p><b>%s</b> %s</p>" % (L[i], C["render"](a)) for i, a in enumerate(ads))
        q = "%s %s Welche Anzeige passt?<span class='pas'>%s</span>" % (C["intro"], " ".join(n[0] for n in nd), rows)
        if none:
            ans = "Keine Anzeige passt."
            wr = ["Anzeige %s" % L[i] for i in range(nads)]
            e = "Jede Anzeige passt in einem Punkt nicht. " + " ".join("%s: %s" % (L[i], _why(nd, a)) for i, a in enumerate(ads))
        else:
            ans = "Anzeige %s" % L[fits[0]]
            wr = ["Anzeige %s" % L[i] for i in range(nads) if i != fits[0]] + (["Keine Anzeige passt."] if nads == 3 else [])
            e = "Nur %s passt zu allen Wünschen. " % ans + " ".join("%s: %s" % (L[i], _why(nd, a)) for i, a in enumerate(ads) if i != fits[0])
        return mc(q, ans, wr, e)
    return mk


def _why(nd, a):
    for n in nd:
        if not n[1](a):
            return "passt nicht zu „%s“." % n[0].rstrip(".")
    return "passt."
