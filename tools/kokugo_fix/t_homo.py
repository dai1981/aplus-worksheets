"""同音異義語・同訓異字のページ（①□に入る漢字 ②意味 ③意味から ④同じ読み ⑤まとめ）。語を ふやして 作り直す。
新しい語: よみ|語|使い方（語を ふくむ）|意味"""
import random, re
from engine import plain, place, auto, R

PAGES = {
    "chu1/douon-01": dict(ruby=False, new="""
かいとう|回答|アンケートに回答する|質問や 求めに 答える こと
かいとう|解答|試験の解答|問題を といた 答え
しんろ|進路|卒業後の進路|これから すすんで いく 道
しんろ|針路|船の針路|船や 飛行機の すすむ 方向
ついきゅう|追求|利益を追求する|どこまでも 追い求める
ついきゅう|追究|真理を追究する|深く 調べて 明らかに する
ついきゅう|追及|責任を追及する|どこまでも 問いつめる
かんしょう|鑑賞|音楽を鑑賞する|芸術作品を 味わう
かんしょう|観賞|金魚を観賞する|見て 楽しむ
かんしょう|干渉|他人に干渉する|他人の ことに 口を 出す
いじょう|以上|百人以上|それより 多い こと
いじょう|異常|異常な暑さ|ふつうと ちがう こと
"""),
    "6nen/doukun-01": dict(ruby=True, new="""
のぼる|{上|のぼ}る|{船|ふね}が{川|かわ}を{上|のぼ}る|{川|かわ}の {上流|じょうりゅう}の ほうへ すすむ
のぼる|{登|のぼ}る|{山|やま}に{登|のぼ}る|{高|たか}い ところへ {足|あし}で のぼる
のぼる|{昇|のぼ}る|{日|ひ}が{昇|のぼ}る|{空|そら}{高|たか}く あがる
うつす|{写|うつ}す|ノートに{写|うつ}す|{見|み}た とおりに {書|か}きとる
うつす|{映|うつ}す|{鏡|かがみ}に{映|うつ}す|{鏡|かがみ}などに すがたを {見|み}せる
うつす|{移|うつ}す|{机|つくえ}を{移|うつ}す|ほかの {場所|ばしょ}へ {動|うご}かす
そなえる|{備|そな}える|{地震|じしん}に{備|そな}える|{前|まえ}もって {用意|ようい}する
そなえる|{供|そな}える|{花|はな}を{供|そな}える|{神|かみ}や {仏|ほとけ}に ささげる
はやい|{早|はや}い|{朝|あさ}が{早|はや}い|{時刻|じこく}が {前|まえ}で ある
はやい|{速|はや}い|{流|なが}れが{速|はや}い|{動|うご}きが すばやい
"""),
}


def entries_from(sets):
    E = []
    for it in sets[0]["items"]:
        y = re.search("〈(.*?)〉", it["q"]).group(1)
        w = it["c"][it["a"]]
        m = re.match(r"(.*?) … (.*)（.*）$", it["e"], re.S)
        if all(plain(e[1]) != plain(w) for e in E):
            E.append([y, w, m.group(1), m.group(2)])
    return E


def build(page, sets, d, seed):
    rnd = random.Random(seed)
    rb = d["ruby"]
    E = entries_from(sets)
    for line in d["new"].strip().splitlines():
        y, w, use, mean = line.split("|") if not rb else re.split(r"\|(?![^{]*\})", line)
        E.append([y, auto(w, rb), auto(use, rb), auto(mean, rb)])
    N = len(E)
    assert N >= 28, (page, N)
    assert len({plain(e[1]) for e in E}) == N and len({plain(e[3]) for e in E}) == N
    it = [st["items"][0] for st in sets]
    y0 = re.search("〈(.*?)〉", it[0]["q"]).group(1)
    q0 = it[0]["q"]
    q0 = "「{B}」" + q0[q0.index("」") + 1:].replace("〈%s〉" % y0, "〈{Y}〉")
    q1 = "「{W}」" + it[1]["q"][it[1]["q"].index("」") + 1:]
    q2 = "「{M}」" + it[2]["q"][it[2]["q"].index("」") + 1:]
    q3 = "「{W}」" + it[3]["q"][it[3]["q"].index("」") + 1:]
    y3 = re.search("「(.*?)」", it[3]["e"]).group(1)
    e3 = it[3]["e"].replace("「%s」" % y3, "「{Y}」")
    grp = {}
    for i, e in enumerate(E):
        grp.setdefault(e[0], []).append(i)

    def mk(q, ans, wr, e):
        c, k = place(rnd, ans, wr)
        return {"q": q, "c": c, "a": k, "e": e}

    def pick(cands, n, ans):
        out = []
        cands = cands[:]
        rnd.shuffle(cands)
        for x in cands:
            if plain(x) != plain(ans) and plain(x) not in {plain(o) for o in out}:
                out.append(x)
        return out[:n]

    def s0(i):
        y, w, use, mean = E[i]
        same = [E[j][1] for j in grp[y] if j != i]
        oth = [E[j][1] for j in range(N) if E[j][0] != y]
        wr = pick(same, 2, w)
        wr += pick(oth, 3 - len(wr), w)
        blank = use.replace(w, "〈%s〉" % y)
        assert blank != use, (page, use)
        return mk(q0.replace("{B}", blank).replace("{Y}", y), w, wr, use + " … " + mean + "（" + w + "）")

    def s1(i):
        y, w, use, mean = E[i]
        return mk(q1.replace("{W}", w), mean, pick([E[j][3] for j in range(N) if j != i], 3, mean), use + " … " + mean)

    def s2(i):
        y, w, use, mean = E[i]
        same = [E[j][1] for j in grp[y] if j != i]
        wr = pick(same, 2, w)
        wr += pick([E[j][1] for j in range(N) if E[j][0] != y], 3 - len(wr), w)
        return mk(q2.replace("{M}", mean), w, wr, w + " … " + use)

    def s3(i, j):
        y = E[i][0]
        oth = [plain(E[k][1]) for k in range(N) if E[k][0] != y]
        return mk(q3.replace("{W}", plain(E[i][1])), plain(E[j][1]), pick(oth, 3, plain(E[j][1])), e3.replace("{Y}", y))

    idx = list(range(N))
    rnd.shuffle(idx)
    pairs = [(i, j) for g in grp.values() for i in g for j in g if i != j]
    rnd.shuffle(pairs)
    A = idx[:20]
    B = idx[N - 20:]
    C = idx[4:24]
    S = [[s0(i) for i in A], [s1(i) for i in B], [s2(i) for i in C], [s3(i, j) for i, j in pairs[:20]], []]
    rest = [s0(i) for i in idx[20:]] + [s1(i) for i in idx[:N - 20]] + [s2(i) for i in idx[:4] + idx[24:]] \
        + [s3(i, j) for i, j in pairs[20:]]
    rnd.shuffle(rest)
    seen = set()
    for x in rest:
        key = plain(x["q"]) + "|" + plain(x["c"][x["a"]])
        if key not in seen and len(S[4]) < 20:
            seen.add(key)
            S[4].append(x)
    assert len(S[4]) == 20
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets
