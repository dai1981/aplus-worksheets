# -*- coding: utf-8 -*-
"""Österreich: nach at_math.py, at_sci.py, at_inf.py (und more_build) laufen lassen. Österreichische Wörter in Aufgaben und Lektionen:
Sackerl, Zuckerl, Schultasche, Eissalon, Buben, Haube, Karotte, Erdäpfel, Paradeiser, Schlagobers, Jausenbrot, Kassa, 45 c ...
python3 tools/at_own.py [mathematik science informatik]   (kann mehrmals laufen)"""
import base64, glob, gzip, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit  # noqa: E402
ROOT = os.path.join(HERE, "..", "content", "at")
W = [(r"\beine Tüte\b", "ein Sackerl"), (r"\bEine Tüte\b", "Ein Sackerl"), (r"\beiner Tüte\b", "einem Sackerl"), (r"\bjeder Tüte\b", "jedem Sackerl"), (r"\b([Jj])ede Tüte\b", r"\1edes Sackerl"), (r"\b([Dd])ie Tüte\b", r"\1as Sackerl"), (r"\bTüten\b", "Sackerln"), (r"\bTüte\b", "Sackerl"),
     (r"\bBonbons\b", "Zuckerln"), (r"\bBonbon\b", "Zuckerl"), (r"\b[Dd]er Ranzen\b", lambda m: m.group()[0] + "ie Schultasche"), (r"\bEin Schulranzen\b", "Eine Schultasche"), (r"\b([Dd])er Schulranzen\b", r"\1ie Schultasche"), (r"\bvoller Schulranzen\b", "volle Schultasche"), (r"\bist ein volle Schultasche\b", "ist eine volle Schultasche"),
     (r"\b([Ee])inen zu schweren Ranzen\b", r"\1ine zu schwere Schultasche"), (r"\bSchulranzen\b", "Schultasche"), (r"\bRanzen\b", "Schultasche"), (r"\bIn der Eisdiele\b", "Im Eissalon"), (r"\bin der Eisdiele\b", "im Eissalon"), (r"\bEisdiele\b", "Eissalon"),
     (r"„Vorfahrt gewähren“", "„Vorrang geben“"), (r"\bVorfahrt-achten-Schild\b", "Schild „Vorrang geben“"), (r"\bVorfahrt\b", "Vorrang"), (r"\bMöhren", "Karotten"), (r"\bMöhre", "Karotte"), (r"\bSchlagsahne\b|\bSahne\b", "Schlagobers"), (r"\bHähnchenbrust\b", "Hühnerbrust"),
     (r"\bMützen\b", "Hauben"), (r"\bMütze\b", "Haube"), (r"\bBrotdose", "Jausenbox"), (r"\bPausenbrot", "Jausenbrot"), (r"\bAbendbrot\b", "Abendessen"), (r"\bPfannkuchen\b", "Palatschinken"), (r"\bFedermäppchen\b", "Federpennal"), (r"\bJahrmarkt\b", "Kirtag"), (r"\bKasse\b", "Kassa"),
     (r"\bvier Stühlen\b", "vier Sesseln"), (r"\bStühlen\b", "Sesseln"), (r"\bStühle\b", "Sessel"), (r"\bStuhl\b", "Sessel"), (r"(\d(?: |\u00a0|&nbsp;)?)ct\b", r"\1c"), (r"\bCt\b", "c"), (r"\bct\b", "c")]
MAT = [(r"\bJungen\b", "Buben"), (r"\bJunge\b", "Bub"), (r"\bKartoffeln\b", "Erdäpfel"), (r"\bfür Erdäpfel\b", "für Erdäpfel"), (r"\bTomaten\b", "Paradeiser"), (r"\b[Ee]in Drachen \(Drachenviereck\)", lambda m: m.group()[0] + "in Deltoid"), (r"\bDrachenvierecken\b", "Deltoiden"), (r"\bDrachenvierecke\b", "Deltoide"), (r"\bDrachenvierecks\b", "Deltoids"), (r"\bDrachenviereck\b", "Deltoid"), (r"\bMittelsenkrechte", "Streckensymmetrale"), (r"\bWinkelhalbierende", "Winkelsymmetrale"), (r"\bSeitenhalbierende", "Schwerlinie"), (r"\bSchwerliniers?\b", "Schwerlinie"),
       (r"(gleich)schenklig", r"\1schenkelig"), (r"([a-z])winklig", r"\1winkelig"), (r"\bmit dem Dreisatz\b", "mit der Schlussrechnung"), (r"\bmit Formel und Dreisatz\b", "mit Formel und Schlussrechnung"), (r"\bim Dreisatz\b", "mit der Schlussrechnung"), (r"\bder Dreisatz\b", "die Schlussrechnung"), (r"\bMit dem Dreisatz\b", "Mit der Schlussrechnung"), (r"\bDreisatz\b", "Schlussrechnung")]
ESSEN = (r"\bSpittal\b(?! an der Drau)", "Essen")
W.append(ESSEN)
W, MAT = ([(re.compile(a), b) for a, b in x] for x in (W, W + MAT))
KEEP = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<[^>]*>)", re.S)


def tx(s, rules):
    p = KEEP.split(s)
    for i in range(0, len(p), 2):
        for a, b in rules:
            p[i] = a.sub(b, p[i])
    s = "".join(p)
    s = s.replace("it dem <b>Schlussrechnung", "it der <b>Schlussrechnung").replace("<b>Schwerlinie</b> schneiden", "<b>Schwerlinien</b> schneiden").replace("<b>Winkelsymmetrale</b> schneiden", "<b>Winkelsymmetralen</b> schneiden")
    return re.sub(r">ct<", ">c<", s)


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
    for sub in sys.argv[1:] or ["mathematik", "science", "informatik", "english", "deutsch"]:
        rules = MAT if sub == "mathematik" else [(re.compile(ESSEN[0]), ESSEN[1])] if sub in ("english", "deutsch") else W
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
