# -*- coding: utf-8 -*-
"""Danish wording of dk/english: run after `en_run.py dk …` (then apply_distractors.py). Idempotent.  python3 tools/dk_eng_own.py"""
import glob, json, re
R = [(re.compile(a), b) for a, b in [
    (r"\bLet (efter|derefter)\b", r"Led \1"), (r"\blet (efter|derefter) (?!at)", r"led \1 "), (r"\bLet op stedet i\b", "Find stedet i"), (r", let, kontroller\b", ", find, tjek"),
    (r"\bsoverom\b", "soveværelse"), (r"\bpå sofan\b", "i sofaen"), (r"\bHvad betyder riding\? hester", "Hvad betyder riding? heste"), (r"(?<![a-zæøå])hester(?![a-zæøå])", "heste"), (r"\bJeg rejser bus til skolen\b", "Jeg tager bussen i skole"),
    (r"\btimeplan\b", "skema"), (r"\bpenn?fodralet\b", "penalhuset"), (r"\bJeg er sultent\b", "Jeg er sulten"), (r"\b12:e\b", "12."), (r"-grim, -ous", "-ful, -ous"), (r"\bcifre, navn, årsager\b", "tal, navne, årsager"), (r"\bKontroller cifre to ganger\b", "Tjek tallene to gange"), (r"\bAt overse cifre\b", "At overse tal"),
    (r"\bSpørger: Hvem siger\b", "Spørg: Hvem siger"), (r"\bat træffe din penneven\b", "at møde din penneven"), (r"\bveterinær\b", "dyrlæge"), (r"\buforutsigbar\b", "uforudsigelig"), (r"\bhjælper dig at forstå\b", "hjælper dig med at forstå"), (r"\bEleverne formulerer om\b", "Eleverne omformulerer"),
    (r"\bBe formelt om\b", "Bed formelt om"), (r"– og Forbind\b", "– og forbind"), (r"\bHvem\? Hvor\? Når\? Hvad\?", "Hvem? Hvor? Hvornår? Hvad?"), (r"\btellelig\b", "tællelig"), (r"\butellelige\b", "utællelige"), (r"\btellelige\b", "tællelige"),
    (r"\bHvilket spørgsmål er rigtig\b(?!t)", "Hvilket spørgsmål er rigtigt"), (r"\bSkoene her væk \(tæt på\)", "Skoene her (tæt på)"), (r"\bWhose = hvem sin\b", "Whose = hvis"), (r"\bWhen = når\b", "When = hvornår"), (r"\bligner dansk ord men\b", "ligner danske ord, men"),
    (r"\bSlik: cake\b", "Sødt: cake"), (r"\bsom netop har sket\b", "som netop er sket"), (r"\bsom havde sket før\b", "som var sket før"), (r"\bSige (prisen|pris)\b", r"Sig \1"), (r"\bved et tidspunkt i fremtiden\b", "på et tidspunkt i fremtiden"), (r"\ber noget klart\b", "er noget færdigt"),
    (r"\bdeler af dagen\b", "dele af dagen"), (r"\bakkurat nu\b", "lige nu"), (r"\bHandle: ", "Indkøb: "), (r"\bHøflig: please", "Høfligt: please"), (r"\bJa/nej-spørgsmål\b", "Ja/nej-spørgsmål"), (r"\bEt fyrværkeri er ____", "Et fyrværkeri er ____"), (r"\bBegynd en formel e-mail uden navn\b", "Begynd en formel e-mail uden navn"), (r"\bAfslut høflig\b(?!t)", "Afslut høfligt"),
    (r"\bvente på den for noget som foregår\b", "for noget, som foregår"), (r"\bikke novel\b(.{0,60}?)\bholiday\b", r"ikke novel\1short story"), (r"\bat overse benægtende\b", "at overse nægtelser"), (r"\bAt overse benægtende\b", "At overse nægtelser"), (r"\bLæder\b", "Lær"),
    (r"\bDet jeg behøver, er\b", "Det, jeg har brug for, er"), (r"\bman siger at\b", "man siger, at"), (r"\bat I vil se\b", "at I vil se"), (r"\ber forkert på engelsk\b", "er forkert på engelsk"), (r"\bmedier Svar: adgangskode", "medier Svar: adgangskode"),
    (r"\bGå til skolen\b", "Gå i skole"), (r"\bgå til skolen\b", "gå i skole"), (r"\bI got a gift\. \(for ”gift”\)", "I am gift. (for ”gift”)"), (r"\bI got married\.(?=</td>)", "I am married."), (r"\bFra ”farve” sættes\b", "Farven sættes"),
]]
def fix(t):
    for a, b in R: t = a.sub(b, t)
    return t
def walk(x):
    return fix(x) if isinstance(x, str) else [walk(y) for y in x] if isinstance(x, list) else {k: (v if k in ("slug", "country", "subject", "grade", "standard_url", "updated", "more") else walk(v)) for k, v in x.items()} if isinstance(x, dict) else x
if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob("content/dk/english/*/*.json")):
        s = open(f, encoding="utf-8").read(); u = json.loads(s); v = walk(u)
        if v != u:
            ind = 1 if s.startswith("{\n ") and not s.startswith("{\n  ") else 2 if s.startswith("{\n  ") else None
            for se in v["sets"]:
                for i in se["items"]: assert len(set(i["c"])) == 4, (f, i["q"])
            open(f, "w", encoding="utf-8").write(json.dumps(v, ensure_ascii=False, indent=ind, separators=(",", ":") if ind is None and '", "' not in s[:200] else None) + ("\n" if s.endswith("\n") else "")); n += 1
    print("dk_eng_own: %d units changed" % n)
