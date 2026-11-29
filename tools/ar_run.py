# -*- coding: utf-8 -*-
"""
Argentina: python3 tools/ar_run.py [mat|sci] [grado …]
  España の単元（gen_es_matematicas_*、es_sci）を 1 単元ずつ別のプロセスで、random.Random の seed に OFF（3000、問題が足りないときは +1000 ずつ）を
  足して作り、アルゼンチン式（ar_common）に直して content/ar/{matematica,science}/{N-grado,N-ano} に書く。
  España 1.º〜6.º de Primaria → 1.er〜6.º grado、1.º〜4.º de ESO → 1.er〜4.º año、1.º・2.º de Bachillerato → 5.º・6.º año（CCSS は使わない）。
  お金の単元（el-dinero・monedas-y-billetes）はユーロの硬貨・紙幣の絵なので使わない。
"""
import glob
import os
import random
import re
import runpy
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

NAP = {("mat", 1): "https://www.educ.ar/recursos/132575/nap-educacion-primaria-primer-ciclo",
       ("mat", 2): "https://www.educ.ar/recursos/132576/nap-educacion-primaria-segundo-ciclo",
       ("mat", 3): "https://www.educ.ar/recursos/110570/nap-matematica-educacion-secundaria-ciclo-b%C3%A1sico",
       ("mat", 4): "https://www.educ.ar/recursos/132578/nap-matematica-educacion-secundaria-ciclo-orientado",
       ("sci", 1): "https://www.educ.ar/recursos/132575/nap-educacion-primaria-primer-ciclo",
       ("sci", 2): "https://www.educ.ar/recursos/132576/nap-educacion-primaria-segundo-ciclo",
       ("sci", 3): "https://www.educ.ar/recursos/110571/nap-ciencias-naturales-educacion-secundaria-ciclo-basico",
       ("sci", 4): "https://www.educ.ar/recursos/132579/nap-ciencias-naturales-educacion-secundaria-ciclo-orientado"}
CICLO = {1: "primer ciclo de la educación primaria", 2: "segundo ciclo de la educación primaria", 3: "ciclo básico de la educación secundaria", 4: "ciclo orientado de la educación secundaria"}
CICLO_S = {1: "primer ciclo", 2: "segundo ciclo", 3: "ciclo básico", 4: "ciclo orientado"}
DOM_MAT = {"Sentido numérico": "Número y operaciones", "Sentido de la medida": "Geometría y medida", "Sentido espacial": "Geometría y medida",
           "Sentido algebraico": "Álgebra y funciones", "Sentido estocástico": "Probabilidad y estadística"}
DOM_SCI = {"La vida en nuestro planeta": "Los seres vivos", "Materia, fuerzas y energía": "Los materiales y el mundo físico",
           "Iniciación en la actividad científica": "La indagación científica", "Tecnología y digitalización": "Tecnología"}
SKIP = {"el-dinero", "monedas-y-billetes", "riesgos-geologicos"}   # riesgos-geologicos: terremotos e inundaciones de España
ES_MAT = [("1", "1-primaria"), ("2", "2-primaria"), ("3", "3-primaria"), ("4", "4-primaria"), ("5", "5-primaria"), ("6", "6-primaria"),
          ("1eso", "1-eso"), ("2eso", "2-eso"), ("3eso", "3-eso"), ("4eso", "4-eso"), ("1bach", "1-bachillerato"), ("2bach", "2-bachillerato")]


def ciclo(ag):
    n = int(ag[0])
    if ag.endswith("grado"):
        return 1 if n <= 3 else 2
    return 3 if n <= 3 else 4


# ------------------------------------------------------------ 1 単元（別のプロセスで）
def one(kind, esg, src, off):
    _R = random.Random

    class RR(_R):
        def __init__(self, x=None):
            if isinstance(x, int):
                x = x + off
            super().__init__(x)
    random.Random = RR

    import ar_common as A
    import ws_common
    import fr_common
    import es_common
    global REAL_WRITE
    REAL_WRITE = ws_common.write_unit
    sci = kind == "sci"
    got = []

    def cap(country, subject, grade, unit):
        got.append(unit)
    ws_common.write_unit = cap
    es_common.write_unit = cap
    opu = fr_common.pick_unique

    def pu(rnd, maker, n, seen=None, tries=6000):
        def mk():
            return A.fix_item(maker(), sci)
        mk.__name__ = getattr(maker, "__name__", "mk")
        return opu(rnd, mk, n, seen, tries)
    fr_common.pick_unique = pu
    es_common.pick_unique = pu
    if sci:
        import sci_common
        ot = sci_common.Unit.take

        def take(self, makers, n, tries=6000, cap=6):
            def w(m):
                f = m[0] if isinstance(m, tuple) else m

                def g():
                    return A.fix_item(f(), True)
                return (g, m[1]) if isinstance(m, tuple) else g
            return ot(self, [w(m) for m in makers], n, tries, cap)
        sci_common.Unit.take = take
        import es_sci
        es_sci.write_unit = cap
        sys.argv = ["x", esg, src]
        es_sci.main()
    else:
        sys.argv = [src]
        runpy.run_path(src, run_name="__main__")
    assert len(got) == 1, len(got)
    write_ar(kind, esg, got[0])


def _strip_paren(t):
    return re.sub(r"\s*\(resumen[^()]*\)\.?\s*$", "", t).rstrip(" .")


def write_ar(kind, esg, u):
    import ar_common as A
    sci = kind == "sci"
    ag = A.GRADE[esg]
    gn = A.gname(ag)
    c = ciclo(ag)
    u = dict(u)
    for k in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html"):
        u[k] = A.apply(A.money_body(u[k]), sci)
    u["faq"] = [{"q": A.apply(A.money_body(f["q"]), sci), "a": A.apply(A.money_body(f["a"]), sci)} for f in u["faq"]]
    sets = []
    for s in u["sets"]:
        items = []
        for it in s["items"]:
            assert it.get("_ar"), ("not converted", it["q"][:120])
            it = dict(it)
            it.pop("_ar", None)
            items.append(it)
        sets.append({"title": A.apply(s["title"], sci), "items": items})
    u["sets"] = sets
    dom = u["domain"]
    if sci:
        dom = DOM_SCI.get(dom, dom)
        area = "Ciencias Naturales"
    else:
        dom = DOM_MAT[dom]
        area = "Matemática"
    summ = A.apply(_strip_paren(u["standard_text"]), sci)
    code = "NAP %s, %s · %s" % (area, CICLO_S[c], dom)
    std = "%s (resumen; Núcleos de Aprendizajes Prioritarios de %s, %s, Consejo Federal de Educación)." % (summ, area, CICLO[c])
    if sci and c == 4 and dom in ("Física", "Química", "Biología"):
        subj = dom
    else:
        subj = area
    seo = "%s – %s %s: fichas con respuestas" % (u["short_title"], subj, gn)
    meta = re.sub(r"^Fichas de [Mm]atemáticas", "Fichas de Matemática", u["meta_desc"])
    meta = meta.replace("matemáticas de", "Matemática de").replace("ejercicios con soluciones", "ejercicios con respuestas").replace("imprimir con soluciones", "imprimir con respuestas")
    u.update(domain=dom, seo_title=seo, standard_code=code, standard_url=NAP[(kind, c)], standard_text=std, meta_desc=meta, updated=A.UPDATED, pdf_url="")
    for k in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text", "seo_title", "domain"):
        bad = A.leaks(u[k])
        assert not bad, (u["slug"], k, bad, A._plain(u[k])[:400])
    for f in u["faq"]:
        bad = A.leaks(f["q"] + " " + f["a"])
        assert not bad, (u["slug"], "faq", bad, f["q"], f["a"])
    for s in u["sets"]:
        assert not A.leaks(s["title"]), (u["slug"], s["title"])
        for it in s["items"]:
            bad = A.leaks(it["q"] + " " + " ".join(it["c"]) + " " + it["e"])
            assert not bad, (u["slug"], bad, it["q"][:200])
    for k in ("country", "subject", "grade"):
        u.pop(k, None)
    REAL_WRITE("ar", "science" if sci else "matematica", ag, u)


# ------------------------------------------------------------ 全部
def jobs(kinds, only):
    out = []
    import ar_common as A
    if "mat" in kinds:
        for pre, esg in ES_MAT:
            if only and A.GRADE[esg] not in only:
                continue
            for p in sorted(glob.glob(os.path.join(HERE, "gen_es_matematicas_%s_*.py" % pre))):
                slug = os.path.basename(p)[len("gen_es_matematicas_%s_" % pre):-3].replace("_", "-")
                if slug in SKIP or "dinero" in slug or "monedas" in slug:
                    continue
                out.append(("mat", esg, p))
    if "sci" in kinds:
        import es_sci
        for esg in A.GRADE:
            if only and A.GRADE[esg] not in only:
                continue
            for i, u in enumerate(es_sci.units(esg), 1):
                if u["slug"] in SKIP:
                    continue
                out.append(("sci", esg, str(i)))
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--one":
        one(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]))
        sys.exit(0)
    args = sys.argv[1:]
    kinds = [args.pop(0)] if args and args[0] in ("mat", "sci") else ["mat", "sci"]
    only = args
    fails = []
    for kind, esg, src in jobs(kinds, only):
        ok = False
        last = None
        for t in range(6):
            off = 3000 + 1000 * t
            r = subprocess.run([sys.executable, __file__, "--one", kind, esg, src, str(off)], capture_output=True, text=True, cwd=HERE)
            if r.returncode == 0:
                print(esg, kind, os.path.basename(src), "ok", off, flush=True)
                ok = True
                break
            last = (r.stderr or r.stdout).strip().splitlines()[-1:]
            if "leak" not in str(last) and "AssertionError: ('" in str(last) and "not enough" not in str(last) and "could not make" not in str(last):
                break      # 本文などに他国の語がある（seed を変えても同じ）
        if not ok:
            print("FAIL", esg, kind, os.path.basename(src), last, flush=True)
            fails.append((esg, kind, src, last))
    print("fails:", len(fails))
