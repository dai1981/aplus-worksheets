# -*- coding: utf-8 -*-
"""
France / Anglais. country `fr`, subject `english`（name「Anglais」）, grade `ce1`〜`premiere`.
  Unités : en_fr_<grade>.py の UNITS（U のリスト、並び順が sort）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Grammaire / W Lexique / L Compréhension de l’écrit / K Interaction et médiation
    sets: lambda E, V, X: [(titre, [(maker, nombre)]) × 5]  ou  ref("klasse-5", "have-got", [5 titres])
          （ref は Deutschland の単元のセットの作り方を使い、題だけフランス語にする。問題はフランス語のパックで作る）
  python3 en_run.py fr 6e [numéro|slug …]     seed は 125000 + 100 × n + numéro（n は ce1 2 … premiere 11）
"""
import importlib
import random  # noqa: F401
import re
from sci_common import Unit
from ws_common import write_unit, balance
from fr_common import lesson, example, fp
import en_core
import en_vocab
import en_read
import en_fr
from en_de_units import bank  # noqa: F401

UPDATED = "2026-11-30"
N = {"ce1": 2, "ce2": 3, "cm1": 4, "cm2": 5, "6e": 6, "5e": 7, "4e": 8, "3e": 9, "seconde": 10, "premiere": 11, "terminale": 12}
LAB = {"ce1": "CE1", "ce2": "CE2", "cm1": "CM1", "cm2": "CM2", "6e": "6e", "5e": "5e", "4e": "4e", "3e": "3e", "seconde": "seconde", "premiere": "première", "terminale": "terminale"}
DOM = {"G": "Grammaire", "W": "Lexique", "L": "Compréhension de l’écrit", "K": "Interaction et médiation"}
STD_URL_EL = "https://www.education.gouv.fr/bo/2026/Hebdo12/MENE2602911A"
STD_URL = "https://www.education.gouv.fr/bo/2025/Hebdo22/MENE2504621A"
SRC_EL = "(résumé ; programmes de langues vivantes étrangères et régionales pour l’école élémentaire, arrêté du 26 février 2026, BO n° 12 du 19 mars 2026 ; objectif à l’entrée en 6e : niveau A1 du CECRL)"
SRC_CL = "(résumé ; programmes de langues vivantes étrangères pour le collège et le lycée, arrêté du 5 mai 2025, BO n° 22 du 29 mai 2025 ; objectif en fin de 3e : niveau A2, vers B1 du CECRL)"
SRC_LY = "(résumé ; programmes de langues vivantes étrangères pour le collège et le lycée, arrêté du 5 mai 2025, BO n° 22 du 29 mai 2025 ; objectif en fin de lycée : niveau B2 du CECRL en langue vivante A)"
# ce qui est propre à l’Allemagne dans les phrases anglaises
SWAP = [("in Germany", "in France"), ("from Germany", "from France"), ("I lived in Bonn", "I lived in Lyon")]


class U:
    def __init__(self, slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets):
        self.__dict__.update(locals())
        del self.__dict__["self"]


def ref(klasse, slug, titles):
    return ("ref", klasse, slug, titles)


def plain(t):
    assert not re.search(r"<[a-zA-Z/]", t), t
    assert "<" not in t, t
    return t


def _de_sets(klasse, slug):
    mod = importlib.import_module("en_de_k%d" % int(klasse.split("-")[1]))
    for u in mod.UNITS:
        if u.slug == slug:
            return u.sets
    raise KeyError((klasse, slug))


def _swap(it):
    for k in ("q", "e"):
        for a, b in SWAP:
            it[k] = it[k].replace(a, b)
    out = []
    for c in it["c"]:
        for a, b in SWAP:
            c = c.replace(a, b)
        out.append(c)
    it["c"] = out
    return it


def build(grade, units, only=None):
    n = N[grade]
    el, ly = n <= 5, n >= 10
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 125000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_fr.P)
        V = en_vocab.Vocab(R, en_fr.P)
        X = en_read.Read(R, en_fr.P)
        if isinstance(u.sets, tuple):
            _, kl, sl, titles = u.sets
            spec = _de_sets(kl, sl)(E, V, X)
            assert len(titles) == 5, u.slug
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
            sets.append({"title": fp(title), "items": [_swap(x) for x in its]})
        balance(sets, R)
        exs = [example(q, st, a) for q, st, a in u.ex]
        body = lesson(u.think, exs, u.mist)
        assert len(u.title) <= 60 and len(u.kb) <= 60 and len(u.ks) <= 150, (u.slug, len(u.title), len(u.kb), len(u.ks))
        area = "école élémentaire" if el else "lycée" if ly else "collège"
        write_unit("fr", "english", grade, {
            "slug": u.slug, "title": fp(plain(u.title)),
            "seo_title": fp(plain("%s – Anglais %s : fiches d’exercices corrigées" % (u.short, LAB[grade]))),
            "short_title": fp(plain(u.short)), "domain": DOM[u.dom],
            "standard_code": "Programme de langues vivantes (%s) · %s" % (area, DOM[u.dom]),
            "standard_url": STD_URL_EL if el else STD_URL,
            "standard_text": fp(u.std + " " + (SRC_EL if el else SRC_LY if ly else SRC_CL)),
            "meta_desc": fp(plain(u.meta)), "key_big": fp(plain(u.kb)), "key_sub": fp(plain(u.ks)),
            "body_html": body, "faq": [{"q": fp(q), "a": fp(a)} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
