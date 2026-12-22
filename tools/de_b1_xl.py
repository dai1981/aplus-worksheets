# -*- coding: utf-8 -*-
"""Explanations and instructions of the DTZ / Goethe-Zertifikat B1 practice in another language.
The German exercise stays German (texts, gap sentences, choices); instructions, explanations and
meta choices (Anzeige A, niemand, ...) are translated by the frame rules of a language pack
(de_b1_xl_en.py ...). An item whose explanation keeps an untranslated German frame is dropped."""
import re
import importlib

_PACKS = {}


def pack(lang):
    if lang not in _PACKS:
        _PACKS[lang] = importlib.import_module("de_b1_xl_" + lang)
    return _PACKS[lang]


PROT = re.compile(r"<span class='pas'>.*?</span>|<table.*?</table>|<svg.*?</svg>|„[^„“]*“|\b(?:z|d|u)\. (?:B|h|a)\.|\b(?:Dr|Nr|Str|ca|bzw|usw)\.", re.S)
GERMAN = re.compile(r"[äöüßÄÖÜ]|\b(der|die|das|dem|den|des|ist|sind|nicht|und|oder|mit|steht|stehen|man|ein|eine|einen|einem|einer|im|zu|auf|von|"
                    r"sich|Sie|ich|wir|er|es|werden|wird|wurde|passt|passen|richtig|falsch|Richtig|Falsch|nach|kommt|heißt|bei|für|aus|als|wie|"
                    r"Satz|Nomen|Artikel|bestimmter|unbestimmter|Uhr|Stock|Subjekte?|zeigt|Nebensatz|Bedeutung|beiden|nur|auch|noch|schon|hier|dort|kann|muss|soll|hat|haben|sein|Wort|Antwort|Thema|gehört|gehören)\b")


SPLIT = re.compile(r"(?<=[.!?])\s+(?!Stock\b)(?!(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\b)")


def nest(t):
    """„a „b“ c“ -> „a ‚b‘ c“"""
    out, d = [], 0
    for ch in t:
        if ch == "„":
            out.append("„" if d == 0 else "‚")
            d += 1
        elif ch == "“" and d > 0:
            d -= 1
            out.append("“" if d == 0 else "‘")
        else:
            out.append(ch)
    return "".join(out)


def mask(t):
    keep = []

    def f(m):
        keep.append(m.group(0))
        return "\u2060%d\u2060" % (len(keep) - 1)
    return PROT.sub(f, t), keep


def unmask(t, keep):
    for _ in range(3):
        t = re.sub("\u2060(\\d+)\u2060", lambda m: keep[int(m.group(1))], t)
    return t


def apply(rules, t):
    """rules work on one sentence at a time (^ and $ are its ends); a sentence takes the first rule that fits"""
    out = []
    for s in SPLIT.split(t):
        for pat, rep in rules:
            s2 = pat.sub(rep, s)
            if s2 != s:
                s = s2
                break
        out.append(s)
    return " ".join(out)


def residue(t, allow=None, german=None):
    """German left outside quotes, texts and tables (a pack may set its own GERMAN, e.g. without ä/ö for Swedish)"""
    if allow is not None:
        t = allow.sub(" ", t)
    m, _ = mask(t)
    m = re.sub(r"\u2060\d+\u2060", " ", m)
    m = re.sub(r"<[^>]+>", " ", m)
    return (german or GERMAN).findall(m)


def quote_known(e, sources):
    """a German sentence of the explanation that is also in the question or a choice is German material: quote it"""
    m_, keep = mask(e)

    def f(m):
        s = m.group(2)
        if len(s) > 6 and "\u2060" not in s and any(s in x for x in sources):
            return m.group(1) + "„%s“" % s
        return m.group(0)
    return unmask(re.sub(r"(^|(?<=[.!?:] ))([A-ZÄÖÜ0-9][^.!?:\u2060]*[.!?])", f, m_), keep)


def xl_e(it, P):
    plainq = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"</?(b|i|u|em|strong)>", "", it["q"])))
    filled = plainq.replace("____", str(it["c"][it["a"]]))
    e0 = it["e"]
    for a, b in P.NOTES:
        if e0 == a or e0.endswith(". " + a):
            e0 = e0[:len(e0) - len(a)] + b
            break
    for a, b in P.PRE:
        e0 = e0.replace(a, b)
    for a, b in getattr(P, "PRE_RE", []):
        e0 = a.sub(b, e0)
    e0 = quote_known(e0, [plainq, filled] + [str(x) for x in it["c"]])
    e, keep = mask(e0)
    return flat(nest(unmask(apply(P.RE, e), keep)))


def flat(t):
    """„‚A.‘ ‚B.‘“ -> „A. B.“ (a quote that only holds quotes)"""
    return re.sub(r"„((?:‚[^‚‘„“]*‘[ ]?)+)\.?“", lambda m: "„" + m.group(1).replace("‚", "").replace("‘", "").strip() + "“", t)


def xl(it, lang):
    if it is None:
        return None
    P = pack(lang)
    q, keep = mask(it["q"])
    q = unmask(apply(P.RQ, q), keep)
    c = [P.choice(x) if isinstance(x, str) else x for x in it["c"]]
    e = xl_e(it, P)
    if residue(e, P.ALLOW, getattr(P, "GERMAN", None)):
        return None
    if P.QLEFT.search(re.sub(r"<[^>]+>", " ", mask(q)[0])):
        return None
    if len({str(x).strip().lower() for x in c}) < 4:
        return None
    out = dict(it)
    out.update(q=q, c=c, e=e)
    return out
