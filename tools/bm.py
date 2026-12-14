# -*- coding: utf-8 -*-
"""
Malaysia / Bahasa Melayu（国語）。country `my`、subject `bahasa-melayu`（name「Bahasa Melayu」）、grade `year-1`〜`year-6`・`form-1`〜`form-5`。
DSKP KSSR Bahasa Melayu（Tahun 1–6）と DSKP KSSM Bahasa Melayu（Tingkatan 1–5）。
  domain: L Kemahiran Mendengar dan Bertutur・R Kemahiran Membaca・W Kemahiran Menulis・S Aspek Seni Bahasa・G Aspek Tatabahasa
  I(dom, slug, title, short, std, what, kb, ks, think[], ex[(q, [langkah], a)], mist[(salah, betul)], faq[(q, a)], sets)
  sets = lambda K: S5(K, [3 bahagian], betul[], [(salah, penjelasan)], topik, mix=)
  単元は bm_y1（Tahun 1–3）・bm_y4（Tahun 4–6）・bm_f1（Tingkatan 1–5）の UNITS(grade)
  python3 bm.py year-4 [slug|nombor …]   seed は 370000 + 1000 × n（year-N は N、form-N は 6 + N）+ nombor
"""
import re
import sys
import importlib
from sci_common import Unit
from ws_common import write_unit
import id_sci
from id_sci import it, esc
from ela_common import item_cs

UPDATED = "2026-12-14"
GRADES = {**{"year-%d" % n: n for n in range(1, 7)}, **{"form-%d" % n: 6 + n for n in range(1, 6)}}
MODULE = {g: ("bm_y1" if n <= 3 else "bm_y4" if n <= 6 else "bm_f1") for g, n in GRADES.items()}
DOM = {"L": "Kemahiran Mendengar dan Bertutur", "R": "Kemahiran Membaca", "W": "Kemahiran Menulis", "S": "Aspek Seni Bahasa", "G": "Aspek Tatabahasa"}
STD_URL = "https://bpk.moe.gov.my/index.php/terbitan-bpk/kurikulum-sekolah-rendah"
STD_URL_M = "https://bpk.moe.gov.my/index.php/terbitan-bpk/kurikulum-sekolah-menengah"
SUB = [("Manakah pasangan yang benar?", "Pasangan manakah yang betul?"), ("Manakah pasangan yang salah?", "Pasangan manakah yang salah?"),
       ("Pasangan yang benar untuk", "Pasangan yang betul bagi"), ("’ adalah ‘", "’ ialah ‘")]
BAD = re.compile(r"\b(kalimat|kata benda|kata sifat|jawaban)\b", re.I)


def level(grade):
    k, n = grade.split("-")
    return ("Tahun %s" if k == "year" else "Tingkatan %s") % n


def I(dom, slug, title, short, std, what, kb, ks, think, ex, mist, faq, sets):
    assert dom in DOM, slug
    return dict(dom=dom, slug=slug, title=title, short=short, std=std, what=what, kb=kb, ks=ks, think=think, ex=ex, mist=mist, faq=faq, sets=sets)


def b(w):
    return "<b>%s</b>" % w


def q_(x):
    return "‘%s’" % x


class K(id_sci.K):
    def G(self, groups, pos="Yang manakah tergolong dalam {g}?", neg="Yang manakah tidak tergolong dalam {g}?"):
        R = self
        names = sorted(groups)

        def mk():
            g = R.R.choice(names)
            mine = groups[g]
            other = [(h, x) for h in names if h != g for x in groups[h] if x not in mine]
            if neg and R.R.random() < 0.4 and len(mine) >= 3:
                h, a = R.R.choice(other)
                return it(neg.format(g=g), a, R.R.sample(mine, 3), "%s tergolong dalam %s." % (q_(a), h))
            a = R.R.choice(mine)
            ws = sorted({x for _, x in other})
            if len(ws) < 3:
                return None
            return it(pos.format(g=g), a, R.R.sample(ws, 3), "%s tergolong dalam %s." % (q_(a), g))
        return mk

    def TF(self, true, false, topic):
        R = self

        def mk():
            if R.R.random() < 0.5:
                a = R.R.choice(true)
                stem = R.R.choice(["Pernyataan manakah yang betul tentang %s?", "Yang manakah benar tentang %s?"]) % topic
                stem = stem.replace("benar", "betul")
                return it(stem, a, [f for f, _ in R.R.sample(false, 3)], a)
            f, c = R.R.choice(false)
            stem = R.R.choice(["Pernyataan manakah yang salah tentang %s?", "Yang manakah tidak betul tentang %s?"]) % topic
            return it(stem, f, R.R.sample(true, 3), "Pernyataan ‘%s’ salah. %s" % (f.rstrip("."), c))
        return mk

    def F(self, fn, *a):
        R = self

        def mk():
            return fn(R.R, *a)
        return mk


def _part(K_, t):
    if isinstance(t[1], dict):
        return [(K_.G(t[1], *(t[2:4] if len(t) > 2 else ())), 20)]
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
    out.append(("Soalan campuran", mix))
    out.append(("Betul atau salah?", [(K_.TF(tft, tff, topic), 20)]))
    return out


# ------------------------------------------------------------ fungsi soalan umum
def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    return R.sample(w, 3) if len(w) >= 3 else None


MARK = re.compile(r"\[([^\]|]+)\|([a-z]+)\]")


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
    return it("Apakah %s dalam ayat ini? %s" % (ask[lab], strip(s)), ans, ws, "%s ialah %s." % (q_(ans), ask[lab]))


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
    return it("Perkataan yang bergaris ialah … %s" % q, labels[l], ws, "%s ialah %s." % (q_(t), labels[l]))


def gap(R, rows):
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def spell(R, rows, stem="Perkataan manakah yang dieja dengan betul?", cs=False):
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    if not ws:
        return None
    return (item_cs if cs else it)(stem, good, list(ws), "Yang betul: %s" % good if good[-1] in ".?!" else "Ejaan yang betul: %s." % good)


def sent(R, rows, stem="Ayat manakah yang betul?"):
    """rows: (ayat betul, [ayat salah …], penjelasan)"""
    good, bad, e = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, e) if ws else None


def abjad_first(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws)[0]
    return it("Perkataan manakah yang datang dahulu mengikut susunan abjad: %s?" % ", ".join(ws), a, [w for w in ws if w != a], "Mengikut abjad, %s datang dahulu." % a)


def abjad_last(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws)[-1]
    return it("Perkataan manakah yang datang paling akhir mengikut susunan abjad: %s?" % ", ".join(ws), a, [w for w in ws if w != a], "Mengikut abjad, %s datang paling akhir." % a)


def huruf_next(R):
    A = "abcdefghijklmnopqrstuvwxyz"
    i = R.randrange(0, 25)
    a = A[i + 1].upper()
    w = [A[j].upper() for j in (i - 1, i + 2, i + 3, i + 4) if 0 <= j < 26 and j != i + 1]
    ws = pick4(R, a, w)
    return it("Huruf apakah yang datang selepas huruf %s?" % b(A[i].upper()), a, ws, "%s datang selepas %s." % (a, A[i].upper())) if ws else None


def suku(R, words):
    """words: perkataan dengan tanda sempang suku kata: bu-ku"""
    w = R.choice(words)
    n = w.count("-") + 1
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n + 3) if x > 0])
    return it("Berapakah suku kata dalam perkataan %s?" % b(w.replace("-", "")), str(n), ws, "%s ada %d suku kata: %s." % (w.replace("-", ""), n, w)) if ws else None


def suku_pecah(R, words):
    w = R.choice([x for x in words if "-" in x])
    plain = w.replace("-", "")
    parts = w.split("-")
    bad = set()
    for i in range(1, len(plain)):
        cand = plain[:i] + "-" + plain[i:]
        if cand != w:
            bad.add(cand)
    if len(parts) > 2:
        bad.add(parts[0] + "-" + "".join(parts[1:]))
    ws = pick4(R, w, sorted(bad))
    return it("Bagaimanakah perkataan %s dipecahkan kepada suku kata?" % b(plain), w, ws, "Suku kata %s ialah %s." % (plain, w)) if ws else None


# ------------------------------------------------------------ bina
def table(head, rows):
    h = "<table class='sn-table'><tr>%s</tr>" % "".join("<th>%s</th>" % x for x in head)
    return h + "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows) + "</table>"


def lesson(think, ex, mist):
    h = "<h2>Cara berfikir</h2>" + "".join("<p>%s</p>" % t for t in think)
    for q, st, a in ex:
        h += ("<div class='sn-ex'><span class='sn-ex-t'>Contoh</span><p class='sn-ex-q'>%s</p>%s<p class='sn-ex-a'>Jawapan: %s</p></div>"
              % (q, "".join("<p class='sn-ex-s'>%s</p>" % s for s in st), a))
    return h + "<h2>Kesalahan lazim</h2>" + table(["Salah", "Betul"], mist)


def ms(t):
    for a, c in SUB:
        t = t.replace(a, c)
    return t


def ok_text(s, where):
    t = re.sub(r"<[^>]+>", "", s)
    assert not BAD.search(t), ("bahasa Indonesia?", where, BAD.search(t).group(0), t[:90])
    assert '"' not in t and "'" not in t, ("petikan", where, t[:90])
    return id_sci.ok_text(s, where)


def build(grade, u, sort):
    n = GRADES[grade]
    U_ = Unit(370000 + 1000 * n + sort)
    sets = U_.sets(u["sets"](K(U_.R)))
    for s in sets:
        for x in s["items"]:
            e = ms(x["e"]).replace("!.", "!").replace("?.", "?")
            if e[:1].isalpha() and e[:1].islower():
                e = e[0].upper() + e[1:]
            q = ms(x["q"])
            if q[:1].isalpha() and q[:1].islower():
                q = q[0].upper() + q[1:]
            x["q"], x["e"] = esc(q), esc(e)
            x["c"] = [esc(ms(c)) for c in x["c"]]
            assert len(set(x["c"])) == 4, (u["slug"], x["q"], x["c"])
            for t in [x["q"], x["e"]] + x["c"]:
                ok_text(t, u["slug"])
    body = lesson([esc(t) for t in u["think"]], [(esc(q), [esc(t) for t in st], esc(a)) for q, st, a in u["ex"]],
                  [(esc(a), esc(c)) for a, c in u["mist"]])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["std"], u["what"], body) + tuple(a + c for a, c in u["faq"]):
        ok_text(s, u["slug"])
    for s in (u["title"], u["short"], u["kb"], u["ks"], u["what"]):
        assert "<" not in s, s
    assert re.match(r"^[a-z0-9-]+$", u["slug"]), u["slug"]
    lim = (50, 45, 110) if n <= 2 else (60, 60, 150)
    assert len(u["title"]) <= lim[0] and len(u["kb"]) <= lim[1] and len(u["ks"]) <= lim[2], (u["slug"], len(u["title"]), len(u["kb"]), len(u["ks"]))
    dom = DOM[u["dom"]]
    lv = level(grade)
    k = "KSSR" if n <= 6 else "KSSM"
    write_unit("my", "bahasa-melayu", grade, {
        "slug": u["slug"], "title": u["title"],
        "seo_title": "%s – Bahasa Melayu %s: Latihan dan Lembaran Kerja dengan Jawapan" % (u["short"], lv),
        "short_title": u["short"], "domain": dom, "standard_code": "DSKP %s Bahasa Melayu · %s · %s" % (k, lv, dom),
        "standard_url": STD_URL if n <= 6 else STD_URL_M,
        "standard_text": u["std"] + " (ringkasan Dokumen Standard Kurikulum dan Pentaksiran %s Bahasa Melayu, %s)" % (k, lv),
        "meta_desc": "Latihan Bahasa Melayu %s: %s – %s. 100 soalan dalam talian dengan penjelasan dan lembaran kerja A4 dengan jawapan untuk dicetak." % (lv, u["short"], u["what"]),
        "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
        "faq": [{"q": esc(q), "a": esc(a)} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED,
    })


def units(grade):
    return importlib.import_module(MODULE[grade]).UNITS(grade)


def main():
    grades = [sys.argv[1]] if len(sys.argv) > 1 else list(GRADES)
    only = sys.argv[2:]
    for grade in grades:
        for i, u in enumerate(units(grade)):
            if only and u["slug"] not in only and str(i + 1) not in only:
                continue
            build(grade, u, i + 1)
            print("wrote", grade, u["slug"])


if __name__ == "__main__":
    import bm
    bm.main()
