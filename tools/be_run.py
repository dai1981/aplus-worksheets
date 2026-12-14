# -*- coding: utf-8 -*-
"""
België / Belgique: python3 tools/be_run.py vl|fr [graad …]
  vl: Vlaanderen（Nederland の nl_run・nl_sci の単元）→ content/be-vl/{wiskunde,science}/{kleuter,leerjaar-N,secundair-N,biologie,fysica,chemie}
  fr: Fédération Wallonie-Bruxelles（France の gen_fr_maths_*・fr_sci の単元）→ content/be-fr/{maths,science}/{p1…p6,s1…s6}
1 単元ずつ別のプロセスで、random.Random の seed に OFF（7000、問題が足りないときは +1000 ずつ）を足して作る。
問題（mcq・it）は作った時点でベルギー式に直し、他国の語（VL_LEAKS・FR_LEAKS）が残る問題は作り直させる。
"""
import glob
import json
import os
import random
import re
import runpy
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

VL_STD_BASIS = "https://www.vlaanderen.be/onderwijs-en-vorming/leerstof/onderwijsdoelen/nieuwe-minimumdoelen-in-het-basisonderwijs"
VL_STD_SEC = "https://onderwijsdoelen.be"
FR_STD_MATH = "https://ifpc.cfwb.be/v5/documents/tc/refMATH.pdf"
FR_STD_SCI = "https://ifpc.cfwb.be/v5/documents/tc/refSCIENCES.pdf"
FR_STD_SUP = "https://gallilex.cfwb.be/sites/default/files/imports/41032_001.pdf"
VL_STD_DIG = "https://www.vlaanderen.be/kenniscentrum-digisprong/themas/ict-beleid-van-je-school/ict-en-digitale-competenties-in-de-onderwijsdoelen-bereid-je-leerlingen-voor-op-de-digitale-toekomst"
FR_STD_FMTTN = "https://ifpc.cfwb.be/v5/documents/tc/refFMTTN.pdf"
FR_STD_INF = "https://eurydice.eacea.ec.europa.eu/fr/eurypedia/belgium-french-community/enseignement-et-apprentissage-au-niveau-secondaire-superieur"
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)

ORD = {1: "1ste", 2: "2de", 3: "3de", 4: "4de", 5: "5de", 6: "6de"}
ORDF = {1: "1re", 2: "2e", 3: "3e", 4: "4e", 5: "5e", 6: "6e"}

# (bron-graad, be-graad)
VL_MATH = [("groep-1-2", "kleuter")] + [("groep-%d" % g, "leerjaar-%d" % (g - 2)) for g in range(3, 9)] + [("klas-%d" % k, "secundair-%d" % k) for k in (1, 2, 3)]
# 2de・3de graad：Nederland wiskunde A/B の単元を学年ごとに（(bron-graad, nummer)、並び順が sort）
VL_EXTRA = {"secundair-4": [("wiskunde-b", 1), ("wiskunde-b", 2), ("wiskunde-a", 1), ("wiskunde-a", 2), ("wiskunde-b", 7), ("wiskunde-a", 6)],
            "secundair-5": [("wiskunde-a", 3), ("wiskunde-a", 4), ("wiskunde-b", 3), ("wiskunde-b", 8), ("wiskunde-b", 9), ("wiskunde-b", 10), ("wiskunde-a", 7)],
            "secundair-6": [("wiskunde-a", 5), ("wiskunde-b", 4), ("wiskunde-b", 5), ("wiskunde-b", 6), ("wiskunde-a", 8), ("wiskunde-a", 9)]}
VL_SCI = VL_MATH + [("biologie", "biologie"), ("natuurkunde", "fysica"), ("scheikunde", "chemie")]
FR_MATH = [("cp", "p1"), ("ce1", "p2"), ("ce2", "p3"), ("cm1", "p4"), ("cm2", "p5"), ("6e", "p6"), ("5e", "s1"), ("4e", "s2"), ("3e", "s3"),
           ("seconde", "s4"), ("premiere", "s5"), ("terminale", "s6")]
FR_SCI = FR_MATH
VL_INF = [("klas-%d" % k, "secundair-%d" % k) for k in (1, 2, 3, 4)]
FR_INF = [("6e", "p6"), ("5e", "s1"), ("4e", "s2"), ("3e", "s3"), ("seconde", "s4"), ("premiere", "s5"), ("terminale", "s6")]
FR_FRA = [("cp", "p1"), ("ce1", "p2"), ("ce2", "p3"), ("cm1", "p4"), ("cm2", "p5"), ("6e", "p6"), ("5e", "s1"), ("4e", "s2"), ("3e", "s3"),
          ("seconde", "s4"), ("premiere", "s5")]
FR_STD_FRA = "https://ifpc.cfwb.be/v5/documents/tc/refFRALA.pdf"
VL_NED = [("groep-%d" % g, "leerjaar-%d" % (g - 2)) for g in range(3, 9)] + [("klas-%d" % k, "secundair-%d" % k) for k in (1, 2, 3)]
SKIP = {("vl", "science", "water-in-nederland")}
SLUG = {("vl", "dieren-in-nederland"): "dieren-in-belgie", ("fr", "orthographe-grammaticale-pour-le-brevet"): "orthographe-grammaticale-pour-le-ce1d"}


def gname(comm, g):
    if comm == "vl":
        if g == "kleuter":
            return "3de kleuterklas"
        if g.startswith("leerjaar-"):
            return ORD[int(g[-1])] + " leerjaar"
        if g.startswith("secundair-"):
            return ORD[int(g[-1])] + " jaar secundair"
        return g.capitalize()
    n = int(g[1])
    return ORDF[n] + (" primaire" if g[0] == "p" else " secondaire")


# ------------------------------------------------------------ één eenheid（in een eigen proces）
def one(comm, kind, sgrade, src, bgrade, off):
    _R = random.Random

    class RR(_R):
        def __init__(self, x=None):
            if isinstance(x, int):
                x = x + off
            super().__init__(x)
    random.Random = RR

    import ws_common
    import be_common as B
    global REAL_WRITE
    REAL_WRITE = ws_common.write_unit
    node = B._ned_node if kind == "nlf" else B._vl_node if comm == "vl" else (B._fra_node if kind == "frf" else B._fr_node)
    lk = B.NED_LEAKS if kind == "nlf" else B.VL_LEAKS if comm == "vl" else (B.FRA_LEAKS if kind == "frf" else B.FR_LEAKS)
    got = []

    drop = B.NED_DROP if kind == "nlf" else B.VL_DROP if comm == "vl" else (B.FRA_DROP if kind == "frf" else B.FR_DROP)

    def fix_item(itm):
        if not itm:
            return itm
        raw = itm["q"] + " " + " ".join(itm["c"]) + " " + itm["e"]
        if any(d in raw for d in drop):
            return None
        if comm == "fr" and kind != "frf" and "habitant" in itm["q"]:
            itm = B.fr_cities_to_letters(itm)
        itm = dict(itm)
        itm["q"], itm["e"] = B.apply(itm["q"], node), B.apply(itm["e"], node)
        itm["c"] = [B.apply(c, node) for c in itm["c"]]
        if B.leaks(itm["q"] + " " + " ".join(itm["c"]) + " " + itm["e"], lk):
            return None
        if len({re.sub(r"\s+", " ", c).strip() if kind in ("frf", "nlf") else re.sub(r"\s+", " ", c).strip().lower() for c in itm["c"]}) != 4:
            return None
        return itm

    def cap(country, subject, grade, unit):
        got.append(unit)
    ws_common.write_unit = cap
    if comm == "vl":
        import nl_common
        om = nl_common.mcq
        nl_common.mcq = lambda *a, **k: fix_item(om(*a, **k))
        nl_common.write_unit = cap
    else:
        import fr_common
        om = fr_common.mcq
        fr_common.mcq = lambda *a, **k: fix_item(om(*a, **k))
        fr_common.write_unit = cap
    if kind in ("frf", "nlf"):
        import sci_common
        ot = sci_common.Unit.take

        def take(self, makers, n, **kw):
            def wrap(m):
                f, c = m if isinstance(m, tuple) else (m, None)
                g = lambda: fix_item(f())
                return (g, c) if c is not None else g
            return ot(self, [wrap(m) for m in makers], n, **kw)
        sci_common.Unit.take = take
        if kind == "nlf":
            import nl_ned
            nl_ned.write_unit = cap
            nl_ned.build(sgrade, nl_ned.units(sgrade)[int(src) - 1], int(src))
        else:
            import fr_fra
            fr_fra.write_unit = cap
            us = fr_fra.units(sgrade)
            fr_fra.build(sgrade, us[int(src) - 1], int(src))
    elif kind in ("nli", "fri"):
        orig = B.apply
        B.apply = lambda t, nd: "".join(p if p.startswith("<span class='code'>") else orig(p, nd) for p in CODE_RE.split(t)) if isinstance(t, str) else t
        sm = __import__("nl_sci" if kind == "nli" else "fr_sci")
        oi = sm.it
        sm.it = lambda *a, **k: fix_item(oi(*a, **k))
        mod = __import__("nl_inf" if kind == "nli" else "fr_inf")
        mod.write_unit = cap
        import importlib
        g = mod.GR[sgrade]
        if kind == "nli":
            us = importlib.import_module(g[1]).UNITS(sgrade)
        else:
            m, _, fn = g[3].partition(":")
            us = getattr(importlib.import_module(m), fn or "UNITS")()
        mod.build(sgrade, us[int(src) - 1], int(src))
    elif kind in ("nls", "frs"):
        sm = __import__("nl_sci" if kind == "nls" else "fr_sci")
        oi = sm.it
        sm.it = lambda *a, **k: fix_item(oi(*a, **k))
        sm.write_unit = cap
        sys.argv = ["x", sgrade, src]
        sm.main()
    elif kind == "nlm":
        import nl_run
        nl_run.build(nl_run.gnum(sgrade), int(src))
    else:
        sys.argv = [src]
        runpy.run_path(src, run_name="__main__")
    assert len(got) == 1, len(got)
    u = got[0]
    if kind == "nlm" and bgrade in VL_EXTRA:
        u = dict(u, sort=VL_EXTRA[bgrade].index((sgrade, int(src))) + 1)
    write_be(comm, kind, sgrade, bgrade, u, node, lk)


def _strip_paren(t):
    return re.sub(r"\s*\((?:samenvatting|résumé)[^()]*\)\.?\s*$", "", t).rstrip(" .")


def write_be(comm, kind, sgrade, bgrade, u, node, lk):
    import be_common as B
    sci = kind in ("nls", "frs")
    inf = kind in ("nli", "fri")
    fra = kind == "frf"
    ned = kind == "nlf"
    u = dict(u)
    slug = SLUG.get((comm, u["slug"]), u["slug"])
    for k in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "domain"):
        u[k] = B.apply(u[k], node)
    u["faq"] = [{"q": B.apply(f["q"], node), "a": B.apply(f["a"], node)} for f in u["faq"]]
    u["sets"] = [{"title": B.apply(s["title"], node), "items": s["items"]} for s in u["sets"]]
    summ = B.apply(_strip_paren(u["standard_text"]), node)
    gn = gname(comm, bgrade)
    dom = u["domain"]
    if ned:
        if bgrade.startswith("leerjaar-"):
            code = "Minimumdoelen Nederlands · %s" % dom
            url, std = VL_STD_BASIS, "%s (samenvatting; minimumdoelen Nederlands voor het basisonderwijs, Vlaanderen, %s)." % (summ, gn)
        else:
            code = "Eindtermen eerste graad · Nederlands · %s" % dom if bgrade in ("secundair-1", "secundair-2") else "Eindtermen tweede graad · Nederlands · %s" % dom
            url, std = VL_STD_SEC, "%s (samenvatting; eindtermen Nederlands secundair onderwijs, Vlaanderen, %s)." % (summ, gn)
        seo = "%s – Nederlands %s: werkbladen met oplossingen" % (u["short_title"], gn)
    elif fra:
        if bgrade[0] == "s" and int(bgrade[1]) >= 4:
            code = "Compétences terminales · Français · %s" % dom
            std = "%s (résumé ; compétences terminales en français, humanités générales et technologiques, dans le prolongement du référentiel de français et de langues anciennes du tronc commun, Fédération Wallonie-Bruxelles, %s)." % (summ, gn)
        else:
            code = "Référentiel de français et de langues anciennes (tronc commun) · %s" % dom
            std = "%s (résumé ; référentiel de français et de langues anciennes du tronc commun, Fédération Wallonie-Bruxelles, %s)." % (summ, gn)
        url = FR_STD_FRA
        seo = "%s – français %s : fiches et exercices corrigés" % (u["short_title"], gn)
    elif inf and comm == "vl":
        gr = "eerste graad" if bgrade in ("secundair-1", "secundair-2") else "tweede graad"
        code = "Eindtermen %s · Digitale competentie en mediawijsheid · %s" % (gr, dom)
        url = VL_STD_DIG
        std = "%s (samenvatting; eindtermen %s secundair onderwijs, sleutelcompetentie digitale competentie en mediawijsheid, Vlaanderen, %s)." % (summ, gr, gn)
        seo = "%s – informatica %s: werkbladen met oplossingen" % (u["short_title"], gn)
    elif inf and bgrade in ("p6", "s1", "s2", "s3"):
        code = "Référentiel de formation manuelle, technique, technologique et numérique (tronc commun) · %s" % dom
        url = FR_STD_FMTTN
        std = "%s (résumé ; référentiel de formation manuelle, technique, technologique et numérique du tronc commun, Fédération Wallonie-Bruxelles, %s)." % (summ, gn)
        seo = "%s – informatique %s : fiches et exercices corrigés" % (u["short_title"], gn)
    elif inf:
        code = "Humanités générales · Informatique · %s" % dom
        url = FR_STD_INF
        std = "%s (résumé ; contenus d’informatique du secondaire supérieur, dans le prolongement du référentiel de formation manuelle, technique, technologique et numérique du tronc commun, Fédération Wallonie-Bruxelles, %s)." % (summ, gn)
        seo = "%s – informatique %s : fiches et exercices corrigés" % (u["short_title"], gn)
    elif comm == "vl":
        if bgrade == "kleuter" or bgrade.startswith("leerjaar-"):
            doc = "minimumdoelen wetenschap en techniek" if sci else "minimumdoelen wiskunde"
            code = ("Minimumdoelen wetenschap en techniek · " if sci else "Minimumdoelen wiskunde · ") + dom
            url, std = VL_STD_BASIS, "%s (samenvatting; %s voor het basisonderwijs, Vlaanderen, %s)." % (summ, doc, gn)
        elif bgrade.startswith("secundair-"):
            gr = {1: "eerste", 2: "eerste", 3: "tweede", 4: "tweede", 5: "derde", 6: "derde"}[int(bgrade[-1])] + " graad"
            vak = "natuurwetenschappen" if sci else "wiskunde"
            code = "Eindtermen %s · %s" % (gr, vak.capitalize())
            url, std = VL_STD_SEC, "%s (samenvatting; eindtermen %s secundair onderwijs, %s, Vlaanderen)." % (summ, gr, vak)
        else:
            code = "Eindtermen derde graad · " + gn
            url, std = VL_STD_SEC, "%s (samenvatting; eindtermen derde graad secundair onderwijs, %s, Vlaanderen)." % (summ, gn.lower())
        if bgrade in ("biologie", "fysica", "chemie"):
            seo = "%s – %s (3de graad): werkbladen met oplossingen" % (u["short_title"], gn.lower())
        elif sci:
            seo = "%s – wetenschappen %s: werkbladen met oplossingen" % (u["short_title"], gn)
        else:
            seo = "%s – wiskunde %s: werkbladen met oplossingen" % (u["short_title"], gn)
    else:
        n = int(bgrade[1])
        sup = bgrade[0] == "s" and n >= 4
        if sup:
            code = "Compétences terminales · " + ("Sciences (%s)" % dom if sci else "Mathématiques")
            url = FR_STD_SUP
            std = "%s (résumé ; compétences terminales et savoirs requis, humanités générales et technologiques, Fédération Wallonie-Bruxelles, %s)." % (summ, gn)
        else:
            code = ("Référentiel de sciences (tronc commun) · " if sci else "Référentiel de mathématiques (tronc commun) · ") + dom
            url = FR_STD_SCI if sci else FR_STD_MATH
            std = "%s (résumé ; référentiel de %s du tronc commun, Fédération Wallonie-Bruxelles, %s)." % (summ, "sciences" if sci else "mathématiques", gn)
        seo = "%s – %s %s : fiches et exercices corrigés" % (u["short_title"], "sciences" if sci else "mathématiques", gn)
    if comm == "vl":
        u["meta_desc"] = re.sub(r"^Gratis wiskunde [AB]-werkbladen ASO:", "Gratis wiskundewerkbladen %s:" % gn, u["meta_desc"])
    u.update(slug=slug, seo_title=seo, standard_code=code, standard_url=url, standard_text=std, updated=B.UPDATED, pdf_url="")
    for k in ("title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text", "seo_title"):
        bad = B.leaks(u[k], lk)
        assert not bad, (slug, k, bad, B.strip_tags(u[k])[:300])
    for f in u["faq"]:
        bad = B.leaks(f["q"] + " " + f["a"], lk)
        assert not bad, (slug, "faq", bad, f["q"])
    for s in u["sets"]:
        assert not B.leaks(s["title"], lk), (slug, s["title"])
    for k in ("country", "subject", "grade"):
        u.pop(k, None)
    subj = "nederlands" if ned else "francais" if fra else ("informatica" if comm == "vl" else "informatique") if inf else "science" if sci else ("wiskunde" if comm == "vl" else "maths")
    REAL_WRITE("be-" + comm, subj, bgrade, u)


# ------------------------------------------------------------ alles
def jobs(comm, only):
    out = []
    if comm == "vl" and only and only[0] == "ned":
        import nl_ned
        for s, b in VL_NED:
            if only[1:] and b not in only[1:]:
                continue
            for i in range(1, len(nl_ned.units(s)) + 1):
                out.append(("nlf", s, str(i), b))
        return out
    if comm == "vl":
        import nl_run
        import nl_sci
        for s, b in VL_MATH:
            if only and b not in only:
                continue
            for i in range(1, len(nl_run.GRADES[nl_run.gnum(s)]) + 1):
                out.append(("nlm", s, str(i), b))
        for b, lst in VL_EXTRA.items():
            if only and b not in only:
                continue
            for s, i in lst:
                out.append(("nlm", s, str(i), b))
        for s, b in VL_SCI:
            if only and b not in only:
                continue
            for i, u in enumerate(nl_sci.units(s), 1):
                if ("vl", "science", u["slug"]) in SKIP:
                    continue
                out.append(("nls", s, str(i), b))
        import importlib
        import nl_inf
        for s, b in VL_INF:
            if only and b not in only and "inf" not in only:
                continue
            for i in range(1, len(importlib.import_module(nl_inf.GR[s][1]).UNITS(s)) + 1):
                out.append(("nli", s, str(i), b))
    else:
        if only and only[0] == "fra":
            import fr_fra
            for s, b in FR_FRA:
                if only[1:] and b not in only[1:]:
                    continue
                for i in range(1, len(fr_fra.units(s)) + 1):
                    out.append(("frf", s, str(i), b))
            return out
        import importlib
        import fr_inf
        for s, b in FR_INF:
            if only and b not in only and "inf" not in only:
                continue
            m, _, fn = fr_inf.GR[s][3].partition(":")
            for i in range(1, len(getattr(importlib.import_module(m), fn or "UNITS")()) + 1):
                out.append(("fri", s, str(i), b))
        if only == ["inf"]:
            return out
        import fr_sci
        for s, b in FR_MATH:
            if only and b not in only:
                continue
            for p in sorted(glob.glob(os.path.join(HERE, "gen_fr_maths_%s_*.py" % s))):
                out.append(("frm", s, p, b))
        for s, b in FR_SCI:
            if only and b not in only:
                continue
            for i, u in enumerate(fr_sci.units(s), 1):
                out.append(("frs", s, str(i), b))
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--one":
        one(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], int(sys.argv[7]))
        sys.exit(0)
    comm = sys.argv[1]
    only = sys.argv[2:]
    fails = []
    for kind, s, src, b in jobs(comm, only):
        ok = False
        for t in range(6):
            off = 7000 + 1000 * t
            r = subprocess.run([sys.executable, __file__, "--one", comm, kind, s, src, b, str(off)], capture_output=True, text=True, cwd=HERE)
            if r.returncode == 0:
                print(b, kind, os.path.basename(src), "ok", off, flush=True)
                ok = True
                break
            last = (r.stderr or r.stdout).strip().splitlines()[-1:]
        if not ok:
            print("FAIL", b, kind, s, os.path.basename(src), last, flush=True)
            fails.append((b, kind, s, src, last))
    print("fails:", len(fails))
