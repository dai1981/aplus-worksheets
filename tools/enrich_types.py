# -*- coding: utf-8 -*-
"""
問題の型が少ない算数・数学の単元（数字を除いた問題文の種類が 15 未満）に、ほかの型の問題を足す。
元の問題から作るので、どの国・言語の単元にも使える（文言は L の表。新しい言語は L に足す）。

  E1 答え合わせ   元の問題＋「答えは 92。正しい？」→ 正しい／まちがい、答えは …
  E2 逆に考える   「答えが 92 になるのはどれ？」→ 同じセットの短い問題 4 つ
  E3 まちがい探し 「まちがっているのはどれ？」→ 式と答え 4 つ（1 つだけ誤答）
  E4 □に入る数    「34 + □ = 92」（式の問題だけ）

各セットで同じ型が多い問題を 6 問ずつ置き換える（追加問題 "more" は各セット 12 問）。
生成スクリプトで単元を作り直したら、more_build.py merge のあとにもう一度実行する。

  python3 tools/enrich_types.py [--only 正規表現] [--dry]
"""
import collections, glob, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import more_build as MB

MATH = set(MB.MATH)
LIMIT = 15
NB = "\u00a0"

L = {
    "en": ("Answer given: <b>{x}</b>. Is it correct?", "Correct", "Wrong – it is {y}",
           "Which one has the answer <b>{a}</b>?", "Which answer is wrong?", "Which number goes in the □?",
           "Yes, {x} is correct.", "{x} is wrong. The answer is {a}."),
    "de": ("Jemand hat <b>{x}</b> geantwortet. Stimmt das?", "Das stimmt", "Falsch, es ist {y}",
           "Bei welcher Aufgabe ist die Antwort <b>{a}</b>?", "Welche Lösung ist falsch?", "Welche Zahl gehört in das □?",
           "Ja, {x} ist richtig.", "{x} ist falsch. Richtig ist {a}."),
    "fr": ("Réponse donnée" + NB + ": <b>{x}</b>. Est-elle juste" + NB + "?", "C’est juste", "Faux, c’est {y}",
           "Quelle question a pour réponse <b>{a}</b>" + NB + "?", "Quelle réponse est fausse" + NB + "?",
           "Quel nombre va dans le □" + NB + "?", "Oui, {x} est juste.", "{x} est faux. La bonne réponse est {a}."),
    "it": ("Risposta data: <b>{x}</b>. È giusta?", "È giusta", "Sbagliata, è {y}",
           "Quale domanda ha come risposta <b>{a}</b>?", "Quale risposta è sbagliata?", "Quale numero va nel □?",
           "Sì, {x} è giusto.", "{x} è sbagliato. La risposta giusta è {a}."),
    "es": ("Respuesta dada: <b>{x}</b>. ¿Es correcta?", "Es correcta", "Incorrecta, es {y}",
           "¿Qué pregunta tiene como respuesta <b>{a}</b>?", "¿Qué respuesta es incorrecta?", "¿Qué número va en el □?",
           "Sí, {x} es correcto.", "{x} es incorrecto. La respuesta correcta es {a}."),
    "pt": ("Resposta dada: <b>{x}</b>. Está correta?", "Está correta", "Errada, é {y}",
           "Qual pergunta tem a resposta <b>{a}</b>?", "Qual resposta está errada?", "Que número vai no □?",
           "Sim, {x} está correto.", "{x} está errado. A resposta correta é {a}."),
    "nl": ("Gegeven antwoord: <b>{x}</b>. Klopt dat?", "Dat klopt", "Fout, het is {y}",
           "Welke opgave heeft het antwoord <b>{a}</b>?", "Welk antwoord is fout?", "Welk getal hoort op de plaats van □?",
           "Ja, {x} klopt.", "{x} is fout. Het goede antwoord is {a}."),
    "pl": ("Podana odpowiedź: <b>{x}</b>. Czy jest poprawna?", "Jest poprawna", "Błędna, wynik to {y}",
           "Które zadanie ma odpowiedź <b>{a}</b>?", "Która odpowiedź jest błędna?", "Jaka liczba pasuje w miejsce □?",
           "Tak, {x} to poprawna odpowiedź.", "{x} to błąd. Poprawna odpowiedź: {a}."),
    "sv": ("Givet svar: <b>{x}</b>. Stämmer det?", "Det stämmer", "Fel, svaret är {y}",
           "Vilken uppgift har svaret <b>{a}</b>?", "Vilket svar är fel?", "Vilket tal ska stå i □?",
           "Ja, {x} stämmer.", "{x} är fel. Rätt svar är {a}."),
    "nb": ("Oppgitt svar: <b>{x}</b>. Stemmer det?", "Det stemmer", "Feil, svaret er {y}",
           "Hvilken oppgave har svaret <b>{a}</b>?", "Hvilket svar er feil?", "Hvilket tall skal stå i □?",
           "Ja, {x} stemmer.", "{x} er feil. Riktig svar er {a}."),
    "da": ("Givet svar: <b>{x}</b>. Passer det?", "Det passer", "Forkert, svaret er {y}",
           "Hvilken opgave har svaret <b>{a}</b>?", "Hvilket svar er forkert?", "Hvilket tal skal stå i □?",
           "Ja, {x} er rigtigt.", "{x} er forkert. Det rigtige svar er {a}."),
    "tr": ("Verilen cevap: <b>{x}</b>. Bu cevap doğru mu?", "Cevap doğru", "Yanlış, doğrusu: {y}",
           "Cevabı <b>{a}</b> olan soru hangisidir?", "Hangi cevap yanlıştır?", "□ yerine hangi sayı gelmelidir?",
           "Evet, verilen cevap doğru: {x}.", "Verilen cevap yanlış. Doğru cevap: {a}."),
    "id": ("Jawaban yang diberikan: <b>{x}</b>. Apakah benar?", "Jawaban benar", "Salah, seharusnya {y}",
           "Soal mana yang jawabannya <b>{a}</b>?", "Jawaban mana yang salah?", "Bilangan berapa yang tepat untuk □?",
           "Ya, {x} benar.", "{x} salah. Jawaban yang benar adalah {a}."),
    "vi": ("Đáp án được đưa ra: <b>{x}</b>. Đáp án này đúng không?", "Đáp án đúng", "Sai, phải là {y}",
           "Câu nào có đáp án là <b>{a}</b>?", "Đáp án nào sai?", "Số nào điền vào □?",
           "Đúng, {x} là đáp án đúng.", "{x} sai. Đáp án đúng là {a}."),
    "th": ("คำตอบที่ให้มา <b>{x}</b> ถูกต้องหรือไม่", "ถูกต้อง", "ผิด คำตอบคือ {y}",
           "ข้อใดมีคำตอบเป็น <b>{a}</b>", "คำตอบข้อใดผิด", "จำนวนใดเติมใน □ ได้",
           "ถูกต้อง คำตอบคือ {x}", "{x} ผิด คำตอบที่ถูกคือ {a}"),
    "ko": ("제시된 답: <b>{x}</b>. 맞는 답인가요?", "맞는 답이에요", "틀렸어요. 답: {y}",
           "답이 <b>{a}</b>인 문제는 무엇인가요?", "틀린 답은 무엇인가요?", "□ 안에 알맞은 수는 무엇인가요?",
           "맞아요. 답: {x}", "틀렸어요. 바른 답: {a}"),
    "zh-CN": ("给出的答案：<b>{x}</b>。这个答案对吗？", "答案正确", "不对，应该是{y}",
              "答案是<b>{a}</b>的是哪一题？", "哪个答案是错的？", "□里应填几？",
              "对，答案是{x}。", "{x}不对，正确答案是{a}。"),
    "zh-TW": ("給出的答案：<b>{x}</b>。這個答案對嗎？", "答案正確", "不對，應該是{y}",
              "答案是<b>{a}</b>的是哪一題？", "哪個答案是錯的？", "□裡應填多少？",
              "對，答案是{x}。", "{x}不對，正確答案是{a}。"),
}


def lang_of(cc):
    lg = CAT[cc]
    if lg in L:
        return lg
    return lg.split("-")[0] if lg.split("-")[0] in L else None


TAG = re.compile(r"<svg.*?</svg>|<[^>]+>", re.S)
DIG = re.compile(r"\d+([.,]\d+)?")


def plain(s):
    return re.sub(r"\s+", " ", TAG.sub(" ", s or "")).strip()


def shape(q):
    return DIG.sub("#", plain(q))[:80]


def ans(it):
    return it["c"][it["a"]]


# ----------------------------------------------------------------- expressions (E4)
G = "[\u00a0\u202f\u2009 .,'’]"
NUM = r"\d{1,3}(?:" + G + r"\d{3})+|\d+"
OP = r"[+\-−×x·:÷]"
EXP = re.compile(r"^(?P<pre>.*?)(?P<a>" + NUM + r")\s*(?P<op>" + OP + r")\s*(?P<b>" + NUM + r")\s*"
                 r"(?:=\s*(?:\?|…|□|☐|_+|\.\.\.|＿+)?)?\s*[?.]?$")


def ival(s):
    return int(re.sub(G, "", s))


def parse(it):
    if re.search(r"<(svg|table|img)", it["q"]):
        return None
    m = EXP.match(plain(it["q"]))
    a = plain(ans(it))
    if not m or not re.fullmatch(NUM, a):
        return None
    x, y, op, r = ival(m.group("a")), ival(m.group("b")), m.group("op"), ival(a)
    f = {"+": x + y, "-": x - y, "−": x - y, "×": x * y, "x": x * y, "·": x * y}.get(op)
    if f is None:
        f = x // y if y and x % y == 0 else None
    if f != r:
        return None
    return dict(x=x, y=y, op=op, r=r, xs=m.group("a"), ys=m.group("b"), rs=a)


def num_style(unit):
    """grouping of big numbers in this unit: (separator, smallest number with it)"""
    txt = json.dumps(unit["sets"], ensure_ascii=False)
    for sep in ("\u00a0", "\u202f", ",", ".", " ", "’", "'"):
        m4 = re.search(r"(?<![\d.,])\d" + re.escape(sep) + r"\d{3}(?![\d])", txt)
        m5 = re.search(r"(?<![\d.,])\d{2}" + re.escape(sep) + r"\d{3}(?![\d])", txt)
        if m4:
            return sep, 1000
        if m5:
            return sep, 10000
    return "", 10 ** 9


def fmt(n, style):
    sep, lo = style
    s = str(abs(n))
    if sep and abs(n) >= lo:
        s = "{:,}".format(abs(n)).replace(",", sep)
    return ("−" if n < 0 else "") + s


# ----------------------------------------------------------------- the new kinds
def short(it, n=70):
    if re.search(r"<(svg|table|img|div|p\b|br|span class=.code)", it["q"]):
        return False
    return len(plain(it["q"])) <= n and re.search(r"\d", plain(it["q"])) and \
        all(len(plain(c)) <= 28 for c in it["c"]) and re.search(r"\d", plain(ans(it)))


def numeric_answer(it):
    return all(len(plain(c)) <= 28 and re.search(r"\d", plain(c)) for c in it["c"])


def e1(it, P, R):
    """answer check: the question as it is, then a given answer"""
    if not numeric_answer(it):
        return None
    wrong = [c for i, c in enumerate(it["c"]) if i != it["a"]]
    right = R.random() < 0.4
    x = ans(it) if right else R.choice(wrong)
    ys = [c for c in it["c"] if c != x]                        # three "wrong – it is …" choices
    ch = [P[1]] + [P[2].format(y=y) for y in ys]
    good = P[1] if right else P[2].format(y=ans(it))
    R.shuffle(ch)
    e = (P[6].format(x=x) if right else P[7].format(x=x, a=ans(it))) + (" " + it["e"] if it.get("e") else "")
    return dict(q=it["q"] + "<br>" + P[0].format(x=x), c=ch, a=ch.index(good), e=e)


def strip_q(q):
    return re.sub(r"\s*=\s*(\?|…|□|☐|_+|\.\.\.|＿+)\s*$", "", q).strip()


def e2(it, pool, P, R):
    """which question has this answer"""
    if not short(it, 60):
        return None
    a = plain(ans(it))
    others = [o for o in pool if o is not it and short(o, 60) and plain(ans(o)) != a
              and plain(o["q"]) != plain(it["q"])]
    seen, pick = {plain(it["q"])}, []
    for o in R.sample(others, len(others)):
        if plain(o["q"]) not in seen and plain(ans(o)) not in {plain(ans(p)) for p in pick}:
            pick.append(o); seen.add(plain(o["q"]))
        if len(pick) == 3:
            break
    if len(pick) < 3:
        return None
    ch = [strip_q(x["q"]) for x in [it] + pick]
    if len({plain(c) for c in ch}) < 4:
        return None
    good = ch[0]
    R.shuffle(ch)
    e = " ".join(strip_q(x["q"]) + " → " + ans(x) + "." for x in [it] + pick)
    return dict(q=P[3].format(a=ans(it)), c=ch, a=ch.index(good), e=e)


def line(it, a):
    q = it["q"]
    m = re.search(r"\s*=\s*(\?|…|□|☐|_+|\.\.\.|＿+)\s*$", q)
    return (q[:m.start()] + " = " + a) if m else (re.sub(r"[\s.?？。:：]+$", "", q) + " → " + a)


def e3(it, pool, P, R):
    """one of four lines (question and answer) is wrong"""
    if not short(it, 40):
        return None
    others = [o for o in pool if o is not it and short(o, 40) and plain(o["q"]) != plain(it["q"])]
    if len(others) < 3:
        return None
    pick = R.sample(others, 3)
    if len({plain(o["q"]) for o in pick}) < 3:
        return None
    wrong = R.choice([c for i, c in enumerate(it["c"]) if i != it["a"]])
    bad = line(it, wrong)
    ch = [bad] + [line(o, ans(o)) for o in pick]
    if len({plain(c) for c in ch}) < 4 or max(len(plain(c)) for c in ch) > 60:
        return None
    R.shuffle(ch)
    e = P[7].format(x=wrong, a=ans(it)) + " " + plain(line(it, ans(it))) + "."
    return dict(q=P[4], c=ch, a=ch.index(bad), e=e)


def e4(it, P, R, style):
    """a missing number in the calculation"""
    p = parse(it)
    if not p or p["r"] < 0:
        return None
    x, y, op, r = p["x"], p["y"], p["op"], p["r"]
    left = R.random() < 0.5
    h = x if left else y
    shown = fmt(y if left else x, style)
    sq = "□"
    expr = (sq + " " + op + " " + shown) if left else (fmt(x, style) + " " + op + " " + sq)
    wr = set()
    for d in (1, -1, 10, -10, 2, -2):
        if h + d > 0:
            wr.add(h + d)
    if op in "+-−":
        wr.add(r + (y if left else x))
    if op in "×x·":
        wr.add(r - (y if left else x))
    wr.discard(h)
    wr = [w for w in wr if w > 0]
    if len(wr) < 3:
        return None
    wr = R.sample(sorted(wr), 3)
    ch = [fmt(h, style)] + [fmt(w, style) for w in wr]
    if len(set(ch)) < 4:
        return None
    good = ch[0]
    R.shuffle(ch)
    full = fmt(x, style) + " " + op + " " + fmt(y, style) + " = " + fmt(r, style)
    return dict(q=expr + " = " + fmt(r, style) + "<br>" + P[5], c=ch, a=ch.index(good), e=full + ".")


# ----------------------------------------------------------------- one unit
def enrich_set(items, P, R, style, k):
    """replace k questions of the most common kind with new kinds (E4, E1, E2, E3 in turn)"""
    cnt = collections.Counter(shape(it["q"]) for it in items)
    order = sorted(range(len(items)), key=lambda i: (-cnt[shape(items[i]["q"])], R.random()))
    kinds = ["e4", "e1", "e2", "e1", "e3", "e2", "e4", "e1", "e2", "e3", "e1", "e4"]
    done, new = 0, list(items)
    used = set()
    ki = 0
    for i in order:
        if done >= k:
            break
        if cnt[shape(items[i]["q"])] <= 2:
            continue
        it = items[i]
        made = None
        for t in range(len(kinds)):
            kind = kinds[(ki + t) % len(kinds)]
            if kind == "e1":
                made = e1(it, P, R)
            elif kind == "e2":
                made = e2(it, items, P, R)
            elif kind == "e3":
                made = e3(it, items, P, R)
            else:
                made = e4(it, P, R, style)
            if made and MB.item_ok(made) and plain(made["q"]) not in used:
                ki = (ki + t + 1) % len(kinds)
                break
            made = None
        if made:
            used.add(plain(made["q"]))
            new[i] = made
            done += 1
    return new, done


def is_new(it, P):
    return P[0].split("<b>")[0][:14] in it["q"] or it["q"].startswith(P[3].split("<b>")[0]) or it["q"] in (P[4],) or P[5] in it["q"]


def more_from_base(sets, P, R, style):
    """units whose generator gives the same questions every time: the extra questions are the same problems
    asked another way (answer check, missing number, which one has this answer, which is wrong)"""
    out = []
    for s in sets:
        items, got, used = s["items"], [], set()
        for rnd in range(2):
            for it in R.sample(items, len(items)):
                if len(got) >= 20:
                    break
                for kind in R.sample(["e1", "e2", "e3", "e4"], 4):
                    made = (e1(it, P, R) if kind == "e1" else e2(it, items, P, R) if kind == "e2"
                            else e3(it, items, P, R) if kind == "e3" else e4(it, P, R, style))
                    if made and MB.item_ok(made) and MB.ikey(made) not in used:
                        used.add(MB.ikey(made)); got.append(made)
                        break
        out.append(got)
    return out


def add_more_from_base(path):
    rel = os.path.relpath(path, os.path.join(ROOT, "content")).replace(os.sep, "/")
    P = L.get(lang_of(rel.split("/")[0]) or "")
    if not P:
        return 0
    u = json.load(open(path, encoding="utf-8"))
    if u.get("more") or len(u.get("sets") or []) != 5:
        return 0
    R = random.Random("more|" + rel)
    ex = more_from_base(u["sets"], P, R, num_style(u))
    n = sum(len(e) for e in ex)
    if n < 25:
        return 0
    MB.put_more(path, MB.pack(ex))
    return n


def enrich_file(path, dry=False):
    rel = os.path.relpath(path, os.path.join(ROOT, "content")).replace(os.sep, "/")
    cc = rel.split("/")[0]
    P = L.get(lang_of(cc) or "")
    if not P:
        return None
    u = json.load(open(path, encoding="utf-8"))
    sets = u.get("sets") or []
    if len(sets) != 5 or sum(len(s["items"]) for s in sets) != 100:
        return None
    items = [it for s in sets for it in s["items"]]
    if any(is_new(it, P) for it in items):
        return "done"                                     # already enriched
    if len({shape(it["q"]) for it in items}) >= LIMIT:
        return None
    R = random.Random("enrich|" + rel)
    style = num_style(u)
    total = 0
    for s in sets:
        s["items"], n = enrich_set(s["items"], P, R, style, 6)
        total += n
    more = u.get("more")
    ex = MB.unpack(more) if more else None
    if ex and any(is_new(it, P) for s in ex for it in s):
        ex = None                                         # made from the questions already (more_from_base)
    if ex:
        for i, s in enumerate(ex):
            ex[i], n = enrich_set(s, P, R, style, min(12, len(s) // 4))
        u["more"] = MB.pack(ex)
    after = len({shape(it["q"]) for s in sets for it in s["items"]})
    if dry:
        return (total, after)
    txt = open(path, encoding="utf-8").read()
    blob = json.dumps(u, ensure_ascii=False, indent=1)
    end = "\n" if txt.endswith("\n") else ""
    open(path, "w", encoding="utf-8").write(blob + end)
    return (total, after)


CAT = {}
# 5–7 year olds: the new kinds ask to read too much
YOUNG = re.compile(r"^(kindergarten|foundation|grade-r|preescolar|tk|okul-oncesi|groep-1-2|forskoleklass|0-klasse|cp|p1|"
                   r"(grade|year|primary|prathom|lop|kelas|klasse|klasa|arskurs|trinn|classe|ano|primaria|grado|sinif)-1|"
                   r"1-(sinif|trinn|klasse|ano|primaria|grado)|classe-prima)$")


def main():
    a = sys.argv[1:]
    only = None
    if "--only" in a:
        i = a.index("--only"); only = a[i + 1]
    dry = "--dry" in a
    for c in json.load(open(os.path.join(ROOT, "content", "catalog.json"), encoding="utf-8"))["countries"]:
        CAT[c["code"]] = c["lang"]
    stat = collections.Counter()
    for p in sorted(glob.glob(os.path.join(ROOT, "content", "*", "*", "*", "*.json"))):
        rel = os.path.relpath(p, os.path.join(ROOT, "content"))
        parts = rel.split(os.sep)
        if parts[1] not in MATH or parts[0] == "jp" or (only and not re.search(only, rel)) or YOUNG.match(parts[2]):
            continue
        if not dry and not YOUNG.match(parts[2]):
            stat["more_from_base"] += 1 if add_more_from_base(p) else 0
        r = enrich_file(p, dry)
        if r is None:
            continue
        if r == "done":
            stat["already"] += 1
            continue
        stat["units"] += 1
        stat["questions"] += r[0]
        if r[1] < LIMIT:
            stat["still_low"] += 1
        if dry and stat["units"] <= 40:
            print(rel, r)
    print(dict(stat))


if __name__ == "__main__":
    main()
