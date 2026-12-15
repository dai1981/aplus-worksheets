# -*- coding: utf-8 -*-
"""
México: EXANI-II (Ceneval), examen de ingreso a la licenciatura.
country `mx`, subject `exani-ii`（name「EXANI-II」）; grades = áreas: pensamiento-matematico, comprension-lectora, redaccion-indirecta,
ingles (diagnóstico) y módulos de conocimientos específicos: calculo, fisica, quimica, biologia.
Una unidad = un tema, 1000 preguntas (50 series × 20, del calentamiento al nivel del examen, in_exam.EGen).
Fuentes: m = gen_mx_matematicas_<slug> (unit() interceptado), s = es_sci, l = es_len, x = es_exam_own (pasados a México con mx_sci / mx_len),
e = en_mx_<grade>.
  python3 mx_exam.py exani-ii fisica [slug|número …] [--dry]      seed: 1500000 + 10000 × área + sort
Las unidades están en mx_exam_units.
"""
import importlib
import os
import random
import re
import sys
import in_exam
from in_exam import EGen, level_w
from ws_common import write_unit, balance
import es_common as C
import mx_common as M
import es_exam as B

UPDATED = "2026-12-15"
URL = "https://ceneval.edu.mx/exani-ii/"
AREA = {"pensamiento-matematico": (1, "Pensamiento matemático"), "comprension-lectora": (2, "Comprensión lectora"),
        "redaccion-indirecta": (3, "Redacción indirecta"), "ingles": (4, "Inglés"), "calculo": (5, "Cálculo"),
        "fisica": (6, "Física"), "quimica": (7, "Química"), "biologia": (8, "Biología")}
_names = set(C.GIRLS + C.BOYS) | set(getattr(M, "GIRLS", [])) | set(getattr(M, "BOYS", []))
in_exam.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(_names, key=len, reverse=True)))
plain, four = B.plain, B.four


# ------------------------------------------------------------------ conversión a México
def _conv(mode):
    import es_sci
    import mx_sci
    import mx_len

    def post(it):
        if not it:
            return None
        if mode == "len":
            it = mx_len.item(it)
        else:
            it = dict(it)
            it["q"], it["e"] = mx_sci._p(es_sci.esc(it["q"])), mx_sci._p(es_sci.esc(it["e"]))
            it["c"] = [mx_sci._p(es_sci.esc(str(c))) for c in it["c"]]
            it = mx_sci.mx_item(it)
        if not it:
            return None
        try:
            for t_ in [it["q"], it["e"]] + it["c"]:
                es_sci.ok_text(t_, "mx-exam")
        except AssertionError:
            return None
        return it if four(it) else None
    return post


def _k_makers(spec, mode):
    post = _conv(mode)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AttributeError, TypeError):
                    return None
                return post(it) if it else None
            out.append((level_w(i, n), fn))
    return out + B.table_makers(spec, post)


def sci_makers(grade, slug, G):
    import es_sci
    return _k_makers(B._source("es_sci", grade, slug)["sets"](es_sci.K(G.R)), "sci")


def len_makers(grade, slug, G):
    import es_len
    import mx_len  # noqa: F401  (conjugación sin vosotros)
    return _k_makers(B._source("es_len", grade, slug)["sets"](es_len.KL(G.R)), "len")


def _mx_texts(modname, grade, slug, mode):
    import mx_sci
    import mx_len
    body, faq = B._texts(modname, grade, slug)
    t = mx_len.mtx if mode == "len" else mx_sci.mtx
    return t(body), [(t(q), t(a)) for q, a in faq]


def sci_texts(grade, slug):
    return _mx_texts("es_sci", grade, slug, "sci")


def len_texts(grade, slug):
    import mx_len  # noqa: F401
    return _mx_texts("es_len", grade, slug, "len")


def own_makers(w, name, G):
    import es_exam_own
    import mx_len  # noqa: F401
    f = es_exam_own.MAKERS[name]
    post = _conv("len" if name.startswith("l_") else "sci")

    def fn(R, lv):
        it = f(R, lv)
        return post(it) if it else None
    return [(lambda lv, w=w: w * (0.6 + 0.8 * lv), fn)]


def own_texts(w, name):
    return None, []


# ------------------------------------------------------------------ m : gen_mx_matematicas_<slug>（unit() interceptado）
_GEN = {}
_CAP = []
SMODS = ("mx_s1", "mx_s2", "mx_pm1", "mx_pm2", "mx_pm3", "mx_tsm")


def _cap_unit(slug, sort, cont, std, title, short, meta, key_big, key_sub, think, examples, mist, faq, spec, seed, pic="", lv=3):
    _CAP.append({"spec": spec, "body": M.lesson(think, examples, mist, pic), "faq": list(faq)})


def _mods_of(f, seen=None):
    """módulos con R a los que llega el generador (por cierres y argumentos por defecto)"""
    seen = seen if seen is not None else set()
    out = []
    if not callable(f) or id(f) in seen:
        return out
    seen.add(id(f))
    g = getattr(f, "__globals__", None)
    if g is not None:
        m = sys.modules.get(g.get("__name__"))
        if m is not None and m not in out:
            out.append(m)
    for c in (getattr(f, "__closure__", None) or ()):
        try:
            v = c.cell_contents
        except ValueError:
            continue
        if callable(v):
            out += [m for m in _mods_of(v, seen) if m not in out]
    for v in (getattr(f, "__defaults__", None) or ()):
        if callable(v):
            out += [m for m in _mods_of(v, seen) if m not in out]
    return out


def gen_source(k, slug):
    name = "gen_mx_matematicas_%s_%s" % (k, slug.replace("-", "_"))
    if name in _GEN:
        return _GEN[name]
    M.unit = _cap_unit
    start = len(_CAP)
    importlib.import_module(name)
    assert len(_CAP) == start + 1, name
    got = _CAP[-1]
    got["mods"] = [[(f, n, [(m, getattr(m, "LV", None)) for m in _mods_of(f) if hasattr(m, "R")]) for f, n in parts] for _, parts in got["spec"]]
    _GEN[name] = got
    return got


def gen_makers(k, slug, G):
    s = gen_source(k, slug)
    smods = [importlib.import_module(x) for x in SMODS]
    out = []
    for i, parts in enumerate(s["mods"][:5]):
        for f, n, mods in parts:
            def fn(R, lv, f=f, mods=mods):
                for m in smods:
                    m.R = R
                for m, lv_ in mods:
                    m.R = R
                    if lv_ is not None:
                        m.LV = lv_
                    if hasattr(m, "K") and hasattr(m.K, "R"):
                        m.K.R = R
                try:
                    it = f()
                except (ValueError, ZeroDivisionError, IndexError, KeyError, AssertionError, TypeError, AttributeError):
                    return None
                if not it:
                    return None
                it = dict(it)
                it["q"], it["e"] = M.nums_mx(it["q"]), M.nums_mx(it["e"])
                it["c"] = [M.nums_mx(str(c)) for c in it["c"]]
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def gen_texts(k, slug):
    s = gen_source(k, slug)
    return s["body"], list(s["faq"])


# ------------------------------------------------------------------ e : en_mx_<grade>
def eng_source(k, slug):
    mod = importlib.import_module("en_mx_%s" % k.replace("-", "_"))
    for u in mod.UNITS:
        if u.slug == slug:
            return u
    raise KeyError((k, slug))


def eng_makers(k, slug, G):
    import en_core
    import en_vocab
    import en_read
    import en_mx
    import en_mx_units
    u = eng_source(k, slug)
    E, V, X = en_core.En(G.R, en_mx.P), en_vocab.Vocab(G.R, en_mx.P), en_read.Read(G.R, en_mx.P)
    if isinstance(u.sets, tuple):
        _, kl, sl, titles = u.sets
        spec = en_mx_units._de_sets(kl, sl)(E, V, X)
    else:
        spec = u.sets(E, V, X)
    out = []
    for i, (t, parts) in enumerate(spec[:5]):
        for f, n in parts:
            def fn(R, lv, f=f):
                it = f()
                if not it:
                    return None
                it = en_mx_units._swap(dict(it))
                return it if four(it) else None
            out.append((level_w(i, n), fn))
    return out


def eng_texts(k, slug):
    u = eng_source(k, slug)
    return C.lesson(u.think, u.ex, u.mist), list(u.faq)


# ------------------------------------------------------------------ acentuación con un vocabulario amplio (mx_exam_words)
NOMBRE = {"aguda": "aguda", "llana": "grave (llana)", "esdrújula": "esdrújula", "sobresdrújula": "sobresdrújula"}


def _acc():
    import es_len_lex as L
    import mx_exam_words
    by = {}
    for w in mx_exam_words.WORDS:
        by.setdefault(L.clase(w), []).append(w)
    by["esdrújula"] = by.get("esdrújula", []) + by.pop("sobresdrújula", [])
    q = lambda w: "«%s»" % w

    def pick(R):
        return R.choice(by[R.choice(sorted(by))])

    def clase(R, lv):
        w = pick(R)
        c = L.clase(w)
        s = L.silabas(w)
        return {"q": "Por la posición de su sílaba tónica, la palabra %s es…" % q(w), "c": [NOMBRE[c]] + [NOMBRE[x] for x in NOMBRE if x != c], "a": 0,
                "e": "%s: %s. La sílaba tónica es %s, así que es %s." % (q(w), " – ".join(s), q(s[L.tonica(w)]), NOMBRE[c])}

    def tilde(R, lv):
        w = pick(R)
        f = [x for x in L.faltas(w, "tilde") if x != w]
        if len(f) < 3:
            return None
        has = w != L.sin_tilde(w)
        return {"q": "¿Qué palabra está escrita correctamente?", "c": [w] + R.sample(f, 3), "a": 0,
                "e": "Se escribe %s (%s): es %s y %s." % (q(w), " – ".join(L.silabas(w)), NOMBRE[L.clase(w)],
                                                     "lleva tilde" if has else "no lleva tilde")}

    def silabas(R, lv):
        w = pick(R)
        s = L.silabas(w)
        if len(s) < 2:
            return None
        a = "-".join(s)
        bad = set()
        for k in range(len(s) - 1):
            x, y = s[k], s[k + 1]
            bad.add("-".join(s[:k] + [x + y] + s[k + 2:]))
            if len(y) > 1:
                bad.add("-".join(s[:k] + [x + y[0], y[1:]] + s[k + 2:]))
            if len(x) > 1:
                bad.add("-".join(s[:k] + [x[:-1], x[-1] + y] + s[k + 2:]))
        bad = sorted(b for b in bad if b != a and "-" in b and all(any(c in "aeiouáéíóúü" for c in p) for p in b.split("-")))
        if len(bad) < 3:
            return None
        return {"q": "¿Cómo se separa en sílabas la palabra %s?" % q(w), "c": [a] + R.sample(bad, 3), "a": 0, "e": "Se separa así: %s." % a}

    def tonica(R, lv):
        w = pick(R)
        s = L.silabas(w)
        if len(s) < 4:
            return None
        t = L.tonica(w)
        wrong = [x for i, x in enumerate(s) if i != t and x != s[t]]
        if len(set(wrong)) < 3:
            return None
        return {"q": "¿Cuál es la sílaba tónica de la palabra %s?" % q(w), "c": [s[t]] + R.sample(sorted(set(wrong)), 3), "a": 0,
                "e": "%s: %s. Se pronuncia con más fuerza %s." % (q(w), " – ".join(s), q(s[t]))}
    return {"l_acc_clase": clase, "l_acc_tilde": tilde, "l_acc_silabas": silabas, "l_acc_tonica": tonica}


import es_exam_own  # noqa: E402
es_exam_own.MAKERS.update(_acc())


# ------------------------------------------------------------------ cuerpo humano (módulo de Biología)
def _cuerpo():
    O = es_exam_own
    O.grouper("g_cuerpo", {
        "el aparato digestivo": ["el estómago", "el hígado", "el esófago", "el intestino delgado", "el intestino grueso", "la vesícula biliar"],
        "el aparato respiratorio": ["los pulmones", "la tráquea", "los bronquios", "los alvéolos", "la laringe", "el diafragma"],
        "el aparato circulatorio": ["el corazón", "las arterias", "las venas", "los capilares", "la aorta", "la vena cava"],
        "el aparato excretor": ["los riñones", "los uréteres", "la vejiga", "las nefronas"],
        "el sistema nervioso": ["el encéfalo", "la médula espinal", "el cerebelo", "los nervios", "las neuronas", "el bulbo raquídeo"],
        "el sistema endocrino": ["la hipófisis", "la tiroides", "las glándulas suprarrenales", "las paratiroides"]},
        {"las hormonas de la hipófisis": ["la hormona del crecimiento", "la prolactina", "la TSH", "la ACTH", "la FSH", "la LH"],
         "las hormonas del páncreas": ["la insulina", "el glucagón"],
         "las hormonas de la tiroides": ["la tiroxina", "la calcitonina", "la triyodotironina"],
         "las hormonas de las glándulas suprarrenales": ["la adrenalina", "el cortisol", "la aldosterona"],
         "las hormonas de las gónadas": ["los estrógenos", "la progesterona", "la testosterona"]},
        {"los glúcidos": ["el almidón", "la glucosa", "la sacarosa", "la lactosa", "la celulosa"],
         "los lípidos": ["los triglicéridos", "el colesterol", "los fosfolípidos"],
         "las proteínas": ["la albúmina", "la caseína", "el colágeno", "la queratina"],
         "las vitaminas": ["la vitamina C", "la vitamina D", "el ácido fólico", "la vitamina A"],
         "los minerales": ["el calcio", "el hierro", "el yodo", "el sodio"]})
    FUN = [("el estómago", "digiere las proteínas con ácido clorhídrico y pepsina"), ("el intestino delgado", "absorbe la mayor parte de los nutrientes"),
           ("el intestino grueso", "absorbe agua y forma las heces"), ("el hígado", "produce la bilis"), ("la vesícula biliar", "almacena la bilis"),
           ("los alvéolos", "intercambian oxígeno y dióxido de carbono con la sangre"), ("el diafragma", "se contrae para que entre aire en los pulmones"),
           ("la tráquea", "conduce el aire hacia los bronquios"), ("el corazón", "bombea la sangre"),
           ("las arterias", "llevan la sangre desde el corazón hacia los órganos"), ("las venas", "llevan la sangre de regreso al corazón"),
           ("los capilares", "intercambian sustancias con las células"), ("los riñones", "filtran la sangre y forman la orina"),
           ("la vejiga", "almacena la orina"), ("los uréteres", "llevan la orina de los riñones a la vejiga"),
           ("el cerebelo", "coordina los movimientos y el equilibrio"), ("la médula espinal", "conduce impulsos nerviosos y controla muchos actos reflejos"),
           ("el bulbo raquídeo", "controla la respiración y el ritmo cardiaco"), ("los glóbulos rojos", "transportan el oxígeno"),
           ("los glóbulos blancos", "defienden al cuerpo de las infecciones"), ("las plaquetas", "intervienen en la coagulación de la sangre"),
           ("la insulina", "baja la concentración de glucosa en la sangre"), ("el glucagón", "sube la concentración de glucosa en la sangre"),
           ("la saliva", "inicia la digestión del almidón"), ("los ovarios", "producen los óvulos"), ("los testículos", "producen los espermatozoides")]

    def fun(R, lv):
        k, v = R.choice(FUN)
        e = "%s: %s." % (k[0].upper() + k[1:], v)
        if R.random() < 0.5:
            w = R.sample([b for a, b in FUN if b != v], 3)
            return O.it("¿Qué función tiene %s?" % k, v, w, e)
        w = R.sample([a for a, b in FUN if a != k], 3)
        return O.it("¿Qué parte del cuerpo cumple esta función: %s?" % v, k, w, e)
    TRUE = ["La digestión química de las proteínas empieza en el estómago.", "El intercambio de gases ocurre en los alvéolos.",
            "La sangre oxigenada sale del corazón por la aorta.", "Los riñones filtran la sangre y forman la orina.",
            "La insulina disminuye la concentración de glucosa en la sangre.", "El cerebelo coordina el equilibrio y los movimientos.",
            "Los glóbulos rojos transportan oxígeno gracias a la hemoglobina.", "La bilis emulsiona las grasas.",
            "Las neuronas transmiten impulsos nerviosos.", "El corazón humano tiene cuatro cavidades."]
    FALSE = [("La bilis la produce la vesícula biliar.", "la produce el hígado; la vesícula solo la almacena."),
             ("Todas las arterias llevan sangre rica en oxígeno.", "la arteria pulmonar lleva sangre pobre en oxígeno."),
             ("La mayor parte de los nutrientes se absorbe en el estómago.", "se absorbe en el intestino delgado."),
             ("El diafragma se relaja cuando inspiramos.", "se contrae en la inspiración."),
             ("La insulina aumenta la glucosa en la sangre.", "la disminuye; el glucagón la aumenta."),
             ("Los glóbulos blancos transportan el oxígeno.", "lo transportan los glóbulos rojos."),
             ("La orina se almacena en los riñones.", "se almacena en la vejiga."),
             ("El corazón humano tiene tres cavidades.", "tiene cuatro: dos aurículas y dos ventrículos."),
             ("Todos los actos reflejos los controla el cerebro.", "muchos los controla la médula espinal.")]
    return {"b_cuerpo": fun, "b_cuerpo_tf": lambda R, lv: O.tf(R, TRUE, FALSE, "el cuerpo humano")}


es_exam_own.MAKERS.update(_cuerpo())


B.KINDS.clear()
B.KINDS.update({"x": (own_makers, own_texts), "m": (gen_makers, gen_texts), "s": (sci_makers, sci_texts),
                "l": (len_makers, len_texts), "e": (eng_makers, eng_texts)})

BAD = []
LEAK = re.compile(r"(\b100 (ejercicios|preguntas)\b|\bfichas? (para imprimir|de)\b|\bficha para imprimir\b|\bPAU\b|\bEspaña\b|\bBachillerato\b|\bProgresi[oó]n\b|\bPensamiento Matem[aá]tico I+\b)", re.I)


def build(area, u, sort, dry):
    import mx_sci
    import mx_len
    n, aname = AREA[area]
    ts, es = u.get("tab") or (B.TABLE_SHARE, 0.3)
    G, sets = B.make_sets(u["src"], 1500000 + 10000 * n + sort, ts, es)
    balance(sets, G.R)
    body, faq = B.texts_of(u["src"])
    faq = [(q, a) for q, a in faq if not LEAK.search(plain(q + " " + a)) and not mx_sci.leaks(q + " " + a) and not mx_len.bad(q + " " + a)][:5]
    for k in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in k, k
    assert len(u["title"]) <= 55 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["title"], u["kb"], u["ks"])
    for s in sets:
        for it in s["items"]:
            for t in [it["q"], it["e"]] + list(it["c"]):
                assert "\\" not in t
    title = "EXANI-II %s: %s" % (aname, u["title"])
    unit = {"slug": u["slug"], "title": title,
            "seo_title": "%s – 1000 ejercicios con respuestas" % title, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "EXANI-II · %s · %s" % (aname, u["dom"]), "standard_url": URL,
            "standard_text": u["std"] + " (entrenamiento sobre los contenidos de %s que evalúa el EXANI-II del Ceneval)" % aname,
            "meta_desc": "%s: %s – %s. 1000 ejercicios en 50 series de 20, de lo básico al nivel del EXANI-II, con respuestas y explicaciones." % (title, u["short"], u["what"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": [{"q": q, "a": a} for q, a in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    txt = plain(unit["title"] + " " + unit["key_big"] + " " + unit["key_sub"] + " " + unit["meta_desc"] + " " + body)
    if LEAK.search(txt) or (area != "ingles" and (mx_sci.leaks(body) or mx_len.bad(body))):
        BAD.append((u["slug"], LEAK.findall(txt)[:5], mx_sci.leaks(body)))
    tab = sum(1 for st in sets for it in st["items"] if re.match(r"(Relaciona cada|¿Cuántos de los siguientes|¿Qué pareja es)", plain(it["q"])))
    print("  table %d%%" % round(tab / 10), flush=True)
    if not dry:
        write_unit("mx", "exani-ii", area, unit)
    elif os.environ.get("MXDUMP"):
        import json
        json.dump(unit, open(os.path.join(os.environ["MXDUMP"], "%s__%s.json" % (area, u["slug"])), "w"), ensure_ascii=False)


if __name__ == "__main__":
    import mx_exam_units
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    assert args[0] == "exani-ii"
    area, want = args[1], args[2:]
    random.seed(0)
    for i, u in enumerate(mx_exam_units.UNITS[area], 1):
        if not want or u["slug"] in want or str(i) in want:
            build(area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
