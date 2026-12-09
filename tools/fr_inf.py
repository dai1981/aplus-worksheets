# -*- coding: utf-8 -*-
"""
France / Informatique。country `fr`、subject `informatique`（name「Informatique」）、grade `seconde`（SNT）・`premiere`・`terminale`（spécialité NSI）。
  SNT : programme de sciences numériques et technologie de seconde (BO spécial n° 1 du 22 janvier 2019)
  NSI : programmes de l’enseignement de spécialité numérique et sciences informatiques de première (BO spécial n° 1 du 22 janvier 2019) et de terminale (BO spécial n° 8 du 25 juillet 2019)
  単元は fr_i10（seconde）・fr_i11（première）・fr_i12（terminale）の UNITS()
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [étapes], réponse)], mist[(erreur, correction)], faq[], sets=lambda K: [(série, [(maker, n)])] × 5)
  K は fr_sci.K（P・G・TF・B・F）、問題は fr_inf_gen。python3 fr_inf.py premiere [slug|番号]   seed は 190000 + 1000 × n + 番号
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import fr_common
import fr_sci
from fr_sci import K, contr, nbn

UPDATED = "2026-12-07"
GR = {"6e": (6, "6e", "Informatique", "fr_icol:U6"), "5e": (7, "5e", "Informatique", "fr_icol:U7"), "4e": (8, "4e", "Informatique", "fr_icol:U8"),
      "3e": (9, "3e", "Informatique", "fr_icol:U9"), "seconde": (10, "seconde", "SNT", "fr_i10"), "premiere": (11, "première", "NSI", "fr_i11"), "terminale": (12, "terminale", "NSI", "fr_i12")}
URL = {"seconde": "https://www.education.gouv.fr/bo/19/Special1/MENE1901641A.htm", "premiere": "https://www.education.gouv.fr/bo/19/Special1/MENE1901633A.htm",
       "terminale": "https://www.education.gouv.fr/bo/19/Special8/MENE1921247A.htm"}
DOM = {"IN": "Internet", "WE": "Le Web", "RS": "Les réseaux sociaux", "DS": "Les données structurées et leur traitement", "LC": "Localisation, cartographie et mobilité",
       "IE": "Informatique embarquée et objets connectés", "PH": "La photographie numérique", "PR": "Programmation",
       "HI": "Histoire de l’informatique", "RD": "Représentation des données", "TD": "Traitement de données en tables", "IH": "Interactions entre l’homme et la machine sur le Web",
       "AR": "Architectures matérielles et systèmes d’exploitation", "LP": "Langages et programmation", "AL": "Algorithmique",
       "SD": "Structures de données", "BD": "Bases de données",
       "AP": "Algorithmique et programmation", "ID": "Information et données", "EN": "Environnement numérique",
       "PS": "Protection et sécurité", "CO": "Développement durable et numérique"}
COL = ("6e", "5e", "4e", "3e")
URL_CRCN = "https://eduscol.education.fr/721/evaluer-et-certifier-les-competences-numeriques"
BAD = re.compile(r"[぀-ヿ㐀-鿿豈-﫿가-힯ßäöü]")


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def quotes(h):
    return "".join(p if p.startswith("<") else p.replace('"', "&quot;").replace("'", "&#39;") for p in re.split(r"(<[^>]+>)", h))


def esc(t):
    t = nbn(contr(t)).replace("...", "…")
    return quotes(fr_common.fp(t))


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s)
    assert not BAD.search(t), ("caractère", where, t[:80])
    assert "\\" not in s, where
    assert "  " not in t.strip(), ("espaces", where, t[:80])
    assert '"' not in t and "'" not in t, ("guillemets", where, t[:80])
    t2 = re.sub(r"<span class='code'>.*?</span>", "", s)
    t2 = re.sub(r"<[^>]+>", "", t2)
    assert " ," not in t2 and " ." not in t2.replace(" …", ""), ("ponctuation", where, t2[:80])
    assert not re.search(r" [?!:;]", t2), ("espace insécable", where, t2[:80])
    return s


def build(grade, u, sort):
    n, gname, subj, _ = GR[grade]
    u = dict(u, title=fr_common.fp(u["title"]), short=fr_common.fp(u["short"]))
    U_ = Unit(190000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        s["title"] = esc(s["title"])
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(c) for c in x["c"]]
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    ex = [fr_sci.example(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]]
    body = fr_sci.lesson([esc(t) for t in u["think"]], ex, [(esc(a), esc(b)) for a, b in u["mist"]])
    fq = [(esc(q), esc(a)) for q, a in u["faq"]]
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"]):
        assert "<" not in s, s
    kb, ks, std, what = (esc(x) for x in (u["kb"], u["ks"], u["std"], u["what"]))
    for s in (u["title"], u["short"], kb, ks, std, what, body) + tuple(a + b for a, b in fq):
        ok_text(s, u["slug"])
    assert len(u["title"]) <= 60 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    if grade in COL:
        url = URL_CRCN if u["dom"] != "AP" else (fr_common.STD_URL_C3 if grade == "6e" else fr_common.STD_URL_C4)
        if u["dom"] == "AP":
            code = "Collège, %s · Algorithmique et programmation (mathématiques et technologie)" % gname
            tail = " (résumé du thème algorithmique et programmation des programmes de mathématiques et de technologie du %s)" % ("cycle 3" if grade == "6e" else "cycle 4")
        else:
            code = "Collège, %s · Compétences numériques (CRCN) · %s" % (gname, dom)
            tail = " (résumé du cadre de référence des compétences numériques, CRCN, évalué par Pix)"
    elif grade == "seconde":
        code = "Programme de SNT · %s" % dom
        tail = " (résumé du programme de sciences numériques et technologie de seconde, BO spécial n° 1 du 22 janvier 2019)"
    else:
        code = "Spécialité NSI de %s · %s" % (gname, dom)
        tail = " (résumé du programme de l’enseignement de spécialité numérique et sciences informatiques de %s, %s)" % (
            gname, "BO spécial n° 1 du 22 janvier 2019" if grade == "premiere" else "BO spécial n° 8 du 25 juillet 2019")
    seo = "%s – %s %s : fiches et exercices corrigés" % (u["short"], subj, gname)
    lvl = ("au collège, " + gname) if grade in COL else "%s %s" % (subj, gname)
    write_unit("fr", "informatique", grade, {
        "slug": u["slug"], "title": u["title"], "seo_title": seo, "short_title": u["short"], "domain": dom, "standard_code": code,
        "standard_url": url if grade in COL else URL[grade], "standard_text": fr_common.fp(std + tail),
        "meta_desc": fr_common.fp("%s (informatique %s) : %s. 100 exercices corrigés en ligne avec explications et une fiche à imprimer avec corrigé." % (u["short"], lvl, what) if grade in COL else "%s en %s (%s) : %s. 100 exercices corrigés en ligne avec explications et une fiche à imprimer avec corrigé." % (u["short"], subj, gname, what)),
        "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    grade = sys.argv[1]
    only = sys.argv[2:]
    m, _, fn = GR[grade][3].partition(":")
    for i, u in enumerate(getattr(importlib.import_module(m), fn or "UNITS")()):
        if only and u["slug"] not in only and str(i + 1) not in only:
            continue
        build(grade, u, i + 1)
        print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import fr_inf
    fr_inf.main()
