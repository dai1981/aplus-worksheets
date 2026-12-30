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
TXT = [(re.compile(a), b) for a, b in TXT]
KEEP = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<[^>]*>)", re.S)


def tx(s):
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
    s = u["slug"]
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
        it["q"], it["e"], it["c"] = tx(it["q"]), tx(it["e"]), [tx(x) for x in it["c"]]
    if more:
        u["more"] = base64.b64encode(gzip.compress(json.dumps(more, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
    for k in ("title", "key_big", "key_sub", "meta_desc", "standard_text", "body_html", "short_title"):
        u[k] = tx(u[k])
    for x in u["faq"]:
        x["q"], x["a"] = tx(x["q"]), tx(x["a"])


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
