# -*- coding: utf-8 -*-
"""Danmark: efter nordic_port.py dk (og more_build nordic dk). Retter det der er norsk i indholdet til danske forhold:
mil findes ikke i dansk skole (→ cm/mm, m²/ha), danske mønter og sedler, afstande, dyr, internet- og energifakta.
python3 tools/dk_own.py   (kan køres flere gange)"""
import base64, glob, gzip, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit  # noqa: E402

ROOT = os.path.join(HERE, "..", "content", "dk")
TXT = [(r"\bNIX\b", "DIX"), (r"\ben dansk organisation som driver\b", "et dansk knudepunkt som drives af DeiC, og som driver"),
       (r"\b([Hh])aren får hvid pels", lambda m: ("L" if m.group(1) == "H" else "l") + "ækatten får hvid pels"),
       (r"\b([Ee])lg(en|e|ene|s)?\b", lambda m: ("H" if m.group(1) == "E" else "h") + "jort" + {"ene": "ene"}.get(m.group(2), m.group(2) or "")),
       (r"\bMo i Røverierne\b", "Odense, Viborg og Fredericia"), (r"\bfra København til Skagen\b", "fra København til Rom"),
       (r"\bhører (ikke )?(?:for|til) eksempel på\b", r"er \1et eksempel på"), (r"\bhører (ikke )?(?:for|til) eksempler på\b", r"er \1et eksempel på"),
       (r"sedlerne 1–10[. ](\d+) gange", r"sedlerne 1–10 i alt \1 gange"), (r"\bKattegatt\b", "Kattegat")]
TXT += [(r"mapper og program\b(?!mer)", "mapper og programmer"), (r"\bbrugergrænseflade\b(?! |, der|\.|\?)", "brugergrænseflader"), (r"\bGrafiske brugergrænseflade\b", "Grafiske brugergrænseflader"),
        (r"kildekode til kan køres program", "kildekode til kørende program"), (r"\bKlasser og objekt\b", "Klasser og objekter"), (r"\bHvilken trofisk niveau", "Hvilket trofisk niveau"),
        (r"\b(træerne|løvtræerne|træer|[Gg]rantræet) feller\b", r"\1 taber"), (r"\bfeller (træerne|løvtræerne|løvtræer|de)\b", r"taber \1"), (r"\bfeller (blade)", r"taber \1"), (r"er det lyst længe", "er det længe lyst"), (r"\b([Mm])ikrokontroller", r"\1ikrocontroller")]
TXT += [tuple(ln.rstrip("\n").split(" => ", 1)) for ln in open(os.path.join(HERE, "dk_fix.txt"), encoding="utf-8") if " => " in ln and ln[0] != "#"]      # rettelser fundet ved gennemlæsning
def _case(a, b):
    """a rule that begins with [Xx] keeps the capital letter of the text"""
    if not re.match(r"\\b\[(\w)(\w)\]", a) or a[4].lower() != a[3].lower():
        return b
    def f(m):
        r = m.expand(b)
        return (r[0].upper() if m.group()[0].isupper() else r[0].lower()) + r[1:] if r else r
    return f


TXT = [(re.compile(a), _case(a, b)) for a, b in TXT]
KEEP = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<[^>]*>)", re.S)


REL = 0      # units that speak of "relativ frekvens" (from Swedish): Danish hyppighed = the count, frekvens = the share
def rel(x):
    x = re.sub(r"(?<![Rr]elative )(?<![Rr]elativ )\b([Ff])rekvens", lambda m: "Hyppighed" if m.group(1) == "F" else "hyppighed", x)
    x = re.sub(r"\b(?:den |Den )?[Rr]elative frekvens for", lambda m: ("Frekvensen" if m.group()[0] in "DR" else "frekvensen") + " for", x)
    x = re.sub(r"\b[Dd]en relative frekvens\b", lambda m: "Frekvensen" if m.group()[0] == "D" else "frekvensen", x)
    return re.sub(r"\b([Rr])elative? frekvens", lambda m: "Frekvens" if m.group(1) == "R" else "frekvens", x)


def tx(s):
    if REL:
        s = "".join(x if i % 2 else rel(x) for i, x in enumerate(re.split(r"(<[^>]*>)", s)))
    out = []
    for i, x in enumerate(KEEP.split(s)):
        if i % 2 == 0:
            for a, b in TXT:
                x = a.sub(b, x)
        out.append(x)
    return "".join(out)


def swap(it, d):
    f = lambda s: re.sub(r"\b(" + "|".join(map(re.escape, d)) + r")\b", lambda m: d[m.group(1)], s)
    for k in ("q", "e"):
        it[k] = f(it[k])
    it["c"] = [f(x) for x in it["c"]]


def plain(s):
    return re.sub(r"\s+", " ", re.sub("<[^>]*>", "", s))


def mil(it, qs=()):
    t = plain(it["q"] + " " + " ".join(it["c"]) + " " + it["e"])
    if not re.search(r"\bmil\b", t):
        return
    if "lejebil" in t:
        it["q"] = it["q"].replace("En lejebil koster", "En lejet trailer koster").replace("pr. mil", "pr. døgn").replace("Hvor mange mil kan man køre højst", "Hvor mange døgn kan man højst leje den")
        swap(it, {"mil": "døgn"})
    elif "Göteborg" in t:
        it["q"] = re.sub("til Göteborg", "til Skagen", it["q"])
        n = {"4,7 mil": "47 km", "47 km": "4,7 km", "470 mil": "4.700 km", "47 mil": "470 km"}
        it["c"] = [n.get(x, x) for x in it["c"]]
        it["e"] = it["e"].replace("47 mil", "470 km")
    elif "hytte" in t:
        it["q"] = re.sub(r"(?:Det|Der) er (<b>)?([\d.,]+) km(</b>)? til mormors hytte\. Hvor mange mil er (?:der|det)\?", lambda m: "Et stykke bånd er %s%s mm%s langt. Hvor mange cm er det?" % (m.group(1) or "", m.group(2), m.group(3) or ""), it["q"])
        swap(it, {"mil": "cm", "km": "mm"})
    elif "Afstanden mellem to byer" in t:
        it["q"] = it["q"].replace("Afstanden mellem to byer er", "En søm på en jakke måles til").replace("kilometer", "millimeter")
        swap(it, {"mil": "cm", "km": "mm"})
    elif re.search(r"\bkm\b", t) and not re.search(r"\bcm\b", t):
        for a, b in (("cm", "mm"), ("dm", "cm"), ("m", "dm")):
            q = plain(it["q"]).replace("mil", a).replace("km", b)
            if q not in qs:
                break
        swap(it, {"mil": a, "km": b})
    elif re.search(r"\b10\.000 m\b|\b0,0001 mil\b", t):
        swap(it, {"mil": "ha", "m": "m²"})
    elif re.search(r"dm, m, km, mil|m, km og mil|mil", t):
        swap(it, {"mil": "mm"})


def pick(u, slug, k, reps):
    for a, b in reps:
        if a in u[k] and not (a in b and b in u[k]):
            u[k] = u[k].replace(a, b)


L46 = [("km = 1.000 m og 1 mil = 10 km", "km = 1.000 m"), ("1 mil = 1.000 m</td><td>1 mil = 10 km = 10.000 m", "1 km = 100 m</td><td>1 km = 1.000 m"), (" og 1 mil = 10 km", "")]


def unit(u, ng):
    global REL
    s = u["slug"]
    REL = u["_su"] == "matematik" and bool(re.search("[Rr]elative? frekvens", json.dumps(u, ensure_ascii=False)))
    f = lambda a: next((x for x in u["faq"] if x["q"].startswith(a) or x["a"].startswith(a)), None)
    if s.startswith("laengde-masse"):
        pick(u, s, "body_html", L46)
        x = f("Hvorfor bruger vi mil")
        if x:
            x.update(q="Hvad betyder forstavelserne milli, centi og kilo?", a="Milli er en tusindedel, centi en hundrededel og kilo tusind. Derfor er 1 mm = 1/1.000 m, 1 cm = 1/100 m og 1 km = 1.000 m.")
    if s == "laengde" and ng == "3-klasse":
        for k in ("title", "meta_desc", "key_sub", "standard_text", "body_html", "seo_title"):
            pick(u, s, k, [("km og mil", "km"), (", m, km", ", m og km"), ("(km) og mil", "(km)"), ("1.000 m og 1 mil = 10 km", "1.000 m"), ("1.000 m, 1 mil = 10 km", "1.000 m"), (" Mil bruges i Danmark for lange vejer.", ""), ("1 mil = 1 km</td><td>1 mil = 10 km", "1 km = 100 m</td><td>1 km = 1.000 m"), ("kilometer og mil", "kilometer")])
        x = f("Hvor lang er en mil")
        if x:
            x.update(q="Hvor lang er en kilometer?", a="1.000 meter. Det tager cirka et kvarter at gå en kilometer.")
        for x in u["faq"]:
            x["a"] = x["a"].replace("i km eller mil", "i km")
    if s == "enheder":
        pick(u, s, "body_html", [(" 1 mil = 10 km.", " 1 ha = 10.000 m²."), ("1 mil = 1 km</td><td>1 mil = 10 km", "1 ha = 1.000 m²</td><td>1 ha = 10.000 m²")])
    if s == "penge":
        for k in ("body_html", "title", "key_big", "seo_title", "meta_desc", "key_sub"):
            pick(u, s, k, [(", 500 kr og 1.000 kr", " og 500 kr"), (", 500 og 1.000 kroner", " og 500 kroner"), ("mønter på 1, 5, 10 og 20 kroner", "mønter på 50 øre, 1, 2, 5, 10 og 20 kroner"), ("mønterne 1, 5, 10 og 20", "mønterne 50 øre, 1, 2, 5, 10 og 20"), ("Danske mønter er 1 kr, 5 kr", "Danske mønter er 50 øre, 1 kr, 2 kr, 5 kr"),
                                ("mønt og at handle for små beløb", "mønter og at handle for små beløb"), ("mønt, sedler og at handle", "mønter, sedler og at handle"), ("derefter mønt", "derefter mønter")])
        for x in u["faq"]:
            if x["q"].startswith("Hvilke mønter findes"):
                x["a"] = "50 øre, 1 krone, 2 kroner, 5 kroner, 10 kroner og 20 kroner."
            if x["q"].startswith("Er der øre"):
                x["a"] = "Ja, den mindste mønt er 50 øre. Prisen kan stå med andre ører, og så rundes der af til nærmeste 50 øre, når du betaler kontant."
            if x["q"].startswith("Hvilke sedler"):
                x["a"] = "50, 100, 200 og 500 kroner. Tusindkronesedlen kan ikke længere bruges."
    for x in u["faq"]:
        if x["q"].startswith("Hvorfor bygges datacentre"):
            x.update(q="Hvorfor bygges der store datacentre i Danmark?", a="Klimaet er køligt, elnettet er stabilt, og der er meget vindkraft. Der ligger datacentre blandt andet ved Odense, Viborg og Fredericia, og overskudsvarmen kan bruges til fjernvarme.")
        if x["q"].startswith("Hvilken energikilde er almindeligst for strøm i Danmark"):
            x["a"] = "Vindkraft. Resten kommer blandt andet fra biomasse, sol og strøm fra nabolandene."
        if x["q"].startswith("Hvad gør DIX") or x["q"].startswith("Hvad gør NIX"):
            x.update(q="Hvad gør DIX?", a="DIX er et dansk knudepunkt på DTU i Lyngby, hvor netværkene fra forskellige operatører kobles sammen og udveksler trafik.")
    items = [it for st in u["sets"] for it in st["items"]]
    more = json.loads(gzip.decompress(base64.b64decode(u["more"]))) if u.get("more") else []
    items += [it for st in more for it in st]
    qs = {plain(it["q"]) for it in items}
    for k in ("title", "meta_desc", "key_sub", "standard_text", "seo_title"):
        u[k] = u[k].replace(", km, mil", ", km")
    for it in items:
        if u["_su"] == "matematik":
            mil(it, qs)
            qs.add(plain(it["q"]))
        utf8(it)
        it["q"], it["e"], it["c"] = tx(it["q"]), tx(it["e"]), [tx(x) for x in it["c"]]
    for it in items:
        elek(it)
    for st in u["sets"]:
        st["title"] = tx(st["title"])
    if u["_su"] == "matematik":
        gym(u, ng, items)
    if u["_su"] == "science" and ng in ("2g", "3g") and s in FYS:
        t = json.dumps([u["body_html"], u["sets"]], ensure_ascii=False).lower()
        if "banefart" in t or not re.search(r"\bhastighed", t):      # once only
            for k in ("title", "key_big", "key_sub", "meta_desc", "standard_text", "body_html", "short_title", "faq", "sets"):
                u[k] = walk(u[k], hast)
    if u["_su"] == "science" and s == "genbrug":
        genbrug(u, items)
    if u["_su"] == "science" and ng in ("1-klasse", "2-klasse", "3-klasse", "4-klasse", "5-klasse", "6-klasse"):
        for k in ("title", "key_big", "key_sub", "meta_desc", "standard_text", "body_html", "short_title", "faq", "sets"):
            u[k] = walk(u[k], ilt)
    if more:
        u["more"] = base64.b64encode(gzip.compress(json.dumps(more, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
    for k in ("title", "key_big", "key_sub", "meta_desc", "standard_text", "body_html", "short_title"):
        u[k] = tx(u[k])
    for x in u["faq"]:
        x["q"], x["a"] = tx(x["q"]), tx(x["a"])


def walk(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, list):
        return [walk(x, f) for x in o]
    if isinstance(o, dict):
        return {k: (v if k in ("slug", "grade", "country", "subject", "standard_url", "updated", "_su") else walk(v, f)) for k, v in o.items()}
    return o


BYTES = {4: ["hest", "hare", "mus!"], 5: ["Køge", "Skive"], 6: ["Struer"], 7: ["Tønder", "Randers"], 8: ["Rødovre"], 9: ["Hillerød", "Silkeborg"], 10: ["Helsingør", "Skælskør"], 11: ["Sønderborg"]}      # Danish words by their number of bytes in UTF-8


def utf8(it):
    """The translation changed the words, so the byte count was wrong: use a Danish word that has the right number."""
    m = re.search(r"tager teksten <b>(.*?)</b>", it["q"])
    if not m:
        return
    a = int(it["c"][it["a"]])
    if len(m.group(1).encode()) != a or m.group(1) in ("Göteborg", "Umeå"):
        assert a in BYTES, (a, m.group(1))
        w = BYTES[a]
        it["q"] = it["q"].replace(m.group(0), "tager teksten <b>%s</b>" % w[len(it["q"]) % len(w)])
    it["e"] = re.sub(r"\bat, æ og ø tager", "æ, ø og å tager", it["e"]).replace("Totalt", "I alt")


QE = re.compile(r"Løs ligningen (−?\d*)x² ([+−]) (\d*)x ([+−]) (\d+) = 0")


def disk(it):
    """Danish schools solve quadratics with the discriminant, not with the Swedish pq formula."""
    it["q"] = it["q"].replace("med pq-formlen", "ved hjælp af diskriminanten")
    it["e"] = it["e"].replace("pq-formlen giver", "Diskriminantformlen giver")
    m = QE.search(it["q"]) or re.search(r"har (−?\d*)x² ([+−]) (\d*)x ([+−]) (\d+) = 0", it["q"])
    if not m:
        return
    v = lambda t: -1 if t == "−" else int(t.replace("−", "-") or 1)
    a, b, c = v(m.group(1)), (1 if m.group(2) == "+" else -1) * int(m.group(3) or 1), (1 if m.group(4) == "+" else -1) * int(m.group(5))
    d = b * b - 4 * a * c
    n = lambda x: "{:,}".format(abs(x)).replace(",", ".") if x >= 0 else "−" + "{:,}".format(-x).replace(",", ".")
    pr = lambda x: n(x) if x >= 0 else "(%s)" % n(x)
    ans = it["c"][it["a"]]
    if "Foreslået" in it["q"] or "Oplyst" in it["q"] or "Givet" in it["q"]:
        ans = (re.findall(r"<b>(.*?)</b>", it["e"]) or [ans])[-1]
    if "Hvor mange" in it["q"]:
        it["e"] = "d = b² − 4ac = %s² − 4 · %s · %s = %s. %s" % (pr(b), pr(a), pr(c), n(d), "Diskriminanten er positiv: <b>to løsninger</b>." if d > 0 else "Diskriminanten er 0: <b>én løsning</b>." if d == 0 else "Diskriminanten er negativ: <b>ingen reelle løsninger</b>.")
        return
    r = "" if d < 0 else " x = (%s ± √%s) : %s." % (n(-b), n(d), n(2 * a) if a > 0 else pr(2 * a))
    it["e"] = "d = b² − 4ac = %s² − 4 · %s · %s = %s.%s <b>%s</b>." % (pr(b), pr(a), pr(c), n(d), r, ans)


LAES = ("<h2>Sådan tænker du</h2><p>Skriv ligningen på formen ax² + bx + c = 0, og aflæs a, b og c med fortegn.</p>"
        "<p>Beregn <b>diskriminanten</b> d = b² − 4ac. Er d &gt; 0, er der to løsninger. Er d = 0, er der én. Er d &lt; 0, er der ingen reelle løsninger.</p>"
        "<p>Løsningerne er x = (−b ± √d) : (2a).</p><p>Mangler c, kan du sætte x uden for parentes og bruge nulreglen: x(x − 5) = 0 giver x = 0 eller x = 5.</p>"
        "<div class='sn-ex'><span class='sn-ex-t'>Eksempel</span><p class='sn-ex-q'>x² − 6x + 8 = 0</p><p class='sn-ex-s'>d = (−6)² − 4 · 1 · 8 = 4</p><p class='sn-ex-s'>x = (6 ± 2) : 2</p><p class='sn-ex-a'>Svar: x₁ = 2, x₂ = 4</p></div>"
        "<div class='sn-ex'><span class='sn-ex-t'>Eksempel</span><p class='sn-ex-q'>2x² + 4x − 6 = 0</p><p class='sn-ex-s'>d = 4² − 4 · 2 · (−6) = 64</p><p class='sn-ex-s'>x = (−4 ± 8) : 4</p><p class='sn-ex-a'>Svar: x₁ = −3, x₂ = 1</p></div>"
        "<h2>Almindelige fejl</h2><div class='sn-tw'><table class='sn-table'><thead><tr><th>Forkert</th><th>Rigtigt</th></tr></thead><tbody>"
        "<tr><td>Glemmer fortegnet på b eller c</td><td>I x² − 6x + 8 er b = −6, og −b er +6</td></tr>"
        "<tr><td>Dividerer kun roden med 2a</td><td>Hele tælleren, −b ± √d, divideres med 2a</td></tr>"
        "<tr><td>Dividerer x² = 5x med x</td><td>Så forsvinder løsningen x = 0. Flyt i stedet alt over på én side</td></tr></tbody></table></div>")


def elek(it):
    if it["c"].count("P = UI for hver modstand") == 2:
        i = [j for j, x in enumerate(it["c"]) if x == "P = UI for hver modstand"][-1]
        it["c"][i] = "R = U · I for hele kredsen"


FYS = ("kinematikk", "kraefter-og-impuls", "energi", "oscillatorer", "kastebevaegelse", "bolger", "induktion", "moderne-fysik", "astrofysik", "reaktionshastighed", "ligevaegt")


def hast(x):
    """norsk fart = dansk hastighed (vektor), norsk banefart = dansk fart"""
    x = re.sub(r"\b([Ff])art(en|s|)\b", lambda m: ("H" if m.group(1) == "F" else "h") + "astighed" + m.group(2), x)
    return re.sub(r"\b([Bb])anefart(en|)\b", lambda m: ("F" if m.group(1) == "B" else "f") + "art" + m.group(2), x)


def dedupe(u):
    """two wrong choices became the same: take a wrong choice of another question with the same words"""
    al = [i for st in u["sets"] for i in st["items"]]
    for it in al:
        if len(set(it["c"])) == 4:
            continue
        right = it["c"][it["a"]]
        pool = [x for o in al if o is not it and plain(o["q"]) == plain(it["q"]) for j, x in enumerate(o["c"]) if j != o["a"]] + (["I₁ = I₂ + I₃", "R = U + I"] if "modstande" in it["q"] else [])
        for j, x in enumerate(it["c"]):
            if j != it["a"] and (x in it["c"][:j] or x == right):
                it["c"][j] = next((y for y in pool if y not in it["c"]), x)


def gym(u, ng, items):
    s = u["slug"]
    if (ng, s) == ("2g", "andengradsligninger"):
        u.update(title="Andengradsligninger: diskriminant og nulregel", key_big="x = (−b ± √d) : (2a)", key_sub="Diskriminanten d = b² − 4ac afgør antallet af løsninger.", body_html=LAES)
        u["faq"] = [dict(q="Hvad betyder en negativ diskriminant?", a="At ligningen ikke har nogen reelle løsninger. Parablen skærer ikke x-aksen."), dict(q="Hvad er nulreglen?", a="Et produkt er nul, når mindst én af faktorerne er nul."), dict(q="Kan man altid faktorisere?", a="Nej, men diskriminantformlen virker altid.")]
        for st in u["sets"]:
            st["title"] = st["title"].replace("pq-formlen", "Diskriminanten").replace("Produktreglen", "Nulreglen")
        for k in ("meta_desc", "standard_text", "seo_title"):
            u[k] = u[k].replace("pq-formlen", "diskriminanten").replace("produktreglen", "nulreglen")
        for it in items:
            disk(it)
    if (ng, s) == ("9-klasse", "ligninger-med-x2"):
        for k in ("title", "body_html", "meta_desc", "standard_text", "key_sub"):
            u[k] = u[k].replace("Produktreglen", "Nulreglen").replace("produktreglen", "nulreglen").replace("og nulprodukt", "og nulreglen")
        for st in u["sets"]:
            st["title"] = st["title"].replace("Produktreglen", "Nulreglen")
    if (ng, s) == ("1g", "eksponentialfunktioner"):      # Danish: y = b · aˣ
        f = lambda t: re.sub(r"(?<![\w°])C(?![\w°])", "b", t)
        for k in ("title", "body_html", "meta_desc", "standard_text", "key_sub", "key_big", "seo_title"):
            u[k] = f(u[k])
        for x in u["faq"]:
            x["q"], x["a"] = f(x["q"]), f(x["a"])
        for st in u["sets"]:
            st["title"] = f(st["title"])
        for it in items:
            it["q"], it["e"], it["c"] = f(it["q"]), f(it["e"]), [f(x) for x in it["c"]]


ILT = [(r"\bOxygenet\b", "Ilten"), (r"\boxygenet\b", "ilten"), (r"\bOxygen\b", "Ilt"), (r"\boxygen\b", "ilt"), (r"\boxygenfattig", "iltfattig"), (r"\boxygenrig", "iltrig"), (r"\b([Cc])arbondioxid", lambda m: ("K" if m.group(1) == "C" else "k") + "uldioxid")]
KARTON = [("papir og pap", "mad- og drikkekartoner", "mælkekarton")]


def ilt(t):
    for a, b in ILT:
        t = re.sub(a, b, t)
    return t


def genbrug(u, items):
    """Danish waste sorting has ten fractions; a milk carton goes with food and drink cartons, not with paper."""
    f = lambda t: re.sub(r"([Mm]ælkekarton(?:</b>)?(?:</?[a-z]+>)*(?::| –) (?:<b>)?)papir og pap", r"\1mad- og drikkekartoner", t)
    for it in items:
        q = plain(it["q"])
        it["e"] = f(it["e"])
        if re.search("[Mm]ælkekarton", q) and it["c"][it["a"]] == "papir og pap":
            it["c"][it["a"]] = "mad- og drikkekartoner"
        elif q.startswith("Hvilket par"):
            it["c"] = [f(x) for x in it["c"]]
        for k in ("q", "e"):
            it[k] = it[k].replace("Mælkekarton sorteres som papir og pap", "En mælkekarton sorteres som drikkekarton").replace("Mælkekarton er papir", "Den sorteres som drikkekarton").replace("Mælkekarton er metal", "En mælkekarton sorteres som metal")
        it["c"] = [x.replace("Mælkekarton sorteres som papir og pap", "En mælkekarton sorteres som drikkekarton").replace("Mælkekarton er metal", "En mælkekarton sorteres som metal") for x in it["c"]]
        it["q"], it["e"], it["c"] = [([y.replace("mælkekarton", "papkasse") for y in x] if isinstance(x, list) else x.replace("mælkekarton", "papkasse")) if "nyt papir" in it["q"] + it["e"] else x for x in (it["q"], it["e"], it["c"])]
    u["body_html"] = u["body_html"].replace("Vi sorterer i papir, plast, glas, metal, madaffald og farligt affald.", "I Danmark sorterer vi i ti slags: madaffald, papir, pap, metal, glas, plast, mad- og drikkekartoner, tekstil, farligt affald og restaffald.").replace("Den er lavet af pap. Mælkekartoner sorteres sammen med papir og pap.", "Den er lavet af pap med et tyndt lag plast.").replace("Den er lavet af pap.</p><p class='sn-ex-s'>Mælkekartoner sorteres sammen med papir og pap.", "Den er lavet af pap med et tyndt lag plast.</p><p class='sn-ex-s'>Kartoner til mælk og juice har deres egen sortering.").replace("Svar: sammen med papir og pap.", "Svar: sammen med mad- og drikkekartoner.")


def main():
    n = 0
    for p in sorted(glob.glob(ROOT + "/*/*/*.json")):
        su, ng = p.split("/")[-3:-1]
        if su not in ("matematik", "science", "programmering"):
            continue
        raw = open(p, encoding="utf-8").read()
        u = json.loads(raw)
        a = json.dumps(u, ensure_ascii=False)
        u["_su"] = su
        unit(u, ng)
        u.pop("_su")
        dedupe(u)
        for st in u["sets"]:
            for it in st["items"]:
                if len(set(it["c"])) != 4:
                    print("DUP", p, it["q"][:80], it["c"])
        seen = {}
        for st in u["sets"]:
            for it in st["items"]:
                k = it["q"] + it["c"][it["a"]]
                if k in seen and "svg" not in k:
                    print("SAME", p, plain(it["q"])[:90])
                seen[k] = 1
        if json.dumps(u, ensure_ascii=False) != a:
            ind = re.match(r"\{\n( *)", raw)
            open(p, "w", encoding="utf-8").write(json.dumps(u, ensure_ascii=False, indent=len(ind.group(1)) if ind else None, separators=None if ind else (",", ":")) + ("\n" if raw.endswith("\n") else ""))
            n += 1
        t = plain(json.dumps(u["sets"], ensure_ascii=False) + u["body_html"] + str(u["faq"]) + u["title"] + u["key_sub"] + u["meta_desc"])
        for m in re.finditer(r"\bmil\b|\bnorsk|\bNorge|1\.000 kr ?(?:seddel|sedler)|Oslo|Bergen", t):
            print("LEFT", p.split("dk/")[1], t[max(0, m.start() - 50):m.end() + 40])
    print("dk_own:", n, "units changed")


if __name__ == "__main__":
    main()
