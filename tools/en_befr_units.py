# -*- coding: utf-8 -*-
"""
Belgique (Fédération Wallonie-Bruxelles) / Anglais. country `be-fr`, subject `english`（name「Anglais」）, grade `p3`〜`p6`・`s1`〜`s6`.
  Les unités de France / Anglais（en_fr_<grade>.py）sont réutilisées et écrites à la belge（be_common._fr_node : septante, dîner/souper,
  CE1D, CESS, P3…S6, villes belges）. Les exercices sont refaits avec en_fr.P (nouveau seed).
    p3 = ce2, p4 = cm1, p5 = cm2, p6 = 6e, s1 = 5e, s2 = 4e, s3 = 3e, s4 = seconde, s5 = premiere, s6 = terminale
  python3 en_run.py be-fr s2 [numéro|slug …]     seed は 141000 + 100 × n + numéro（n は p3 3 … s6 12、足りないときは +7）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from fr_common import lesson, example, fp
import en_core
import en_vocab
import en_read
import en_fr
import en_fr_units as FU
import be_common as B

UPDATED = "2026-11-30"
SRC = {"p3": "ce2", "p4": "cm1", "p5": "cm2", "p6": "6e", "s1": "5e", "s2": "4e", "s3": "3e", "s4": "seconde", "s5": "premiere", "s6": "terminale"}
N = {g: i for i, g in enumerate(SRC, 3)}
ORDF = {1: "1re", 2: "2e", 3: "3e", 4: "4e", 5: "5e", 6: "6e"}
DOM = FU.DOM
STD_TC = "https://ifpc.cfwb.be/v5/documents/tc/refLM.pdf"
STD_SUP = "https://gallilex.cfwb.be/sites/default/files/imports/23977_001.pdf"
SWAP = [("in France", "in Belgium"), ("from France", "from Belgium"), ("to France", "to Belgium"), ("I lived in Lyon", "I lived in Liège"),
        ("the French school-leaving exam", "the Belgian school-leaving certificate"), ("France", "Belgium"),
        ("les SVT (la biologie)", "la biologie"), ("SVT", "biologie")]
POST = [("niveau B2 du CECRL en langue vivante A", "niveau B2 du CECR"), ("CECRL", "CECR")]


CUR = [""]


def gname(g):
    return ORDF[int(g[1])] + (" primaire" if g[0] == "p" else " secondaire")


B.FR_VILLES.pop("Nice", None)     # « Nice to meet you »
EN_BXL = re.compile(r"\b(in|to|from|visit|of|is|at|about|near|around|Is|Have you ever been to) Bruxelles\b")


def conv(s):
    if not isinstance(s, str):
        return s
    for a, b in SWAP:
        s = s.replace(a, b)
    s = B.apply(s, B._fr_node)
    s = EN_BXL.sub(r"\1 Brussels", s)
    s = re.sub(r"\bBruxelles (is|was|has|in May)\b", r"Brussels \1", s)
    s = s.replace("____ Bruxelles", "____ Brussels")
    for a, b in POST:
        s = s.replace(a, b)
    if CUR[0] == "s3":     # le CE1D est en fin de S2
        s = s.replace("préparer le CE1D", "préparer les examens").replace("au CE1D", "aux examens").replace("le CE1D", "les examens")
    return s


def check(s, where):
    bad = [w for w in B.leaks(s, B.FR_LEAKS) if w != "Français"]
    assert not bad, (where, bad, B.strip_tags(s)[:300])
    return s


def _item(it):
    it = dict(it)
    it["q"], it["e"] = conv(it["q"]), conv(it["e"])
    it["c"] = [conv(c) for c in it["c"]]
    return it


def _sets(u, seed):
    un = Unit(seed)
    R = un.R
    E = en_core.En(R, en_fr.P)
    V = en_vocab.Vocab(R, en_fr.P)
    X = en_read.Read(R, en_fr.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = FU._de_sets(kl, sl)(E, V, X)
        spec = [(t, mk) for t, (_, mk) in zip(titles, spec)]
    else:
        spec = u.sets(E, V, X)
    assert len(spec) == 5, u.slug
    sets = []
    for title, makers in spec:
        try:
            its = un.take(makers, 20)
        except AssertionError as e:
            raise AssertionError("%s / %s: %s" % (u.slug, title, e))
        its = [_item(x) for x in its]
        for x in its:
            check(x["q"] + " " + " ".join(x["c"]) + " " + x["e"], (u.slug, "item"))
            assert len({re.sub(r"\s+", " ", c).strip().lower() for c in x["c"]}) == len(x["c"]), (u.slug, x["c"])
        sets.append({"title": fp(conv(title)), "items": its})
    return un, sets


def build(grade, only=None):
    n = N[grade]
    CUR[0] = grade
    sup = grade[0] == "s" and int(grade[1]) >= 4
    mod = importlib.import_module("en_fr_" + SRC[grade])
    for i, u in enumerate(mod.UNITS, 1):
        if only and i not in only and u.slug not in only:
            continue
        for t in range(6):
            try:
                un, sets = _sets(u, 141000 + 100 * n + i + 7 * t)
                break
            except AssertionError as e:
                if "not enough" not in str(e) or t == 5:
                    raise
        balance(sets, un.R)
        f = lambda s: fp(conv(s))
        exs = [example(f(q), [f(x) for x in st], f(a)) for q, st, a in u.ex]
        body = lesson([f(x) for x in u.think], exs, [(f(a), f(b)) for a, b in u.mist])
        title, short, meta, kb, ks = f(u.title), f(u.short), f(u.meta), f(u.kb), f(u.ks)
        faq = [{"q": f(q), "a": f(a)} for q, a in u.faq]
        gn = gname(grade)
        if sup:
            code = "Compétences terminales · Langues modernes (anglais) · " + DOM[u.dom]
            std = f(u.std) + " (résumé ; compétences terminales et savoirs requis en langues modernes, humanités générales et technologiques, Fédération Wallonie-Bruxelles, %s ; objectif : niveau B2 du CECR)." % gn
            url = STD_SUP
        else:
            code = "Référentiel de langues modernes (tronc commun) · " + DOM[u.dom]
            std = f(u.std) + " (résumé ; référentiel de langues modernes du tronc commun, anglais en langue moderne, Fédération Wallonie-Bruxelles, %s)." % gn
            url = STD_TC
        for s in [title, short, meta, kb, ks, body, std] + [x["q"] + " " + x["a"] for x in faq]:
            check(s, u.slug)
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u.slug, len(title), len(kb), len(ks))
        write_unit("be-fr", "english", grade, {
            "slug": u.slug, "title": FU.plain(title),
            "seo_title": FU.plain(fp("%s – anglais %s : fiches et exercices corrigés" % (short, gn))),
            "short_title": FU.plain(short), "domain": DOM[u.dom], "standard_code": code,
            "standard_url": url, "standard_text": std,
            "meta_desc": FU.plain(meta), "key_big": FU.plain(kb), "key_sub": FU.plain(ks),
            "body_html": body, "faq": faq,
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
