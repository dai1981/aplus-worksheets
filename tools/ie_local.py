#!/usr/bin/env python3
"""Irish classroom words for the maths units in content/ie/maths (run after ie_math.py build and more_build.py; safe to run again).
exchange -> rename (taking apart) / carry (adding, multiplying) / change (money); gradient -> slope; standard form -> scientific notation (Junior Cycle).
python3 tools/ie_local.py [--dry]"""
import base64, glob, gzip, json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T = r"((?:\s|<[^>]*>|&nbsp;|\u00a0)*)"
def cap(m, a): return a[0].upper() + a[1:] if m.group(0)[0].isupper() else a
R = [
 (r"\b([Ww]rite" + T + r"[\d,.−]+" + T + r"(?:,|;|and|\.)?" + T + r"(?:and" + T + r")?)exchange\b", lambda m: m.group(1) + "carry"),
 (r"\b[Ee]xchange\b(?=" + T + r"(?:€|\d+c\b))", lambda m: cap(m, "change")),
 (r"\bexchanged (digits?|(?:<[^>]*>)?\d)", r"carried \1"),
 (r"\bthe exchanged\b", "the carried"), (r"\b(\+ \d+ )exchanged from", r"\1carried from"), (r"\bplus (\d+) exchanged\b", r"plus \1 carried"), (r"\brounds up is exchanged\b", "rounds up is renamed"),
 (r"\bWhat does “exchange” mean\b", "What does “rename” mean"),
 (r"\b([Ee])xchange (them|it|(?:the |one |1 |\d+ )?(?:whole|ten|hundred|thousand|one|tenth|hundredth|ten thousand|hundred thousand)s?)((?:</?b>)?) for\b", lambda m: ("R" if m.group(1) == "E" else "r") + "ename " + m.group(2) + m.group(3) + " as"),
 (r"\bExchang(e|es|ed|ing)\b", lambda m: {"e": "Rename", "es": "Renames", "ed": "Renamed", "ing": "Renaming"}[m.group(1)]),
 (r"\bexchang(e|es|ed|ing)\b", lambda m: {"e": "rename", "es": "renames", "ed": "renamed", "ing": "renaming"}[m.group(1)]),
 (r"\b([Aa])n carried\b", r"\1 carried"), (r"\bno rename or one rename\b", "no renaming or one renaming"), (r"\bstandardised tests-style\b", "standardised-test-style"),
 (r"\brename for (?=(?:<[^>]*>)?1 )", "rename 10 of them as "),
 (r"\b([Rr])ename ((?:the )?(?:<[^>]*>)*[\d,]+(?:<[^>]*>)*(?: (?:of|ten|hundred|thousand|one|tenth|hundredth|million|whole)s?)*(?:</?b>)?) for (?=(?:<[^>]*>)*\d)", r"\1ename \2 as "),
 (r"\bGradient(s?)\b", r"Slope\1"), (r"\bgradient(s?)\b", r"slope\1"),
]
PLACE = [(r"\bNaas\b(?! station| to | is \d)", "Reading"), (r"\bKinsale (salts|water)\b", r"Bath \1"), (r"\bKinsale, Somerset\b", "Kinsale, County Cork"),
 (r"((?:<b>)?)\bp((?:</b>)?) means((?: <b>)?) ?cent\b", r"\1c\2 means\3 cent")]   # "Reading" and "Bath" had been taken for towns
TOWNS = [("Killarney, Yorkshire", "Killarney, County Kerry"), ("Truro, Cornwall", "Westport, County Mayo"), ("Killarney</b>, famous for its walls", "Killarney</b>, famous for its lakes"), ("Killarney, famous for its walls", "Killarney, famous for its lakes"),
 ("Durham", "Cobh"), ("The Eden Project", "Glendalough"), ("the Eden Project", "Glendalough"), ("two giant domes", "two lovely lakes"), ("Stonehenge", "Newgrange"), ("over four thousand years old", "over five thousand years old"), ("Wiltshire", "Meath"),
 ("two <b>giant</b> domes", "two <b>lovely</b> lakes"), ("Devon", "Cork"), ("Aberdeen", "Donegal")]   # English places in the English and maths units
PLACE += [(r"\b([Tt])hen rename 10 for 1 in the next column", r"\1hen carry 1 to the next column"), (r"\brenamed for (?=\d)", "renamed as "), (r"(€(?:</b>)? and (?:<b>)?)p\b", r"\1c"), (r"\bthe € and p\b", "the € and c")]
SF = [(r"\bStandard form\b", "Scientific notation"), (r"\bstandard form\b", "scientific notation"), (r"\bStandard Form\b", "Scientific Notation")]
def fix(s, sf):
    if "<circle" in s and "xchange" not in s and "Naas" not in s and "radient" not in s and not sf: return s
    for a, b in PLACE + (R if sf is not None else []) + (SF if sf else []): s = re.sub(a, b, s)
    if sf is not None or ENG:
        s = re.sub(r"\b(in,?|to|around) Cornwall\b", lambda m: m.group(1) + (" Wicklow" if "Eden" in s or "Glendalough" in s or "extra information" in s else " Kerry"), s)
        s = re.sub(r"\bHull\b", "Galway", s)
        for a, b in TOWNS: s = s.replace(a, b)
    return s
ENG = False
def walk(o, sf, k=None):
    if isinstance(o, str): return o if k in ("slug", "standard_url", "updated", "pdf_url", "country", "grade", "subject", "more") else fix(o, sf)
    if isinstance(o, list): return [walk(x, sf) for x in o]
    if isinstance(o, dict): return {a: walk(b, sf, a) for a, b in o.items()}
    return o
if __name__ == "__main__":
    n = 0
    for p in sorted(glob.glob(ROOT + "/content/ie/*/*/*.json")):
        raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        sf = p.endswith("/standard-form.json") or p.endswith("second-year/real-life-graphs.json")
        ENG = "/english/" in p
        if "/maths/" not in p: sf = None
        e = walk(d, sf)
        if isinstance(d.get("more"), str):
            m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); w = walk(m, sf)
            if w != m: e["more"] = base64.b64encode(gzip.compress(json.dumps(w, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9, mtime=0)).decode()
        if e != d:
            n += 1
            if "--dry" not in sys.argv: open(p, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if "\n " in raw[:200] else None) + ("\n" if raw.endswith("\n") else ""))
    print(n, "units changed")
