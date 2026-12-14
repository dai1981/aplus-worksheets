# -*- coding: utf-8 -*-
"""
México / Español（Lenguajes）。country `mx`、subject `espanol`（name「Español」）。
  1〜6-primaria（Nueva Escuela Mexicana, campo formativo Lenguajes, Programas sintéticos 2024, Fases 3〜5）、
  1〜3-secundaria（Fase 6, Español）、lengua-y-comunicacion-1〜3（MCCEMS, recurso sociocognitivo Lengua y Comunicación I〜III）
  単元は España の Lengua（es_ll*）の単元を使う。España だけの単元（las lenguas de España, la historia de la literatura española）は使わない。
  vosotros の活用は使わない（L.conj が vosotros で None を返す。imperativo は ustedes = subjuntivo）。問題・本文を mx_common.mx_text でメキシコ式に直し、
  他国の語・vosotros の形が残る問題は落とす。本文などに残ると止まる（PATCH で直す）。
  python3 mx_len.py 3-primaria [slug|番号 …]   seed は 178000 + 100 × n + 番号（問題が足りないときは +7 ずつ）
"""
import re
import sys
import es_len_lex as L

_conj = L.conj
VOS = set()
for _v in sorted(set(L.REG) | set(L.IRR)):
    for _t in L.TIEMPOS_S + L.TIEMPOS_C:
        try:
            _f = _conj(_v, _t, 4)
        except Exception:
            _f = None
        if _f:
            VOS.add(_f.split(" ")[0])
            VOS.add(_f)


VOS.update(_v[:-1] + "d" for _v in sorted(set(L.REG) | set(L.IRR)) if len(_v) > 3)


def _mxconj(v, t, p):
    return None if p == 4 else _conj(v, t, p)


L.conj = _mxconj
L.PERS[4] = "ustedes"

import es_len_gen as G  # noqa: E402
G.L.conj = _mxconj
import es_ll5  # noqa: E402
es_ll5.L.conj = _mxconj
es_ll5._imper = lambda v, p: _conj(v, "presente", 2) if p == 1 else _conj(v, "presente de subjuntivo", 5)


def _imper_fill(R):
    v = R.choice(es_ll5.VM)
    p = R.choice([1, 5])
    a = es_ll5._imper(v, p)
    wr = [es_ll5._imper(v, 6 - p), _conj(v, "presente", p), v, _conj(v, "presente de subjuntivo", 1 if p == 5 else 5)]
    wr = [x for x in dict.fromkeys(wr) if x and x != a]
    who = "ti" if p == 1 else "ustedes"
    return es_ll5.it("Completa la orden dirigida a %s con el verbo %s: ¡___ ahora!" % (who, es_ll5.gq(v)), a.capitalize(), [x.capitalize() for x in wr[:3]],
                     "El imperativo de %s para %s es %s." % (es_ll5.gq(v), "tú" if p == 1 else "ustedes", es_ll5.gq(a)))


es_ll5.imper_fill = _imper_fill
es_ll5.SUJ[:] = [("tú", 1), ("ustedes", 5), ("Lucía", 2), ("mis primos", 5), ("nosotros", 3)]

import es_ll1, es_ll11  # noqa: E402,F401

EXACT = {"Mi mamá hace una tarta.": "Mi mamá hace un pastel.", "una tarta dulce": "un pastel dulce", "la tarta": "el pastel", "fue hecha": "fue hecho",
         "La tarta fue hecha por mi abuela.": "El pastel fue hecho por mi abuela.", "Mi abuela hizo la tarta.": "Mi abuela hizo el pastel.",
         "Se comió toda la tarta.": "Se comió todo el pastel."}


def _swap(o):
    if isinstance(o, str):
        return EXACT.get(o, o)
    if isinstance(o, tuple):
        t = tuple(_swap(x) for x in o)
        return tuple(EXACT.get(x, x) if isinstance(x, str) else x for x in t) if "la tarta" not in o else t
    if isinstance(o, list):
        o[:] = [_swap(x) for x in o]
    return o


for _m in (es_ll1, es_ll5, es_ll11):
    for _k, _v in list(vars(_m).items()):
        if _k.isupper() and isinstance(_v, list):
            _swap(_v)

from sci_common import Unit  # noqa: E402
from ws_common import write_unit  # noqa: E402
import es_len  # noqa: E402
import es_sci  # noqa: E402
import mx_common as M  # noqa: E402
import mx_sci  # noqa: E402

UPDATED = "2026-12-14"
MCC = "https://educacionmediasuperior.sep.gob.mx/work/models/sems/Resource/13974/1/images/MCC_LENGUA%20Y%20COMUNICACION.pdf"

GRADES = [
    ("1-primaria", 1, "1.er grado de primaria", [("1-primaria", s) for s in ("el-abecedario", "las-silabas", "mayusculas-y-punto", "el-nombre-y-el-articulo", "singular-y-plural",
                                                                             "la-oracion", "comprension-lectora")]),
    ("2-primaria", 2, "2.º grado de primaria", [("2-primaria", s) for s in ("el-orden-alfabetico", "masculino-y-femenino", "el-adjetivo", "el-verbo", "c-qu-g-gu", "la-r-y-la-rr",
                                                                            "sinonimos-y-antonimos", "comprension-lectora")]),
    ("3-primaria", 3, "3.er grado de primaria", [("3-primaria", s) for s in ("el-sustantivo", "el-adjetivo-y-sus-grados", "los-determinantes", "los-pronombres-personales",
                                                                             "el-verbo-persona-numero-y-tiempo", "la-silaba-tonica", "la-b-y-la-v", "tipos-de-oraciones", "prefijos-y-sufijos")]),
    ("4-primaria", 4, "4.º grado de primaria", [("4-primaria", s) for s in ("sujeto-y-predicado", "tiempos-simples-y-compuestos", "reglas-de-acentuacion", "la-g-y-la-j", "la-h",
                                                                            "adverbios-y-preposiciones", "palabras-derivadas-y-compuestas", "el-cuento-y-la-narracion")]),
    ("5-primaria", 5, "5.º grado de primaria", [("5-primaria", s) for s in ("los-modos-verbales", "los-verbos-irregulares", "diptongo-e-hiato", "la-tilde-diacritica", "la-ll-y-la-y",
                                                                            "los-signos-de-puntuacion", "palabras-homofonas", "el-poema-verso-estrofa-y-rima", "los-generos-literarios")]),
    ("6-primaria", 6, "6.º grado de primaria", [("6-primaria", s) for s in ("los-complementos-del-verbo", "oraciones-copulativas-y-predicativas", "voz-activa-y-pasiva", "las-conjunciones",
                                                                            "porque-por-que-porque-y-por-que", "los-recursos-literarios", "los-tipos-de-textos")]),
    ("1-secundaria", 7, "1.er grado de secundaria", [("1-eso", s) for s in ("las-categorias-gramaticales", "el-sintagma", "formas-no-personales-del-verbo", "el-sujeto-y-sus-tipos",
                                                                            "la-acentuacion", "la-formacion-de-palabras", "la-comunicacion-y-las-funciones-del-lenguaje", "las-figuras-literarias")]),
    ("2-secundaria", 8, "2.º grado de secundaria", [("2-eso", s) for s in ("los-complementos-del-verbo", "oraciones-impersonales-y-pasivas-reflejas", "clasificacion-de-la-oracion-simple",
                                                                           "la-metrica", "relaciones-semanticas", "la-tilde-en-casos-especiales", "el-texto-argumentativo", "los-subgeneros-literarios")]),
    ("3-secundaria", 9, "3.er grado de secundaria", [("3-eso", s) for s in ("las-oraciones-coordinadas", "yuxtaposicion-coordinacion-y-subordinacion", "las-perifrasis-verbales",
                                                                            "la-cohesion-y-los-marcadores")] +
     [("4-eso", s) for s in ("las-subordinadas-sustantivas", "las-subordinadas-de-relativo", "las-subordinadas-adverbiales", "los-textos-periodisticos")]),
    ("lengua-y-comunicacion-1", 10, "Lengua y Comunicación I", [("1-bachillerato", s) for s in ("las-propiedades-del-texto", "las-formas-del-discurso", "la-oracion-compuesta")]),
    ("lengua-y-comunicacion-2", 11, "Lengua y Comunicación II", [("1-bachillerato", "los-valores-de-se"), ("1-bachillerato", "los-valores-de-que"),
                                                                 ("2-bachillerato", "las-funciones-de-las-proposiciones"), ("2-bachillerato", "el-significado-y-el-lexico")]),
    ("lengua-y-comunicacion-3", 12, "Lengua y Comunicación III", [("2-bachillerato", s) for s in ("el-comentario-de-texto", "los-textos-academicos-y-la-argumentacion",
                                                                                                   "la-literatura-hispanoamericana")]),
]
BYSLUG = {g[0]: g for g in GRADES}
DOM = {"G": "Reflexión sobre la lengua: gramática", "O": "Reflexión sobre la lengua: ortografía", "V": "Reflexión sobre la lengua: vocabulario",
       "L": "Comprensión lectora", "E": "Textos y comunicación", "C": "Literatura", "H": "Diversidad lingüística"}

# España → México en los textos
PATCH = [("Se venden pisos", "Se venden departamentos"), ("Se vende piso", "Se vende departamento"), ("un piso", "un departamento"), ("coger, elegir", "proteger, elegir"), ("¡estudia!, ¡estudiad!", "¡estudia! (tú), ¡estudien! (ustedes)"), ("toda la tarta", "todo el pastel"), ("la tarta", "el pastel"), ("una tarta", "un pastel"), ("tarta", "pastel"), ("vosotros", "ustedes"), ("vosotras", "ustedes"), ("Vosotros", "Ustedes"), ("Vosotras", "Ustedes"),
         ("en España e Hispanoamérica", "en México y en el mundo hispánico"), ("de España", "de México"), ("en España", "en México"), ("España", "México"),
         ("castellano", "español"), ("Castellano", "Español"), ("la PAU", "los exámenes de ingreso a la universidad"), ("PAU", "examen de ingreso"),
         ("Bachillerato", "bachillerato"), ("Primaria", "primaria"), ("ESO", "secundaria")]
VOSRE = re.compile(r"(?<![\wáéíóúñ])(\w+(?:asteis|isteis|áis|éis))(?![\wáéíóúñ])", re.I)


def p(s):
    s = pv(s)
    s = re.sub(r"\bpisos\b", "departamentos", re.sub(r"\bpiso\b", "departamento", s))
    for a, b in PATCH:
        s = s.replace(a, b)
    return s


CITY = [("Madrid", "Ciudad de México"), ("Sevilla", "Puebla"), ("Toledo", "Toluca"), ("Valencia", "Guadalajara"), ("Bilbao", "Mérida"), ("Barcelona", "Oaxaca"),
        ("Murcia", "Morelia"), ("Cádiz", "Veracruz"), ("Lugo", "León"), ("Galicia", "Jalisco"), ("Cataluña", "Yucatán"), ("Andalucía", "Chiapas"), ("Asturias", "Sonora")]


def pv(s):
    s = s.replace("¡callad!", "¡callen!")
    for a, b in CITY + [(x.lower(), y.lower()) for x, y in CITY]:
        s = re.sub(r"(?<![\wáéíóúñ])" + a + r"(?![\wáéíóúñ])", b, s)
    s = s.replace("en un piso.", "en un departamento.")
    for a, b in (("vosotros", "ustedes"), ("vosotras", "ustedes"), ("Vosotros", "Ustedes"), ("Vosotras", "Ustedes")):
        s = s.replace(a, b)
    return s


def vos(t):
    plain = re.sub(r"<[^>]*>", " ", t).lower()
    for w in re.findall(r"[a-záéíóúüñ]+", plain):
        if w in VOS:
            return w
    m = VOSRE.search(plain)
    return m.group(1) if m else None


# palabras de España que no se usan así en México: el problema se descarta (no se cambia la palabra: en ortografía o sílabas cambiaría la respuesta)
LEN_LEAKS = ["España", "español de España", "euro", "euros", "€", "céntimo", "céntimos", "vosotros", "vosotras", "zumo", "ordenador", "ordenadores", "móvil", "móviles",
             "gafas", "patata", "patatas", "melocotón", "melocotones", "gominola", "gominolas", "tarta", "tartas", "nevera", "frigorífico", "bocadillo", "bocadillos",
             "chaval", "chavales", "piso", "pisos", "aparcar", "aparcamiento", "coger", "cogió", "cojo", "recoger", "zapatillas", "folio", "folios", "tiza",
             "estuche", "tebeo", "chuche", "chuches", "LOMLOE", "PAU", "ESO", "Selectividad", "Canarias", "Granada", "Teide", "Doñana", "Pirineos", "Alhambra", "castellano"]
_LL = [re.compile(r"(?<![\wÁÉÍÓÚáéíóúñÑ])" + re.escape(w) + r"(?![\wáéíóúñ])") for w in LEN_LEAKS]


def mtx(s):
    return p(s)


def bad(t):
    plain = re.sub(r"<[^>]*>", " ", t)
    for r in _LL:
        m = r.search(plain)
        if m:
            return m.group(0)
    for r in (r"\bos\b", r"\bvuestr"):
        if re.search(r, plain):
            return r
    return vos(t)


def item(x):
    if x is None:
        return None
    x = dict(x)
    if "None" in x["q"] + " ".join(x["c"]):
        return None
    x["q"], x["e"] = pv(es_sci.esc(x["q"])), pv(es_sci.esc(x["e"]))
    x["c"] = [pv(es_sci.esc(c)) for c in x["c"]]
    if x["q"].startswith("¿En qué modo está") and x["c"][x["a"]] == "imperativo":
        return None
    if len({c.strip() for c in x["c"]}) < 4:
        return None
    if bad(x["q"] + " " + " ".join(x["c"]) + " " + x["e"]):
        return None
    return x


def wrap(mk):
    def f():
        try:
            return item(mk())
        except (AttributeError, TypeError, ValueError, KeyError, IndexError):
            return None
    return f


def es_unit(eg, slug):
    for u in es_len.units(eg):
        if u["slug"] == slug:
            return u
    raise KeyError((eg, slug))


def check(t, slug):
    es_sci.ok_text(t, slug)
    w = bad(t)
    assert not w, ("leak", slug, w, re.sub(r"<[^>]*>", " ", t)[:200])


def build(gslug, eg, slug, sort):
    _, n, gname, _ = BYSLUG[gslug]
    u = dict(es_unit(eg, slug))
    keep = lambda *ts: not bad(mtx(" ".join(ts)))       # ejemplos y errores con vosotros: fuera
    u["ex"] = [e for e in u["ex"] if keep(e[0], " ".join(e[1]), e[2])] or u["ex"]
    u["mist"] = [m for m in u["mist"] if keep(*m)] or u["mist"]
    u["faq"] = [f for f in u["faq"] if keep(*f)] or u["faq"]
    for k in range(8):
        try:
            U_ = Unit(178000 + 100 * n + sort + 7 * k)
            spec = u["sets"](es_len.KL(U_.R))
            spec = [(t, [(wrap(mk), c) for mk, c in parts]) for t, parts in spec]
            sets = U_.sets(spec)
            break
        except AssertionError:
            if k == 7:
                raise
    for s in sets:
        s["title"] = mtx(es_sci.esc(s["title"]))
        for x in s["items"]:
            for t in [x["q"], x["e"]] + x["c"]:
                es_sci.ok_text(t, slug)
    ex = [es_sci.example(mtx(es_sci.esc(q)), [mtx(es_sci.esc(t)) for t in st], mtx(es_sci.esc(a))) for q, st, a in u["ex"]]
    body = es_len.lesson([mtx(es_sci.esc(t)) for t in u["think"]], ex, [(mtx(es_sci.esc(a)), mtx(es_sci.esc(b))) for a, b in u["mist"]])
    fq = [(mtx(es_sci.esc(q)), mtx(es_sci.esc(a))) for q, a in u["faq"]]
    title, short, kb, ks, std, what = [mtx(es_sci.nbn(u[k])) for k in ("title", "short", "kb", "ks", "std", "what")]
    for t in (title, short, kb, ks, std, what, body) + tuple(a + " " + b for a, b in fq):
        check(t, slug)
    for t in (title, short, kb, ks, what):
        assert "<" not in t, t
    dom = DOM[u["dom"]]
    if n <= 9:
        code = "Fase %d, %s · Lenguajes (Español)" % (M.FASE[n], M.GRADE_SHORT[n])
        tail = " (resumen de los contenidos de Lenguajes, Programa sintético de la Fase %d, SEP 2024)" % M.FASE[n]
        url = M.STD_URL[n]
        seo = "%s – Español %s: fichas con respuestas" % (short, gname)
        meta = "%s en Español (%s): %s. 100 ejercicios resueltos en línea con explicaciones y una ficha para imprimir con respuestas." % (short, gname, what)
    else:
        code = "MCCEMS · %s · %s" % (gname, dom)
        tail = " (resumen de las progresiones de aprendizaje de %s, MCCEMS, SEP 2023)" % gname
        url = MCC
        seo = "%s – %s (bachillerato): fichas con respuestas" % (short, gname)
        meta = "%s en %s (bachillerato): %s. 100 ejercicios resueltos en línea con explicaciones y una ficha para imprimir con respuestas." % (short, gname, what)
    write_unit("mx", "espanol", gslug, {
        "slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom, "standard_code": code,
        "standard_url": url, "standard_text": std + tail, "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
        "faq": [{"q": q, "a": a} for q, a in fq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def main():
    if len(sys.argv) == 1:                 # todos los grados, cada uno en su proceso (mismo resultado que uno por uno)
        import subprocess
        for g in GRADES:
            subprocess.run([sys.executable, __file__, g[0]], check=True)
        return
    gs = [sys.argv[1]]
    only = sys.argv[2:]
    for g in gs:
        for i, (eg, s) in enumerate(BYSLUG[g][3]):
            if only and s not in only and str(i + 1) not in only:
                continue
            build(g, eg, s, i + 1)
            print("wrote", g, s)


if __name__ == "__main__":
    main()
