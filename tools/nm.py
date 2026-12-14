# -*- coding: utf-8 -*-
"""
Norge / Norsk og Danmark / Dansk（国語）。
  no: subject `norsk`（name「Norsk」）、grade `N-trinn`（1–10）。LK20 læreplan i norsk (NOR01-07)、kjerneelementer
  dk: subject `dansk`（name「Dansk」）、grade `N-klasse`（1–9）。Fagplan for dansk（kompetenceområder）
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [steg], a)], mist[(feil, riktig)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 deler], sanne[], [(usann, forklaring)], emne, mix=)
  単元は nm_no1・nm_no5・nm_no8・nm_dk1・nm_dk4・nm_dk7 の UNITS(n)。共通の問題関数はこのファイル（L で言語を切りかえ）
  python3 nm.py no 5 [slug|nummer …]   seed は no 350000 / dk 360000 + 1000 × trinn + nummer
"""
import re
import sys
import importlib
import se_sci
from se_sci import it, esc
from sci_common import Unit
from ws_common import write_unit

UPDATED = "2026-12-14"
LANGS = {
    "no": dict(
        country="no", subject="norsk", seed=350000, grades=range(1, 11), slug="%d-trinn", gname="%d. trinn",
        mod=lambda n: "nm_no1" if n <= 4 else "nm_no5" if n <= 7 else "nm_no8",
        dom={"T": "Tekst i kontekst", "K": "Kritisk tilnærming til tekst", "M": "Muntlig kommunikasjon", "S": "Skriftlig tekstskaping",
             "P": "Språket som system og mulighet", "D": "Språklig mangfold"},
        stage=lambda n: 2 if n <= 2 else 4 if n <= 4 else 7 if n <= 7 else 10,
        code="LK20 Norsk etter %d. trinn · %s", url="https://www.udir.no/lk20/nor01-07",
        stext="%s (sammendrag; LK20, læreplan i norsk, kompetansemål etter %d. trinn)",
        seo="%s – norsk %s: arbeidsark med fasit",
        meta="Gratis arbeidsark i norsk for %s: %s – %s. 100 øvingsoppgaver med forklaringer og et A4-arbeidsark med fasit til utskrift.",
        q=("«", "»"), pair_ok="Hvilket par stemmer?", pair_bad="Hvilket par er feil?", right_pair="Riktig par er:", belongs="hører til",
        tf_t=["Hvilken påstand om %s er riktig?", "Hvilken setning om %s stemmer?", "Hva er riktig om %s?"],
        tf_f=["Hvilken påstand om %s er feil?", "Hvilken setning om %s stemmer ikke?", "Hva er ikke riktig om %s?"],
        tf_e="«%s» stemmer ikke. %s", mixed="Blandede oppgaver", tfset="Riktig eller galt?",
        h_think="Slik tenker du", h_ex="Eksempel", h_ans="Svar", h_mist="Vanlige feil", th=("Feil", "Riktig"),
        mf="Hva er %s i setningen: %s", mn="Hva er den understrekede delen? %s", me="«%s» er %s.",
        spell="Hvilket ord er riktig skrevet?", spell_e="Riktig: %s.",
        abc1="Hvilket ord kommer først i alfabetisk rekkefølge?", abc1_e="I alfabetet kommer %s først.",
        abcz="Hvilket ord kommer sist i alfabetisk rekkefølge?", abcz_e="Æ, Ø og Å kommer sist i alfabetet. Her kommer %s sist.",
        abcn="Hvilken bokstav kommer etter %s?", abcn_e="%s kommer etter %s.", alfa="abcdefghijklmnopqrstuvwxyzæøå",
        rim="Hvilket ord rimer på %s?", rim_e="%s og %s rimer.",
        syl="Hvor mange stavelser har ordet %s?", syl_e="%s har %d stavelse%s (like mange som vokalene).",
    ),
    "dk": dict(
        country="dk", subject="dansk", seed=360000, grades=range(1, 10), slug="%d-klasse", gname="%d. klasse",
        mod=lambda n: "nm_dk1" if n <= 3 else "nm_dk4" if n <= 6 else "nm_dk7",
        dom={"L": "Læsning", "F": "Fremstilling", "T": "Fortolkning", "K": "Kommunikation"},
        stage=lambda n: n,
        code="Fagplan for dansk · %d. klasse · %s", url="https://www.uvm.dk/folkeskolen/fag-timetal-og-overgange/faelles-maal/fagplaner",
        stext="%s (resumé; fagplan for dansk, folkeskolen, %d. klasse)",
        seo="%s – dansk %s: arbejdsark med facit",
        meta="Gratis arbejdsark i dansk til %s: %s – %s. 100 øvelsesopgaver med forklaringer og et A4-arbejdsark med facit til udskrift.",
        q=("»", "«"), pair_ok="Hvilket par passer sammen?", pair_bad="Hvilket par er forkert?", right_pair="Det rigtige par er:", belongs="hører til",
        tf_t=["Hvilket udsagn om %s er rigtigt?", "Hvilken sætning om %s passer?", "Hvad er rigtigt om %s?"],
        tf_f=["Hvilket udsagn om %s er forkert?", "Hvilken sætning om %s passer ikke?", "Hvad er ikke rigtigt om %s?"],
        tf_e="»%s« passer ikke. %s", mixed="Blandede opgaver", tfset="Rigtigt eller forkert?",
        h_think="Sådan tænker du", h_ex="Eksempel", h_ans="Svar", h_mist="Typiske fejl", th=("Fejl", "Rigtigt"),
        mf="Hvad er %s i sætningen: %s", mn="Hvad er den understregede del? %s", me="»%s« er %s.",
        spell="Hvilket ord er stavet rigtigt?", spell_e="Rigtigt: %s.",
        abc1="Hvilket ord kommer først i alfabetisk rækkefølge?", abc1_e="I alfabetet kommer %s først.",
        abcz="Hvilket ord kommer sidst i alfabetisk rækkefølge?", abcz_e="Æ, Ø og Å kommer sidst i alfabetet. Her kommer %s sidst.",
        abcn="Hvilket bogstav kommer efter %s?", abcn_e="%s kommer efter %s.", alfa="abcdefghijklmnopqrstuvwxyzæøå",
        rim="Hvilket ord rimer på %s?", rim_e="%s og %s rimer på hinanden.",
        syl="Hvor mange stavelser har ordet %s?", syl_e="%s har %d stavelse%s (lige så mange som vokalerne).",
    ),
}
L = LANGS["no"]


def setlang(c):
    global L
    L = LANGS[c]
    globals()["L"] = L


def b(w):
    return "<b>%s</b>" % w


def Q(s):
    return L["q"][0] + s + L["q"][1]


def _fixq(s):
    s = re.sub(r"”([^”]*)”", lambda m: Q(m.group(1)), s)
    return (s.replace("Vilket par stämmer?", L["pair_ok"]).replace("Vilket par är fel?", L["pair_bad"])
            .replace("Rätt par är:", L["right_pair"]).replace(" hör till ", " %s " % L["belongs"]))


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in L["dom"], slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def _wrap(mk):
    def f():
        x = mk()
        if x:
            x["q"], x["e"] = _fixq(x["q"]), _fixq(x["e"])
            x["c"] = [_fixq(c) for c in x["c"]]
            x["a"] = _fixq(x["a"]) if isinstance(x.get("a"), str) else x.get("a")
        return x
    return f


class K(se_sci.K):
    def P(self, *a, **k):
        return _wrap(se_sci.K.P(self, *a, **k))

    def G(self, groups, pos, neg=None):
        return _wrap(se_sci.K.G(self, groups, pos, neg))

    def F(self, fn, *a):
        R = self

        def mk():
            return fn(R.R, *a)
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                return it(R.R.choice(L["tf_t"]) % topic, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            return it(R.R.choice(L["tf_f"]) % topic, f, R.R.sample(true, 3), L["tf_e"] % (f.rstrip("."), c))
        return mk


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *t[2:4]), 20)]
    if isinstance(t[1], list) and t[1] and isinstance(t[1][0], tuple) and callable(t[1][0][0]):
        return t[1]
    kw = t[4] if len(t) > 4 else {}
    return [(K_.P(t[1], t[2], t[3], **kw), 20)]


def S5(K_, parts, tft, tff, topic, mix=None):
    for s in tft + [a for a, _ in tff]:
        assert s.endswith((".", "!", "?")), s
    out = [(t[0], _part(K_, t)) for t in parts]
    if mix is None:
        a, b_, c = (_part(K_, t) for t in parts)
        mix = [(a[0][0], 7), (b_[0][0], 7), (c[0][0], 6)]
    out.append((L["mixed"], mix))
    out.append((L["tfset"], [(K_.TF(tft, tff, topic), 20)]))
    return out


# ------------------------------------------------------------ felles oppgavefunksjoner
def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    return R.sample(w, 3) if len(w) >= 3 else None


MARK = re.compile(r"\[([^\]|]+)\|([a-zæøåé]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, ask):
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    ans = [t for t, l in ch if l == lab][0]
    same = {w for t, l in ch if l == lab for w in t.split()}
    other = [t for t, l in ch if l != lab]
    words = [w.strip(",.?!") for w in strip(s).split() if w.strip(",.?!") not in same]
    ws = pick4(R, ans, other + words)
    if not ws:
        return None
    return it(L["mf"] % (ask[lab], strip(s)), ans, ws, "%s: %s." % (ask[lab][0].upper() + ask[lab][1:], ans))


def mark_name(R, rows, labels, extra=()):
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    q = MARK.sub(lambda m: "<u>%s</u>" % m.group(1) if m.group(1) == t and m.group(2) == l else m.group(1), s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it(L["mn"] % q, labels[l], ws, L["me"] % (t, labels[l]))


def spell(R, rows, stem=None):
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem or L["spell"], good, ws, L["spell_e"] % good) if ws else None


def gap(R, rows):
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def _key(w):
    return w.lower().translate(str.maketrans("æøå", "{|}"))


def abc_first(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws, key=_key)[0]
    return it(L["abc1"][:-1] + ": " + ", ".join(ws) + "?", a, [w for w in ws if w != a], L["abc1_e"] % a)


def abc_last(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws, key=_key)[-1]
    return it(L["abcz"][:-1] + ": " + ", ".join(ws) + "?", a, [w for w in ws if w != a], L["abcz_e"] % a)


def abc_next(R):
    A = L["alfa"]
    i = R.randrange(0, len(A) - 1)
    a = A[i + 1]
    w = [A[j] for j in (i - 1, i + 2, i + 3, i + 4) if 0 <= j < len(A) and j != i + 1]
    ws = pick4(R, a.upper(), [x.upper() for x in w])
    return it(L["abcn"] % b(A[i].upper()), a.upper(), ws, L["abcn_e"] % (a.upper(), A[i].upper())) if ws else None


def rhyme(R, groups):
    keys = sorted(groups)
    k = R.choice(keys)
    a, cue = R.sample(groups[k], 2)
    other = [w for kk in keys if kk != k for w in groups[kk]]
    return it(L["rim"] % b(cue), a, R.sample(other, 3), L["rim_e"] % (cue, a))


def count_syll(R, words):
    w = R.choice(words)
    n = sum(1 for c in w if c in "aeiouyæøå")
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n + 3) if x > 0 and x != n])
    return it(L["syl"] % b(w), str(n), ws, L["syl_e"] % (w, n, "" if n == 1 else "r")) if ws else None


def forms(R, rows, cols, ask, wrongf=None):
    """rows: tupler med former; cols: navn på kolonnene; ask: (i_spør, i_svar, spørsmål-mal med {w} og {f})"""
    r = R.choice(rows)
    i, j, tpl = R.choice(ask)
    ans = r[j]
    w = [x for x in r if x != ans] + (wrongf(r, j) if wrongf else [])
    ws = pick4(R, ans, [x for x in w if x != ans])
    if not ws:
        return None
    return it(tpl.format(w=b(r[i]), f=cols[j]), ans, ws, " – ".join(r) + ".")


# ------------------------------------------------------------ bygg
def table(head, rows):
    h = "<table class='sn-table'><tr>%s</tr>" % "".join("<th>%s</th>" % x for x in head)
    return h + "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows) + "</table>"


def lesson(think, ex, mist):
    h = "<h2>%s</h2>" % L["h_think"] + "".join("<p>%s</p>" % t for t in think)
    for q, st, a in ex:
        h += ("<div class='sn-ex'><span class='sn-ex-t'>%s</span><p class='sn-ex-q'>%s</p>%s<p class='sn-ex-a'>%s: %s</p></div>"
              % (L["h_ex"], q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in st), L["h_ans"], a))
    return h + "<h2>%s</h2>" % L["h_mist"] + table(L["th"], mist)


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s).replace("Oehlenschläger", "")
    assert not re.search(r"[äöÄÖ”]", t), ("svensk", where, t[:80])
    return se_sci.ok_text(s, where)


def build(c, n, u, sort):
    assert re.match(r"^[a-z0-9-]+$", u["slug"]), u["slug"]
    U_ = Unit(L["seed"] + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            x["q"], x["e"] = esc(x["q"]), esc(x["e"])
            x["c"] = [esc(y) for y in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    body = lesson([esc(t) for t in u["think"]], [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]],
                  [(esc(a), esc(b_)) for a, b_ in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + b_ for a, b_ in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = L["dom"][u["dom"]]
    gn = L["gname"] % n
    st = L["stage"](n)
    write_unit(L["country"], L["subject"], L["slug"] % n, {
        "slug": u["slug"], "title": u["title"], "seo_title": L["seo"] % (u["short"], gn),
        "short_title": u["short"], "domain": dom, "standard_code": L["code"] % (st, dom), "standard_url": L["url"],
        "standard_text": L["stext"] % (u["std"], st),
        "meta_desc": L["meta"] % (gn, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": esc(q), "a": esc(a)} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(n):
    return importlib.import_module(L["mod"](n)).UNITS(n)


def main():
    setlang(sys.argv[1])
    grades = [int(sys.argv[2])] if len(sys.argv) > 2 else list(L["grades"])
    only = sys.argv[3:]
    for n in grades:
        for i, u in enumerate(units(n)):
            if only and u["slug"] not in only and str(i + 1) not in only:
                continue
            build(sys.argv[1], n, u, i + 1)
            print("wrote", n, u["slug"])


if __name__ == "__main__":
    import nm
    nm.main()
