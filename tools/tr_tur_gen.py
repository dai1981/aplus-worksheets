# -*- coding: utf-8 -*-
"""Türkçe: soru fonksiyonları（maker(R, …) → item）。alfabe, hece, ünlü uyumu, çoğul ve hâl ekleri, ses olayları, işaretli cümleler…"""
import re
from tr_sci import it, up1
from ela_common import item_cs


def b(w):
    return "<b>%s</b>" % w


def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return R.sample(w, 3)


def low(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def UP(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


# ------------------------------------------------------------ alfabe, harf, hece
ABC = "abcçdefgğhıijklmnoöprsştuüvyz"
VOWEL = "aeıioöuü"
BACK = "aıou"
FRONT = "eiöü"
HARD = "fstkçşhp"


def harf_next(R):
    i = R.randrange(0, len(ABC) - 1)
    a = UP(ABC[i + 1])
    ws = pick4(R, a, [UP(ABC[j]) for j in (i - 1, i + 2, i + 3, i + 4) if 0 <= j < len(ABC)])
    return it("Alfabede %s harfinden sonra hangi harf gelir?" % b(UP(ABC[i])), a, ws, "Alfabe sırası: %s, %s." % (UP(ABC[i]), a)) if ws else None


def harf_prev(R):
    i = R.randrange(1, len(ABC))
    a = UP(ABC[i - 1])
    ws = pick4(R, a, [UP(ABC[j]) for j in (i - 4, i - 3, i - 2, i + 1) if 0 <= j < len(ABC)])
    return it("Alfabede %s harfinden önce hangi harf gelir?" % b(UP(ABC[i])), a, ws, "Alfabe sırası: %s, %s." % (a, UP(ABC[i]))) if ws else None


def abc_key(w):
    return [ABC.index(c) for c in low(w) if c in ABC]


def abc_first(R, words, last=False):
    ws = R.sample(words, 4)
    if len({low(w)[0] for w in ws}) < 2:
        return None
    srt = sorted(ws, key=abc_key)
    a = srt[-1] if last else srt[0]
    if abc_key(srt[0 if not last else -1]) == abc_key(srt[1 if not last else -2]):
        return None
    q = "Aşağıdaki kelimeler alfabetik sıraya dizilirse hangisi %s olur?" % ("en sonda" if last else "en başta")
    return it(q, a, [w for w in ws if w != a], "Alfabetik sıra: %s." % ", ".join(srt))


def abc_order(R, words):
    ws = R.sample(words, 4)
    srt = sorted(ws, key=abc_key)
    if len({tuple(abc_key(w)) for w in ws}) < 4:
        return None
    a = ", ".join(srt)
    bad = set()
    for _ in range(30):
        p = ws[:]
        R.shuffle(p)
        if p != srt:
            bad.add(", ".join(p))
    bad = sorted(bad)
    return it("Hangi sıralama alfabetiktir?", a, R.sample(bad, 3), "Alfabetik sıra: %s." % a) if len(bad) >= 3 else None


def ilk_harf(R, words):
    w = R.choice(words)
    a = UP(low(w)[0])
    i = ABC.index(low(w)[0])
    ws = pick4(R, a, [UP(ABC[j]) for j in (i - 2, i - 1, i + 1, i + 2, i + 3) if 0 <= j < len(ABC) and ABC[j] != "ğ"])
    return it("%s kelimesi hangi harfle başlar?" % b(w), a, ws, "%s kelimesinin ilk harfi %s." % (up1(w), a)) if ws else None


def son_harf(R, words):
    w = R.choice(words)
    a = UP(low(w)[-1])
    i = ABC.index(low(w)[-1])
    ws = pick4(R, a, [UP(c) for c in low(w)[:-1] if UP(c) != a] + [UP(ABC[j]) for j in (i - 1, i + 1, i + 2) if 0 <= j < len(ABC)])
    return it("%s kelimesi hangi harfle biter?" % b(w), a, ws, "%s kelimesinin son harfi %s." % (up1(w), a)) if ws else None


def unlu_sayi(R, words):
    w = R.choice(words)
    n = sum(1 for c in low(w) if c in VOWEL)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0])
    return it("%s kelimesinde kaç tane ünlü (sesli harf) vardır?" % b(w), str(n), ws,
              "%s kelimesindeki ünlüler: %s." % (up1(w), ", ".join(c for c in low(w) if c in VOWEL))) if ws else None


def unlu_bul(R):
    a = R.choice(VOWEL)
    cons = [c for c in ABC if c not in VOWEL and c != "ğ"]
    return it("Aşağıdaki harflerden hangisi ünlüdür (sesli harftir)?", UP(a), [UP(c) for c in R.sample(cons, 3)],
              "Türkçede 8 ünlü vardır: A, E, I, İ, O, Ö, U, Ü.")


def unsuz_bul(R):
    cons = [c for c in ABC if c not in VOWEL and c != "ğ"]
    a = R.choice(cons)
    return it("Aşağıdaki harflerden hangisi ünsüzdür (sessiz harftir)?", UP(a), [UP(c) for c in R.sample(VOWEL, 3)],
              "%s bir ünsüzdür. Ünlüler: A, E, I, İ, O, Ö, U, Ü." % UP(a))


def hece(w):
    """Türkçe hece bölme: iki ünlü arasındaki son ünsüz sonraki heceye geçer"""
    w = low(w)
    pos = [i for i, c in enumerate(w) if c in VOWEL]
    if not pos:
        return [w]
    cuts = []
    for a, bb in zip(pos, pos[1:]):
        c = bb - a - 1
        cuts.append(bb if c == 0 else bb - 1)
    out, s = [], 0
    for c in cuts:
        out.append(w[s:c])
        s = c
    out.append(w[s:])
    return out


def hece_sayi(R, words):
    w = R.choice(words)
    h = hece(w)
    n = len(h)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0])
    return it("%s kelimesi kaç hecelidir?" % b(w), str(n), ws, "%s: %s (%d hece)." % (up1(w), "-".join(h), n)) if ws else None


def _bad_split(w):
    h = hece(w)
    t = "".join(h)
    good = "-".join(h)
    n = len(h)
    out = set()
    from itertools import combinations
    for k in (n - 1, n, n + 1):
        if k < 1 or k > len(t) - 1:
            continue
        for cc in combinations(range(1, len(t)), k):
            parts = [t[a:bb] for a, bb in zip((0,) + cc, cc + (len(t),))]
            v = "-".join(parts)
            if v != good and sum(1 for p in parts if not any(ch in VOWEL for ch in p)) <= 1:
                out.add(v)
    near = sorted(out, key=lambda v: sum(1 for a, bb in zip(v, good) if a != bb) + abs(len(v) - len(good)))
    return near[:8]


def hece_bol(R, words):
    w = R.choice([x for x in words if len(hece(x)) >= 2])
    a = "-".join(hece(w))
    ws = pick4(R, a, _bad_split(w))
    return it("%s kelimesi hecelerine nasıl ayrılır?" % b(w), a, ws, "Doğru hece bölümü: %s. Her hecede bir ünlü bulunur." % a) if ws else None


def hece_ilk(R, words):
    w = R.choice([x for x in words if len(hece(x)) >= 2])
    h = hece(w)
    a = h[0]
    ws = pick4(R, a, [h[1]] + [h[0][:-1], h[0] + h[1][:1], "".join(h[:2])] + [x[0] for x in (hece(y) for y in R.sample(words, 4))])
    return it("%s kelimesinin ilk hecesi hangisidir?" % b(w), a, ws, "%s: %s." % (up1(w), "-".join(h))) if ws else None


# ------------------------------------------------------------ ünlü uyumu ve ekler
def son_unlu(w):
    for c in reversed(low(w)):
        if c in VOWEL:
            return c
    return "e"


def buyuk_uyum(w):
    v = [c for c in low(w) if c in VOWEL]
    return all(c in BACK for c in v) or all(c in FRONT for c in v)


def uyum_q(R, words, uyar=True):
    good = [w for w in words if buyuk_uyum(w) == uyar]
    bad = [w for w in words if buyuk_uyum(w) != uyar]
    a = R.choice(good)
    q = "Aşağıdaki kelimelerden hangisi büyük ünlü uyumuna %s?" % ("uyar" if uyar else "uymaz")
    v = ", ".join(c for c in low(a) if c in VOWEL)
    e = "%s kelimesinin ünlüleri: %s. %s" % (up1(a), v, "Hepsi kalın ya da hepsi ince olduğu için uyar." if uyar else "Kalın ve ince ünlüler karıştığı için uymaz.")
    return it(q, a, R.sample(bad, 3), e)


def cogul(w):
    return w + ("lar" if son_unlu(w) in BACK else "ler")


def cogul_q(R, words):
    w = R.choice(words)
    a = cogul(w)
    alt = w + ("ler" if a.endswith("lar") else "lar")
    ws = pick4(R, a, [alt, w + "lır" if a.endswith("lar") else w + "lir", w + "nar" if a.endswith("lar") else w + "ner", w + "la" if a.endswith("lar") else w + "le"])
    return it("%s kelimesinin çoğulu hangisidir?" % b(w), a, ws,
              "Son hecedeki ünlü %s olduğu için %s eki gelir: %s." % (son_unlu(w), "-lar" if a.endswith("lar") else "-ler", a)) if ws else None


def cogul_ek(R, words):
    w = R.choice(words)
    a = "-lar" if son_unlu(w) in BACK else "-ler"
    return it("%s kelimesine hangi çoğul eki getirilir?" % b(w), a, R.sample([x for x in ("-lar", "-ler", "-lır", "-lir", "-lur", "-lür") if x != a], 3),
              "Son ünlü %s, bu yüzden %s: %s." % (son_unlu(w), a, cogul(w)))


def bulunma(w, ozel=False):
    v = "a" if son_unlu(w) in BACK else "e"
    c = "t" if low(w)[-1] in HARD else "d"
    return w + ("’" if ozel else "") + c + v


def bulunma_q(R, words, ozel=False):
    w = R.choice(words)
    a = bulunma(w, ozel)
    ap = "’" if ozel else ""
    v = "a" if son_unlu(w) in BACK else "e"
    c = "t" if low(w)[-1] in HARD else "d"
    alts = [w + ap + cc + vv for cc in "dt" for vv in "ae" if cc + vv != c + v]
    if ozel:
        alts.append(w + c + v)
    ws = pick4(R, a, alts)
    why = "Son ses sert ünsüz (f, s, t, k, ç, ş, h, p) olduğu için ek -%s%s olur." % (c, v) if c == "t" else "Son ses sert ünsüz olmadığı için ek -%s%s olur." % (c, v)
    if ozel:
        why += " Özel isimlere gelen ek kesme işaretiyle ayrılır."
    return it("%s kelimesine ‘-de/-da’ eki doğru olarak hangisinde getirilmiştir?" % b(w), a, ws, why) if ws else None


# ------------------------------------------------------------ işaretli cümleler: [kelime|etiket]
MARK = re.compile(r"\[([^\]|]+)\|([a-zğüşöçı]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, ask, stem="Aşağıdaki cümlede %s hangisidir?<br>%s"):
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    anss = [t for t, l in ch if l == lab]
    ans = R.choice(anss)
    if len(anss) > 1 and ask.get("_one"):
        return None
    other = [t for t, l in ch if l != lab and t not in anss]
    words = [w.strip(",.?!") for w in strip(s).split()]
    same = {w for t in anss for w in t.split()}
    words = [w for w in words if w not in same and len(w) > 1]
    ws = pick4(R, ans, [o for o in other if o not in anss] + [w for w in words if w not in anss and w not in other])
    if not ws or any(x in anss for x in ws):
        return None
    return it(stem % (ask[lab], strip(s)), ans, ws, "‘%s’: %s." % (ans, ask[lab]))


def mark_name(R, rows, labels, stem="Aşağıdaki cümlede altı çizili bölüm hangisidir?<br>%s", extra=()):
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    done = [False]

    def sub(m):
        if not done[0] and m.group(1) == t and m.group(2) == l:
            done[0] = True
            return "<u>%s</u>" % m.group(1)
        return m.group(1)
    q = MARK.sub(sub, s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it(stem % q, labels[l], ws, "‘%s’: %s." % (t, labels[l]))


# ------------------------------------------------------------ genel
def gap(R, rows):
    """rows: [(cümle ___, cevap, [yanlışlar], açıklama)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def spell(R, rows, stem="Hangi kelimenin yazımı doğrudur?"):
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, "Doğrusu: %s." % good) if ws else None


def sent_right(R, rows, stem="Hangi cümlenin yazımı doğrudur?"):
    """rows: [(doğru cümle, [yanlış cümleler], açıklama)]。çeldiriciler başka satırların yanlış cümleleri"""
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    others = [x for j, (_, bb, _) in enumerate(rows) if j != i for x in bb]
    if len(others) < 3:
        return None
    return item_cs(stem, good, R.sample(others, 3), e)


def sent_wrong(R, rows, stem="Hangi cümlede yazım yanlışı vardır?"):
    i = R.randrange(len(rows))
    good, bad, e = rows[i]
    a = R.choice(bad)
    others = [g for j, (g, _, _) in enumerate(rows) if j != i]
    if len(others) < 3:
        return None
    return item_cs(stem, a, R.sample(others, 3), "Doğrusu: ‘%s’ %s" % (good, e))


def meaning(R, words, stem="Hangi cümlede %s kelimesi ‘%s’ anlamında kullanılmıştır?"):
    """words: {kelime: {anlam: [cümleler]}}"""
    w = R.choice(sorted(words))
    ms = words[w]
    m = R.choice(sorted(ms))
    a = R.choice(ms[m])
    bad = [s for mm in sorted(ms) if mm != m for s in ms[mm]]
    if len(bad) < 3:
        return None
    return it(stem % (b(w), m), a, R.sample(bad, 3), "Bu cümlede ‘%s’ kelimesi ‘%s’ anlamındadır." % (w, m))


def meaning_of(R, words):
    """altı çizili kelimenin anlamı（aynı kelimenin anlamları ve başka kelimelerin anlamları çeldirici）"""
    w = R.choice(sorted(words))
    ms = words[w]
    m = R.choice(sorted(ms))
    s = R.choice(ms[m])
    q = re.sub(r"\b(%s\w*)" % re.escape(w), lambda mm: "<u>%s</u>" % mm.group(1), s, count=1, flags=re.I)
    if "<u>" not in q:
        return None
    bad = [mm for mm in sorted(ms) if mm != m] + [mm for ww in sorted(words) if ww != w for mm in sorted(words[ww])]
    ws = pick4(R, m, bad[:len(ms) - 1] + R.sample(bad[len(ms) - 1:], min(4, len(bad) - len(ms) + 1)))
    return it("Altı çizili kelime hangi anlamda kullanılmıştır?<br>%s" % q, m, ws, "Bu cümlede ‘%s’: %s." % (w, m)) if ws else None


# ------------------------------------------------------------ büyük harf: [Özel] isimler köşeli parantezde
NAMEB = re.compile(r"\[([^\]]+)\]")


def _lo1(w):
    return low(w[0]) + w[1:]


def kapital_variants(s):
    good = NAMEB.sub(lambda m: m.group(1), s)
    names = NAMEB.findall(s)
    bad = set()
    for n in names:
        bad.add(NAMEB.sub(lambda m: _lo1(m.group(1)) if m.group(1) == n else m.group(1), s))
    if not s.startswith("["):
        bad.add(_lo1(good))
    plain = NAMEB.sub("", s)
    for w in re.findall(r"\b[a-zçğıöşü]{3,}\b", plain):
        bad.add(re.sub(r"\b%s\b" % w, up1(w), good, count=1))
    bad.discard(good)
    return good, sorted(bad)


def kapital_right(R, rows):
    good, bad = kapital_variants(R.choice(rows))
    ws = pick4(R, good, bad)
    return item_cs("Hangi cümlede büyük harfler doğru kullanılmıştır?", good, ws, "Doğrusu: %s Cümle ve özel isimler büyük harfle başlar." % good) if ws else None


def kapital_wrong(R, rows):
    i = R.randrange(len(rows))
    good, bad = kapital_variants(rows[i])
    a = R.choice(bad)
    others = [kapital_variants(r)[0] for j, r in enumerate(rows) if j != i]
    return item_cs("Hangi cümlede büyük harf yanlışı vardır?", a, R.sample(others, 3), "Doğrusu: %s" % good)


# ------------------------------------------------------------ fiil çekimi（3. tekil ve 1. tekil kişi）
def h4(w):
    v = son_unlu(w)
    return {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[v]


def h2(w):
    return "a" if son_unlu(w) in BACK else "e"


def gecmis(st):
    return st + ("t" if st[-1] in HARD else "d") + h4(st)


def simdiki(st):
    if st[-1] in "ae":
        b_ = st[:-1]
        return b_ + h4(b_) + "yor"
    if st[-1] in VOWEL:
        return st + "yor"
    return st + h4(st) + "yor"


def gelecek(st):
    return st + ("y" if st[-1] in VOWEL else "") + ("acak" if h2(st) == "a" else "ecek")


def mis(st):
    return st + "m" + h4(st) + "ş"


def kisi1(form, kind):
    if kind == "gecmis":
        return form + "m"
    if kind == "simdiki":
        return form + "um"
    if kind == "gelecek":
        return form[:-1] + "ğ" + h4(form) + "m"
    return form + h4(form) + "m"


FIIL = [("gel", "gelir", "eve"), ("oku", "okur", "kitap"), ("yaz", "yazar", "mektup"), ("koş", "koşar", "parkta"), ("bak", "bakar", "pencereden"),
        ("çiz", "çizer", "resim"), ("iç", "içer", "süt"), ("uyu", "uyur", "erkenden"), ("oyna", "oynar", "top"), ("dinle", "dinler", "müzik"),
        ("gül", "güler", "fıkraya"), ("bil", "bilir", "cevabı"), ("al", "alır", "ekmek"), ("ver", "verir", "hediye"), ("gör", "görür", "rüya"),
        ("bul", "bulur", "anahtarı"), ("sev", "sever", "kedileri"), ("anlat", "anlatır", "masal"), ("taşı", "taşır", "sandalye"),
        ("yüz", "yüzer", "denizde"), ("topla", "toplar", "çiçek"), ("söyle", "söyler", "şarkı"), ("yürü", "yürür", "sahilde"),
        ("temizle", "temizler", "odayı"), ("sula", "sular", "çiçekleri"), ("bekle", "bekler", "otobüsü"), ("izle", "izler", "film"), ("yap", "yapar", "kek")]
ZAMAN = {"gecmis": ("geçmiş zaman (-di)", "Dün"), "simdiki": ("şimdiki zaman (-yor)", "Şu anda"), "gelecek": ("gelecek zaman (-ecek)", "Yarın"),
         "genis": ("geniş zaman (-r)", "Her gün")}


def form_of(st, ger, kind):
    return {"gecmis": gecmis(st), "simdiki": simdiki(st), "gelecek": gelecek(st), "genis": ger}[kind]


def zaman_q(R):
    st, ger, _ = R.choice(FIIL)
    kind = R.choice(sorted(ZAMAN))
    f = form_of(st, ger, kind)
    if R.random() < 0.4:
        f = kisi1(f, kind)
    return it("%s fiili hangi zamanda çekimlenmiştir?" % b(f), ZAMAN[kind][0], [ZAMAN[k][0] for k in sorted(ZAMAN) if k != kind],
              "%s: %s." % (up1(f), ZAMAN[kind][0]))


def zaman_gap(R):
    st, ger, obj = R.choice(FIIL)
    kind = R.choice(sorted(ZAMAN))
    a = kisi1(form_of(st, ger, kind), kind)
    ws = [kisi1(form_of(st, ger, k), k) for k in sorted(ZAMAN) if k != kind]
    q = "Ben %s %s ___. (%s)" % (low(ZAMAN[kind][1]), obj, st + ("mak" if h2(st) == "a" else "mek"))
    return it("Boşluğa hangisi gelmelidir? " + q, a, ws, "‘%s’ sözü %s bildirir: %s." % (ZAMAN[kind][1], ZAMAN[kind][0], a))


def fiil_kok(R):
    st, ger, _ = R.choice(FIIL)
    kind = R.choice(sorted(ZAMAN))
    f = form_of(st, ger, kind)
    ws = pick4(R, st, [f[:len(st) + 1], st[:-1] if len(st) > 2 else st + "a", f[:-2], st + h4(st)])
    return it("%s fiilinin kökü hangisidir?" % b(f), st, ws, "Ekleri çıkarınca kök kalır: %s." % st) if ws else None


# ------------------------------------------------------------ gerçek / mecaz / terim anlam
def anlam_pick(R, rows, want):
    """rows: [(cümle (<u>kelime</u> ile), tür)]"""
    good = [s for s, t in rows if t == want]
    bad = [s for s, t in rows if t != want]
    a = R.choice(good)
    return it("Hangi cümlede altı çizili kelime %s anlamda kullanılmıştır?" % want, a, R.sample(bad, 3), "Bu cümlede altı çizili kelime %s anlamdadır." % want)


# ------------------------------------------------------------ metin: konu, ana fikir, başlık
def metin_q(R, rows, kind):
    """rows: [(metin, konu, ana fikir, başlık)]"""
    i = R.randrange(len(rows))
    t = rows[i]
    k = {"konu": 1, "ana fikir": 2, "başlık": 3}[kind]
    a = t[k]
    bad = [r[k] for j, r in enumerate(rows) if j != i]
    if kind != "başlık":
        bad = bad + ([t[1]] if kind == "ana fikir" else [])
    ws = pick4(R, a, R.sample(bad, min(6, len(bad))))
    stem = {"konu": "Bu metnin konusu nedir?", "ana fikir": "Bu metnin ana fikri nedir?", "başlık": "Bu metne en uygun başlık hangisidir?"}[kind]
    return it("<span class='pas'>%s</span>%s" % (t[0], stem), a, ws, "%s: %s." % (up1(kind), a.rstrip("."))) if ws else None


# ------------------------------------------------------------ kök + ek ayırma
def ayir_q(R, rows):
    """rows: [(kök, ek)]"""
    k, e = R.choice(rows)
    w = k + e
    a = "%s + %s" % (k, e)
    bad = []
    for d in (-2, -1, 1, 2):
        c = len(k) + d
        if 1 <= c < len(w):
            bad.append("%s + %s" % (w[:c], w[c:]))
    ws = pick4(R, a, bad)
    return it("%s kelimesi kök ve eke nasıl ayrılır?" % b(w), a, ws, "Kök: %s, ek: -%s." % (k, e)) if ws else None


# ------------------------------------------------------------ kipler（7. sınıf）
def gereklilik(st):
    return st + ("malı" if h2(st) == "a" else "meli")


def istek1(st):
    return st + ("y" if st[-1] in VOWEL else "") + ("alım" if h2(st) == "a" else "elim")


def sart(st):
    return st + ("sa" if h2(st) == "a" else "se")


def emir3(st):
    return st + "s" + h4(st) + "n"


KIP = {"gecmis": ("görülen geçmiş zaman (-di)", "haber"), "mis": ("öğrenilen geçmiş zaman (-miş)", "haber"), "simdiki": ("şimdiki zaman (-yor)", "haber"),
       "gelecek": ("gelecek zaman (-ecek)", "haber"), "genis": ("geniş zaman (-r)", "haber"), "gereklilik": ("gereklilik kipi (-meli)", "dilek"),
       "istek": ("istek kipi (-e)", "dilek"), "sart": ("şart kipi (-se)", "dilek"), "emir": ("emir kipi", "dilek")}


def kip_form(st, ger, kind):
    return {"gecmis": gecmis(st), "mis": mis(st), "simdiki": simdiki(st), "gelecek": gelecek(st), "genis": ger, "gereklilik": gereklilik(st),
            "istek": istek1(st), "sart": sart(st), "emir": emir3(st)}[kind]


def kip_q(R, kinds, all_kinds=None):
    st, ger, _ = R.choice(FIIL)
    kind = R.choice(kinds)
    f = kip_form(st, ger, kind)
    pool = [KIP[k][0] for k in (all_kinds or sorted(KIP)) if k != kind]
    return it("%s fiili hangi kiple çekimlenmiştir?" % b(f), KIP[kind][0], R.sample(pool, 3), "%s: %s." % (up1(f), KIP[kind][0]))


def kip_tur(R):
    st, ger, _ = R.choice(FIIL)
    kind = R.choice(sorted(KIP))
    f = kip_form(st, ger, kind)
    a = "%s kipi" % KIP[kind][1]
    return it("%s fiili haber kipiyle mi, dilek kipiyle mi çekimlenmiştir?" % b(f), a, [x for x in ["haber kipi", "dilek kipi", "ek-fiil", "fiilimsi"] if x != a],
              "%s: %s, %s." % (up1(f), KIP[kind][0], a))


EKFIIL_ISIM = ["hasta", "öğretmen", "yorgun", "çocuk", "mutlu", "evde", "okulda", "güzel", "akıllı", "doktor", "sıcak", "kalabalık", "üzgün", "sessiz",
               "neşeli", "bahçede", "küçük", "başarılı", "sınıfta", "temiz", "hazır", "uzak", "sakin"]
EKFIIL = {"hikaye": "hikâye (-di)", "rivayet": "rivayet (-miş)", "sart": "şart (-se)", "dir": "genişletme (-dir)"}


def ekfiil(w, kind):
    y = "y" if low(w)[-1] in VOWEL else ""
    hard = low(w)[-1] in HARD
    if kind == "hikaye":
        return w + y + ("t" if hard else "d") + h4(w)
    if kind == "rivayet":
        return w + y + "m" + h4(w) + "ş"
    if kind == "sart":
        return w + y + "s" + h2(w)
    return w + ("t" if hard else "d") + h4(w) + "r"


def ekfiil_q(R):
    w = R.choice(EKFIIL_ISIM)
    kind = R.choice(sorted(EKFIIL))
    f = ekfiil(w, kind)
    return it("%s kelimesindeki ek-fiil hangisidir?" % b(f), EKFIIL[kind], [EKFIIL[k] for k in sorted(EKFIIL) if k != kind],
              "%s: %s." % (up1(f), EKFIIL[kind]))


BIRLESIK = {"simdiki+hikaye": ("şimdiki zamanın hikâyesi", lambda st, ger: simdiki(st) + "du"),
            "mis+hikaye": ("öğrenilen geçmiş zamanın hikâyesi", lambda st, ger: mis(st) + "t" + h4(mis(st))),
            "gelecek+hikaye": ("gelecek zamanın hikâyesi", lambda st, ger: gelecek(st) + "t" + h4(gelecek(st))),
            "genis+hikaye": ("geniş zamanın hikâyesi", lambda st, ger: ger + "d" + h4(ger)),
            "simdiki+rivayet": ("şimdiki zamanın rivayeti", lambda st, ger: simdiki(st) + "muş"),
            "gelecek+rivayet": ("gelecek zamanın rivayeti", lambda st, ger: gelecek(st) + "m" + h4(gelecek(st)) + "ş"),
            "genis+sart": ("geniş zamanın şartı", lambda st, ger: ger + "s" + h2(ger)),
            "gereklilik+hikaye": ("gereklilik kipinin hikâyesi", lambda st, ger: gereklilik(st) + "yd" + h4(gereklilik(st)))}


def birlesik_q(R):
    st, ger, _ = R.choice(FIIL)
    k = R.choice(sorted(BIRLESIK))
    name, fn = BIRLESIK[k]
    f = fn(st, ger)
    pool = [BIRLESIK[x][0] for x in sorted(BIRLESIK) if x != k]
    return it("%s fiili hangi birleşik zamanla çekimlenmiştir?" % b(f), name, R.sample(pool, 3), "%s: %s." % (up1(f), name))
