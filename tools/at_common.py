# -*- coding: utf-8 -*-
"""
Österreich の共通部品。
・単元は Deutschland の生成スクリプトを新しい seed で動かし、書き出す直前（write_unit）で受け取って
  österreichisch に直して content/at/... に書く（at_text）。数・€・コンマ・ß・Malpunkt はドイツと同じ。
・語: Jänner, Volksschule, Weckerl, Marille, Topfen, Karfiol, Kasten, Stiege, Schularbeit, Matura, Mistkübel, Gehsteig …
・学年: schulstufe-1〜12（1.–4. Klasse Volksschule, 1.–4. Klasse Mittelschule/AHS, 5.–8. Klasse AHS）
・LEAKS（Deutschland の制度・地名）が残る問題は作り直し、本文・FAQ に残ると止まる
"""
import re
import de_common as D
import ws_common

UPDATED = "2026-12-08"
NB = " "

GNAME = {1: "1. Klasse Volksschule", 2: "2. Klasse Volksschule", 3: "3. Klasse Volksschule", 4: "4. Klasse Volksschule",
         5: "1. Klasse Mittelschule/AHS", 6: "2. Klasse Mittelschule/AHS", 7: "3. Klasse Mittelschule/AHS", 8: "4. Klasse Mittelschule/AHS",
         9: "5. Klasse AHS", 10: "6. Klasse AHS", 11: "7. Klasse AHS", 12: "8. Klasse AHS"}


def kl(s):
    """Schulstufe → „3. Klasse“ (in der Schule übliche Klasse)"""
    return "%d. Klasse" % (s if s <= 4 else s - 4)


# Österreichische Namen (Kids)
D.GIRLS[:] = ["Anna", "Lena", "Marie", "Emilia", "Laura", "Sophie", "Valentina", "Hannah", "Leonie", "Johanna", "Magdalena", "Theresa", "Katharina", "Lea"]
D.BOYS[:] = ["Lukas", "Jakob", "Maximilian", "Elias", "David", "Tobias", "Felix", "Paul", "Florian", "Simon", "Sebastian", "Valentin", "Moritz", "Leon"]

CITIES = {"Berlin": "Wien", "Hamburg": "Graz", "München": "Linz", "Köln": "Salzburg", "Frankfurt": "Innsbruck", "Stuttgart": "Klagenfurt",
          "Dresden": "Villach", "Leipzig": "Wels", "Bremen": "St. Pölten", "Hannover": "Dornbirn", "Kassel": "Steyr", "Fulda": "Feldkirch",
          "Augsburg": "Bregenz", "Ulm": "Leoben", "Mannheim": "Krems", "Nürnberg": "Wiener Neustadt", "Düsseldorf": "Baden",
          "Dortmund": "Wolfsberg", "Bonn": "Eisenstadt", "Mainz": "Amstetten", "Kiel": "Lustenau", "Potsdam": "Mödling",
          "Rostock": "Hallein", "Erfurt": "Kufstein", "Magdeburg": "Traun", "Duisburg": "Schwechat", "Essen": "Spittal",
          "Bayern": "Tirol", "Sachsen": "Steiermark", "Hessen": "Kärnten", "Thüringen": "Vorarlberg", "Freiburg": "Bludenz",
          "Heidelberg": "Hallstatt", "Regensburg": "Gmunden", "Würzburg": "Zwettl", "Lübeck": "Bad Ischl", "Münster": "Melk"}
_CITY_RE = re.compile(r"\b(%s)\b" % "|".join(sorted(CITIES, key=len, reverse=True)))

WORDS = [
    (r"\bdeutschen Grundschul", "österreichischen Volksschul"), (r"\bIn den meisten Bundesländern ", "Meist "),
    (r"\bIn vielen Bundesländern ", "Oft "), (r"\bJe nach Bundesland ", "Je nach Schule "),
    (r"\bvom Bundesland und vom Schulbuch", "von der Schule und vom Schulbuch"), (r"\bManche Bundesländer nehmen", "Manche Schulbücher nehmen"),
    (r"\bJanuar\b", "Jänner"), (r"\bGrundschul", "Volksschul"), (r"\bgrundschul", "volksschul"),
    (r"\bBrötchen\b", "Weckerl"), (r"\bAprikose(n?)\b", r"Marille\1"), (r"\bQuark\b", "Topfen"), (r"\bBlumenkohl\b", "Karfiol"),
    (r"\bKleiderschr[aä]nk", "Kleiderkast"), (r"\bSchrank\b", "Kasten"), (r"\bSchränke(n?)\b", r"Kästen"),
    (r"\bTreppe(n?)\b", r"Stiege\1"), (r"\bTreppenstufe", "Stiegenstufe"),
    (r"\bKlassenarbeit", "Schularbeit"), (r"\bKlausur", "Schularbeit"), (r"\bJohannisbeere", "Ribisel"),
    (r"\bMülleimer", "Mistkübel"), (r"\bBürgersteig", "Gehsteig"), (r"\bKita\b", "Kindergarten"), (r"\bSonnabend", "Samstag"),
    (r"\bMetzger", "Fleischhauer"), (r"\bPfennigabsatz", "Stöckelabsatz"), (r"\bPfennigabsätz", "Stöckelabsätz"), (r"\bPflaume(n?)\b", r"Zwetschke\1"),
    (r"\bdas Abitur\b", "die Matura"), (r"\bim Abitur\b", "bei der Matura"), (r"\bzum Abitur\b", "zur Matura"), (r"\bdes Abiturs\b", "der Matura"),
    (r"\bAbiturprüfung", "Reifeprüfung"), (r"\bAbitur\b", "Matura"), (r"\bAbiturient", "Maturant"),
    (r"\bKMK-Bildungsstandards?\b", "Lehrplan"), (r"\bBildungsstandards\b", "Lehrplan"),
    (r"\b(Realschule|Hauptschule|Gesamtschule)", "Mittelschule"),
    (r"Notendurchschnitt in Punkten", "Notendurchschnitt"),
    (r"\bMathe-Arbeitsbl", "Mathematik-Arbeitsbl"), (r"\bBerliner\b", "Krapfen"),
    (r"In Deutschland gilt meist 19[\s\u00a0]%[\s\u00a0]Mehrwertsteuer, für Lebensmittel 7[\s\u00a0]%",
     "In Österreich gilt meist 20\u00a0% Umsatzsteuer (Mehrwertsteuer), für Lebensmittel 10\u00a0%"),
    (r"Wie hoch ist die Mehrwertsteuer in Deutschland\?", "Wie hoch ist die Mehrwertsteuer in Österreich?"),
    (r"Der normale Satz ist 19[\s\u00a0]%, für Lebensmittel und Bücher gilt meist 7[\s\u00a0]%",
     "Der Normalsatz ist 20\u00a0%, für Lebensmittel und Bücher gilt meist 10\u00a0%"),
    (r"\bman in Deutschland\b", "man in Österreich"), (r"\b([Ii])n Deutschland (schreibt|nutzt|benutzt|verwendet)", r"\1n Österreich \2"),
    (r"(Koordinaten|geteilt|für geteilt) in Deutschland\?", r"\1 in Österreich?"),
]
LEAKS = ["Deutschland", "deutschen Bundesl", "16 Bundesl", "Bundesrepublik", "KMK", "Abitur", "Kita", "Sonnabend", "Pfennig",
         "Nordsee", "Ostsee", "Note 6", "ungenügend", "Notenpunkte", "Klausur", "19 %", "19%", "Grundschul", "Brötchen",
         "Brandenburg", "Niedersachsen", "Nordrhein", "Westfalen", "Schleswig", "Mecklenburg", "Saarland", "Rheinland", "Pfalz",
         "Baden-Württemberg", "Ruhrgebiet", "Bodensee-Region", "Hamburg", "Berlin", "Bremen", "Mehrwertsteuer von 7",
         "Realschul", "Hauptschul", "Gesamtschul", "Qualifikationsphase", "Einführungsphase", "Leistungskurs", "Grundkurs"]


def _klasse(s, src, dst):
    """„Klasse N“ der Quelle (Deutschland, Klasse src) → österreichische Klasse (Schulstufe dst)"""
    pre = {"in": "in der ", "In": "In der ", "ab": "ab der ", "Ab": "Ab der ", "für": "für die ", "Für": "Für die ", "bis": "bis zur ", "Bis": "Bis zur "}

    def f(m):
        n = int(m.group(2))
        return pre.get(m.group(1), "") + kl(min(dst if n == src else n, 12))
    s = re.sub(r"\bKlasse (\d+)([a-e])\b", lambda m: "Klasse %d%s" % ((lambda n: n if n <= 4 else n - 4)(min(dst if int(m.group(1)) == src else int(m.group(1)), 12)), m.group(2)), s)
    s = re.sub(r"\b(?:(in|In|ab|Ab|für|Für|bis|Bis) )?Klasse (\d+)(?![\d–a-zA-Z-])", f, s)
    s = re.sub(r"\bKlassen (\d+)[–-](\d+)\b", lambda m: "Schulstufen %s–%s" % (m.group(1), m.group(2)), s)
    return s


def _node(s, src, dst):
    for a, b in WORDS:
        s = re.sub(a, b, s)
    s = _CITY_RE.sub(lambda m: CITIES[m.group(1)], s)
    s = _klasse(s, src, dst)
    return s


SRC, DST = 3, 3     # aktuelle Quelle / Ziel (für „Klasse N“)


def at_text(s, src=None, dst=None):
    if not isinstance(s, str):
        return s
    src = SRC if src is None else src
    dst = DST if dst is None else dst
    parts = re.split(r"(<[^>]*>)", s)
    out = []
    for p in parts:
        if p.startswith("<"):
            p = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % _node(m.group(1), src, dst).replace("'", "’"), p)
            out.append(p)
        else:
            out.append(_node(p, src, dst))
    return "".join(out)


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS if w in t]


DEBUG = []


def vat_leak(t):
    return "Mehrwertsteuer" in t and re.search(r"\b(19|7)[\s\u00a0]?%|\b1,19\b|\b1,07\b", re.sub(r"<[^>]*>", " ", t))


def item_ok(it):
    blob = it["q"] + " " + " ".join(it["c"]) + " " + it["e"]
    lk = leak(blob) + (["MwSt"] if vat_leak(blob) else [])
    if lk:
        DEBUG.append((lk, re.sub(r"<[^>]*>", " ", it["q"])[:100]))
        return False
    return len(set(it["c"])) == len(it["c"])


def conv_item(it):
    it = dict(it)
    it["q"], it["e"] = at_text(it["q"]), at_text(it["e"])
    it["c"] = [at_text(c) for c in it["c"]]
    return it


_orig_mcq = D.mcq


def mcq(*a, **k):
    try:
        it = _orig_mcq(*a, **k)
    except AssertionError:
        return None
    if not it:
        return it
    it = conv_item(it)
    return it if item_ok(it) else None


D.mcq = mcq


def deep(x):
    if isinstance(x, str):
        return at_text(x)
    if isinstance(x, list):
        return [deep(i) for i in x]
    if isinstance(x, tuple):
        return tuple(deep(i) for i in x)
    if isinstance(x, dict):
        return {k: deep(v) for k, v in x.items()}
    return x


def check_unit(u):
    for f in ("title", "seo_title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text"):
        assert not leak(u[f]), (u["slug"], f, leak(u[f]))
    for f in u["faq"]:
        assert not leak(f["q"] + " " + f["a"]), (u["slug"], f, leak(f["q"] + f["a"]))
    for st in u["sets"]:
        assert not leak(st["title"]), (u["slug"], st["title"])
        for it in st["items"]:
            b = it["q"] + " " + " ".join(it["c"]) + " " + it["e"]
            assert not leak(b), (u["slug"], leak(b), re.sub(r"<[^>]*>", " ", it["q"])[:120])
            assert len(set(it["c"])) == len(it["c"]), (u["slug"], it["c"])
