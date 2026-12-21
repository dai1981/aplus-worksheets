# -*- coding: utf-8 -*-
"""Ehliyet sınavı alıştırmaları için resimli sorular (drv.py tr): trafik işaretleri, ışıklar, yer işaretlemeleri."""
from sci_common import item
import tr_drv_signs as S
from us_dmv import near

KINDS = ["tehlike uyarı işareti", "trafik tanzim işareti", "trafik bilgi işareti", "duraklama ve park etme işareti"]
LET = "ABCD"


def cap(t):
    t = t.strip()
    if not t:
        return t
    if t[0] == "i":
        return "İ" + t[1:]
    if t[0] == "ı":
        return "I" + t[1:]
    return t[0].upper() + t[1:]


def dot(t):
    t = cap(t)
    return t if t[-1:] in ".?!" else t + "."


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "“%s” işareti" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Bu işaretin anlamı nedir?", "Bu işaret sürücüye ne bildirir?", "Bu trafik işareti neyi gösterir?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "Bu, %s. Anlamı: %s." % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Bu işareti gören sürücü ne yapmalıdır?", "Bu işaretin bulunduğu yerde doğru davranış hangisidir?",
                      "Bu işarete göre sürücünün yapması gereken nedir?"])
        return item(S.one(k) + q, a, w, "%s: %s. Bu nedenle: %s" % (cap(nm(k)), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Bu işaretin adı nedir?", "Şekildeki trafik işareti hangisidir?"]), a, w,
                    "Bu, %s. Anlamı: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "Bu işaret hangi gruptandır?", cap(a), [cap(x) for x in w],
                    "%s, %s grubundandır. Tehlike uyarı işaretleri kırmızı kenarlı üçgendir; trafik tanzim işaretleri çoğunlukla yuvarlaktır; "
                    "trafik bilgi işaretleri mavi veya yeşil dikdörtgendir; duraklama ve park etme işaretleri park ve duraklamayı düzenler." % (cap(nm(k)), a))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("Hangi işaretin anlamı şudur: %s?%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i],
                  [x for x in LET if x != LET[i]],
                  "Doğru cevap %s: %s. Diğerleri: %s." % (LET[i], nm(k), ", ".join("%s %s" % (LET[j], nm(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("Aşağıdakilerden hangisi “%s” grubundandır?%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "Doğru cevap %s: %s, %s grubundandır. %s" % (LET[i], nm(k), kk, " ".join("%s: %s." % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='iki trafik işareti' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("1 ve 2 numaralı işaretlerin adları sırasıyla hangisidir?" + svg, ans, w,
                  "1 numara: %s, anlamı %s. 2 numara: %s, anlamı %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("kırmızı kenarlı beyaz üçgen", "tehlike uyarı işareti; ilerideki bir tehlikeyi bildirir"),
          ("kırmızı kenarlı beyaz daire", "yasaklama veya kısıtlama bildiren trafik tanzim işareti"),
          ("mavi zeminli daire", "mecburiyet bildiren trafik tanzim işareti"),
          ("üzerinde DUR yazan kırmızı sekizgen", "durmayı ve yol vermeyi zorunlu kılan işaret"),
          ("ters duran kırmızı kenarlı üçgen", "yol vermeyi zorunlu kılan işaret"),
          ("yeşil zeminli dikdörtgen", "otoyolla ilgili bilgi işareti")]
MARKS = [("yol ortasındaki düz (devamlı) çizgi", "üzerinden geçmek ve çizgiyi aşmak yasaktır"),
         ("yol ortasındaki kesik çizgi", "güvenli olduğunda geçilebilir, şerit değiştirilebilir"),
         ("çift düz çizgi", "iki çizgi de kesinlikle aşılamaz"),
         ("ışıklı kavşaktaki enine düz çizgi", "dur çizgisidir; araç bu çizginin gerisinde durur"),
         ("yola enine çizilmiş geniş beyaz şeritler (zebra)", "yaya geçididir"),
         ("taralı alan (zebra çizgili ada)", "üzerine girmek, durmak ve park etmek yasaktır")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [x[1] for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("Şekli %s olan işaret nedir?" % s, cap(m), [cap(x) for x in w[:3]], "Şekli %s olan işaret: %s." % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Aşağıdaki işaretin şekli nasıldır: %s?" % m, cap(s), [cap(x) for x in w[:3]], "%s: %s." % (cap(m), s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("Şu yer işaretlemesinin anlamı nedir: %s?" % s, cap(m), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("Hangi yer işaretlemesinin anlamı şudur: %s?" % m, cap(s), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [cap(x[3]) for x in S.LIGHTS if x[0] != key and x[3] != act] + ["Işık değişmeden geçmek için hızlanmalı."], cap(act))
        return item(S.light_svg(st) + "Trafik ışığı şekildeki gibi yanıyor. Sürücü ne yapmalıdır?", cap(act), w,
                    "Şekil: %s. Sürücü %s" % (nmz, act))
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Şekildeki trafik ışığı hangisidir?", cap(nmz), w[:3], "Şekil: %s. Sürücü %s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Geçebilir, karşı şerit boşsa ve güvenliyse" if ok else "Geçemez"
    w = ["Geçemez", "Geçebilir, karşı şerit boşsa ve güvenliyse",
         "Geçebilir, uzun korna çalarsa", "Geçebilir, dörtlü flaşörü yakarsa"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Mavi araç yavaş giden kamyonun arkasında. Yolun ortasında %s var. "
                "Mavi araç geçmek için bu çizgiyi aşabilir mi?" % S.CENTRE[k][0], a, w,
                "Kesik çizgi güvenli olduğunda aşılabilir; düz çizgi aşılamaz. "
                "Yan yana iki çizgi varsa senin tarafındaki çizgiye göre davranılır.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Mavi araç sağ şeritte yukarı doğru gidiyor. Yolun ortasındaki çizgi hangisidir?", cap(a), [cap(x) for x in w[:3]],
                "Şekildeki çizgi: %s. %s" % (a, "Güvenliyse aşılabilir." if S.may_cross(k) else "Bu çizgi aşılamaz."))
