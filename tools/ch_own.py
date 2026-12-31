# -*- coding: utf-8 -*-
"""Schweiz: nach ch_run.py, ch_sci.py, ch_inf.py (und more_build) laufen lassen. Macht die Sprache der Aufgaben und Lektionen schweizerisch:
ß → ss, „…“ → «…», ‚…‘ → ‹…›, Rüebli, Glace, Perron, Billett, Trottoir, Pausenplatz, Sackgeld, Velofahrer, «Kein Vortritt» ...
python3 tools/ch_own.py [mathematik science informatik deutsch english]   (kann mehrmals laufen)"""
import base64, glob, gzip, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit  # noqa: E402
ROOT = os.path.join(HERE, "..", "content", "ch")
TXT = [("ß", "ss"), (r"„([^„“”]*)[“”]", r"«\1»"), (r"‚([^‚‘’]*)[‘’]", r"‹\1›"), (r"Unten fängt es an, oben hört es auf\.", "Die Spitzen zeigen nach aussen."), (r"Typische Fehler deutscher Lernender", "Typische Fehler Deutschsprachiger")]
WORD = [(r"\bHähnchenbrust", "Pouletbrust"), (r"((?:entdeckte|im Jahr|sah|Goldfolie|seit|um|bis) \(?)1’([4-9]\d\d)\b(?! ?(?:m|kg|g|W|Fr|J|N|l|s|Pa|V|km|cm|kJ|·|:|\+|%|Personen|Meter|Franken|auf|zu))", r"\g<1>1\2"), (r"Vorfahrt-achten-Schild\b", "Signal «Kein Vortritt»"), (r"(Das )?Schild «?Vorfahrt gewähren»?", lambda m: ("Das " if m.group(1) else "") + "Signal «Kein Vortritt»"), (r"\bein Signal «Kein", "das Signal «Kein"),
        (r"\bVorfahrt\b", "Vortritt"), (r"\bMöhren\b", "Rüebli"), (r"\bMöhre\b", "Rüebli"), (r"\bKarotten?\b", "Rüebli"), (r"\bEisdiele\b", "Gelateria"), (r"\bEisbecher", "Glacebecher"),
        (r"\bEissorten?\b", lambda m: "Glacesorte" + ("n" if m.group().endswith("n") else "")), (r"\bkleine Glacekugeln\b", "kleine Eiskugeln"), (r"(?<!kleine )\bEiskugeln\b", "Glacekugeln"), (r"(Das |das |dem |Dem )?(?:Verkehrs)?[Ss]child «Vortritt gewähren»", lambda m: (m.group(1) or "") + "Signal «Kein Vortritt»"), (r"\bEiskugel\b", "Glacekugel"),
        (r"\bUrlaub\b", "Ferien"), (r"\beine Woche Ferien\b", "eine Woche Ferien"), (r"\bin den Ferien\b(?= *$)", "in die Ferien"), (r"(\bfährt [\d’]+ km) in den Ferien\b", r"\1 in die Ferien"),
        (r"\bTaschengeld", "Sackgeld"), (r"\bZebrastreifen\b", "Fussgängerstreifen"), (r"\bBahnsteig", "Perron"), (r"\bvom Perron\b", "vom Perron"), (r"\bSchulhof", "Pausenplatz"), (r"\bPausenhof", "Pausenplatz"),
        (r"\bMülltrennung", "Abfalltrennung"), (r"\bMüll\b", "Abfall"), (r"\bRadfahrer", "Velofahrer"), (r"\bRadtour", "Velotour"), (r"\bRadweg", "Veloweg"), (r"\bfahren Rad\b", "fahren Velo"), (r"\bfährt Rad\b", "fährt Velo"),
        (r"\bein Rad gestohlen\b", "ein Velo gestohlen"), (r"\bP\(Rad\)", "P(Velo)"), (r"\(Rad\)", "(Velo)"), (r"\bRad fahren\b", "Velo fahren"), (r"\bFahrkarte", "Billett"), (r"\bBilletten\b", "Billette"), (r"\bBillettnautomat", "Billettautomat"),
        (r"\bAufzug\b", "Lift"), (r"\bAufzugs\b", "Lifts"), (r"\bKrankenhaus\b", "Spital"), (r"\bKlassenarbeit", "Prüfung"), (r"\bFührerschein", "Führerausweis"), (r"\bauf dem Jahrmarkt\b", "an der Chilbi"), (r"\bJahrmarkt\b", "Chilbi"),
        (r"\bder Billett\b", "das Billett"), (r"\bDie Billett\b", "Das Billett"), (r"\bdie Billett\b", "das Billett"), (r"\beine Billett\b", "ein Billett"), (r"\bEine Billett\b", "Ein Billett"), (r"\bjede Billett\b", "jedes Billett"),
        (r"\beine Rüebli\b", "ein Rüebli"), (r"\bder Rüebli\b", "des Rüeblis"), (r"\bdie Rüebli ist\b", "das Rüebli ist"), (r"\bParkplätze\b", "Parkplätze"), (r"\bparken\b", "parkieren"), (r"\bparkt\b", "parkiert"),
        (r"\bPfannkuchen\b", "Omeletten"), (r"\bTüten\b", "Säcke"), (r"\bTüte\b", "Tüte"), (r"\bGrundschul", "Primarschul"), (r"\bOberstufe\b", "Oberstufe"),
        (r"\b([Bb]ei beiden Zahlen) der Punkt\b", r"\1 den Punkt"), (r"\bim Ergebnis der Punkt setzen\b", "im Ergebnis den Punkt setzen"), (r"\bsetzt der Punkt im Ergebnis\b", "setzt den Punkt im Ergebnis"),
        (r"\bwenn man der Punkt überschreitet, setzt man es im\b", "wenn man den Punkt überschreitet, setzt man ihn im")]
R = [(re.compile(a), b) for a, b in TXT]
RW = [(re.compile(a), b) for a, b in TXT + WORD]
KEEP = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<[^>]*>)", re.S)


def tx(s, rules):
    # quotes can enclose tags: first on the whole string, then the words outside the tags
    for a, b in R:
        s = a.sub(b, s)
    if rules is R:
        return s
    p = KEEP.split(s)
    for i in range(0, len(p), 2):
        for a, b in rules:
            p[i] = a.sub(b, p[i])
    return "".join(p)


def walk(o, rules, key=""):
    if isinstance(o, str):
        return o if key in ("slug", "standard_url", "updated", "country", "subject", "grade", "more", "standard_text") else tx(o, rules)
    if isinstance(o, list):
        return [walk(x, rules) for x in o]
    if isinstance(o, dict):
        return {k: walk(v, rules, k) for k, v in o.items()}
    return o


def main():
    n = 0
    for sub in sys.argv[1:] or ["mathematik", "science", "informatik"]:
        rules = R if sub in ("deutsch", "english") else RW
        for f in sorted(glob.glob("%s/%s/*/*.json" % (ROOT, sub))):
            u = json.load(open(f, encoding="utf-8"))
            v = walk(u, rules)
            if u.get("more"):
                m = json.loads(gzip.decompress(base64.b64decode(u["more"])))
                w = walk(m, rules)
                if w != m:
                    v["more"] = base64.b64encode(gzip.compress(json.dumps(w, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
            for s in v["sets"]:
                for it in s["items"]:
                    if len(set(it["c"])) != 4:
                        print("DUP", f, it["q"][:80], it["c"])
            if v != u:
                n += 1
                write_unit(v["country"], v["subject"], v["grade"], v)
    print(n, "units changed")


if __name__ == "__main__":
    main()
