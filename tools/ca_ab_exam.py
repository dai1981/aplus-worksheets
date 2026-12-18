# -*- coding: utf-8 -*-
"""
Alberta provincial assessments, 1000 questions per unit (50 sets × 20, easy → exam level):
  subject `pat` (Provincial Achievement Tests): grade-6-mathematics, grade-6-english-language-arts, grade-6-science,
                                               grade-9-mathematics, grade-9-english-language-arts, grade-9-science
  subject `diploma-exams`: mathematics-30-1, mathematics-30-2, english-30-1, english-30-2, biology-30, chemistry-30,
                           physics-30, science-30

  python3 tools/ca_ab_exam.py grade-9-science [slug|n …] [--dry]

Same engine as tools/ca_eqao.py (sources in tools/ca_ab_exam_units.py): this site's Alberta math units, new variants
of the BC units they were made from, and BC, Ontario, Australian, Indian and US units, all turned into Alberta wording
(ab_port: Alberta places, GST only). seed: 3600000 + 1000 × assessment + sort.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ca_eqao as E
import uk_gcse_exam as G
import ab_port as AB

E.CONF.update(units="ca_ab_exam_units", country="ca-ab", seed=3600000, tag="ab")
G.LEAK = re.compile(G.LEAK.pattern.replace(r"HST\b", r"HST\b|Ontario|EQAO|OSSLT|\bFSA\b|Australian?|Queensland|New South Wales|"
                                           r"NCERT|CBSE|\bIndia\b|(?<!Status )\bIndian\b(?! Act)|rupees?|Delhi|Mumbai|Singapore"))
E.DROP = re.compile(E.DROP.pattern.replace("sales tax|GST|", "HST|PST|"), re.I)


class _Flag(list):
    def __setitem__(self, i, v):        # ca_eqao.make decides by the slug; here every *mathematics* assessment is math
        pass


E.MATH = _Flag([True])
_make = E.make


CUR = [None, None]
SS_DROP = re.compile(r"Congress|Federal Reserve|\bthe Fed\b|Founding Fathers|Electoral College|Bill of Rights|Supreme Court(?! of Canada)|\bPresident\b|"
                     r"state legislature|Declaration of Independence|Constitutional Convention|[Aa]mendment|Washington, D|\bdollar bills?\b")
SS_DROP_LOW = re.compile(r"United States|\bAmerica|Native American")


def make(sect, u, sort, dry):
    list.__setitem__(E.MATH, 0, "mathematics" in sect)
    CUR[0], CUR[1] = sect, u
    if u.get("data"):
        import ab_ss
        ab_ss.register(u["own"].split(":")[0], u["data"])
    return _make(sect, u, sort, dry)


E.make = make
_ok = G.ok_item
CA = [(re.compile(r"\b(\w{2,}?)is(e|ed|es|ing|ation|ations)\b"), None)]
KEEP_ISE = {"wise", "rise", "rised", "advertise", "advertised", "advertising", "advertises", "exercise", "exercised", "exercises", "exercising", "promise", "promised",
            "promises", "promising", "surprise", "surprised", "surprises", "surprising", "otherwise", "precise", "concise", "noise", "praise", "praised", "raise", "raised",
            "raises", "raising", "arise", "arises", "arising", "arisen", "revise", "revised", "revises", "revising", "supervise", "supervised", "televise", "televised",
            "compromise", "compromised", "despise", "despised", "devise", "devised", "disguise", "disguised", "enterprise", "expertise", "franchise", "improvise",
            "improvised", "merchandise", "paradise", "premise", "premises", "comprise", "comprises", "comprised", "chastise", "excise", "incise", "poise", "poised",
            "treatise", "cruise", "bruise", "bruised", "turquoise", "tortoise", "porpoise", "anise", "concise", "demise", "guise", "mise", "vise", "elise", "louise",
            "denise", "paradise", "advise", "advised", "advises", "advising", "precise", "chemise", "expertise"}
UKW = [(r"\binverted commas\b", "quotation marks"), (r"\bInverted commas\b", "Quotation marks"), (r"\bfull stops?\b", lambda m: "periods" if m.group(0).endswith("s") else "period"),
       (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\banalys(e|ed|es|ing)\b", lambda m: "analyz" + m.group(1)),
       (r"\bMum\b", "Mom"), (r"\bmum\b", "mom"), (r"\bholidays\b", "vacations"), (r"\bsemi-colon", "semicolon"), (r"\b(\w+) pounds for\b", r"\1 dollars for"), (r"\bhigh street\b", "main street"), (r"\bHigh street\b", "Main street"), (r"\bSemi-colon", "Semicolon")]


IZE_OK = {"criticise", "criticised", "criticises", "criticising", "prioritise", "prioritised", "summarise", "summarised", "summarises", "summarising",
          "categorise", "categorised", "memorise", "memorised", "theorise", "minimise", "minimised", "maximise", "maximised", "emphasise", "emphasised",
          "emphasises", "emphasising", "characterise", "characterised", "organise", "organised", "organises", "organising", "recognise", "recognised",
          "recognises", "recognising", "realise", "realised", "realises", "realising", "visualise", "visualised", "symbolise", "symbolised", "symbolises",
          "symbolising", "satirise", "satirised", "patronise", "patronised", "romanticise", "romanticised", "agonise", "apologise", "apologised"}


def _ize(m):
    w = m.group(0)
    if w.lower() in KEEP_ISE or len(m.group(1)) < 3 or re.search(r"(wis|ris|practis|cis|pris|vis|mis|nois|cruis|bruis|pois|prais)(e|ed|es|ing)$", w.lower()) and w.lower() not in IZE_OK:
        return w
    return m.group(1) + "iz" + m.group(2)


def ca(t):
    """British -ise and school words to Canadian (outside tags)"""
    parts = re.split(r"(<[^>]+>)", t or "")
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        p = CA[0][0].sub(_ize, p)
        for a, b in UKW:
            p = re.sub(a, b, p)
        parts[i] = p
    return "".join(parts)



def _ss_bad(it):
    if not (CUR[0] or "").endswith("social-studies") and "social-studies-30" not in (CUR[0] or ""):
        return False
    t = G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))
    u = CUR[1] or {}
    return bool(SS_DROP.search(t) or (CUR[0].startswith("grade-6") and SS_DROP_LOW.search(t)) or (u.get("drop") and re.search(u["drop"], t)))


def ok_item(it):
    if not it.pop("_own", 0) and _ss_bad(it):
        return False
    if E.MATH[0]:
        x = AB.conv_item(it)
        if x is None:
            return False
        it.update(x)
    else:
        it["q"], it["e"] = ca(AB.ab_text(it["q"])), ca(AB.ab_text(it.get("e", "")))
        it["c"] = [ca(AB.ab_text(c)) for c in it["c"]]
    for k in ("q", "e"):
        it[k] = big(it.get(k, ""))
    it["c"] = [big(c) for c in it["c"]]
    return _ok(it)


BIG = re.compile(r"(?<![\d.,\u00a0#])(\d{5,})(?![\d.,])")


def big(t):
    """5-digit and longer whole numbers with spaces (12 345), outside tags; ξ (universal set) → U"""
    parts = re.split(r"(<[^>]+>)", t or "")
    for i, p in enumerate(parts):
        if not p.startswith("<"):
            parts[i] = BIG.sub(E._num, p).replace("ξ", "U")
    return "".join(parts)


G.ok_item = ok_item
_texts = E.texts


def texts(u):
    if u.get("body"):
        return u["body"], u["faq"]
    body, faq = _texts(u)
    body = AB.page_text(body)
    out = []
    for f in faq:
        q, a = AB.ab_text(f["q"]), AB.page_text(f["a"])
        if AB.FAQ_BAD.search(q + " " + a) or G.LEAK.search(G.plain(q + " " + a)):
            continue
        out.append({"q": q, "a": a})
    return body, out


E.texts = texts

if __name__ == "__main__":
    E.main()
