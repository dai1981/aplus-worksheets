"""敬語のページ（①尊敬語 ②謙譲語 ③尊敬語を 見分ける ④謙譲語を 見分ける ⑤まとめ）。
動詞 → 尊敬語・謙譲語の 表から作る。③④は 尊敬語・謙譲語を それぞれ 20 以上 使う。"""
import random, re
from engine import R, plain, place

# (動詞, 尊敬語, 謙譲語)  - は なし。同じ形が いくつかの 動詞に 使われる ことも ある
K5 = """
いる|いらっしゃる|おる
{行|い}く|いらっしゃる|まいる
{来|く}る|いらっしゃる|まいる
する|なさる|いたす
{言|い}う|おっしゃる|{申|もう}す
{食|た}べる|めしあがる|いただく
{飲|の}む|めしあがる|いただく
{見|み}る|ごらんになる|{拝見|はいけん}する
{聞|き}く|お{聞|き}きになる|うかがう
くれる|くださる|-
あげる|-|さしあげる
もらう|-|いただく
{待|ま}つ|お{待|ま}ちになる|お{待|ま}ちする
{知|し}る|ご{存|ぞん}じだ|{存|ぞん}じる
{会|あ}う|お{会|あ}いになる|お{目|め}にかかる
{書|か}く|お{書|か}きになる|お{書|か}きする
{読|よ}む|お{読|よ}みになる|お{読|よ}みする
{話|はな}す|お{話|はな}しになる|お{話|はな}しする
{送|おく}る|お{送|おく}りになる|お{送|おく}りする
{帰|かえ}る|お{帰|かえ}りになる|-
{持|も}つ|お{持|も}ちになる|お{持|も}ちする
{届|とど}ける|お{届|とど}けになる|お{届|とど}けする
{教|おし}える|お{教|おし}えになる|お{教|おし}えする
{着|き}る|おめしになる|-
{寝|ね}る|お{休|やす}みになる|-
{借|か}りる|お{借|か}りになる|お{借|か}りする
{呼|よ}ぶ|お{呼|よ}びになる|お{呼|よ}びする
{見|み}せる|お{見|み}せになる|お{見|み}せする
"""

K8 = """
いる|いらっしゃる|おる
{行|い}く|いらっしゃる|まいる
{来|く}る|いらっしゃる|まいる
する|なさる|いたす
言う|おっしゃる|申し上げる
食べる|めしあがる|いただく
もらう|-|いただく
くれる|くださる|-
あげる|-|さしあげる
出かける|お出かけになる|-
たずねる|お訪ねになる|うかがう
会う|お会いになる|お目にかかる
帰る|お帰りになる|-
思う|お思いになる|存じる
知る|ご存じだ|存じ上げる
見る|ごらんになる|拝見する
寝る|おやすみになる|-
着る|おめしになる|-
見せる|お見せになる|お目にかける
借りる|お借りになる|拝借する
読む|お読みになる|拝読する
引き受ける|お引き受けになる|うけたまわる
待つ|お待ちになる|お待ちする
送る|お送りになる|お送りする
届ける|お届けになる|お届けする
案内する|ご案内になる|ご案内する
説明する|ご説明になる|ご説明する
伝える|お伝えになる|お伝えする
持つ|お持ちになる|お持ちする
"""

# 意味が近くて まぎらわしい 動詞（たがいの 形を 誤答に しない）
NEAR = [{"行く", "来る", "たずねる", "出かける"}, {"思う", "知る"}, {"食べる", "飲む"}]

PAGES = {
    "5nen/keigo-01": dict(table=K5, ruby=True, sk="そんけいご", kj="けんじょうご"),
    "chu2/keigo-02": dict(table=K8, ruby=False, sk="尊敬語", kj="謙譲語"),
}


def build(page, sets, d, seed):
    rnd = random.Random(seed)
    rb = d["ruby"]
    rows = []
    for line in d["table"].strip().splitlines():
        v, s, k = re.split(r"\|(?![^{]*\})", line)
        rows.append((R(v, rb), None if s == "-" else R(s, rb), None if k == "-" else R(k, rb)))
    pv = {plain(v): v for v, s, k in rows}
    # 形 → 動詞
    forms = {}
    for v, s, k in rows:
        for t, f in ((0, s), (1, k)):
            if f:
                forms.setdefault((t, plain(f)), [f, []])[1].append(v)
    S_forms = [f for (t, _), f in forms.items() if t == 0]
    K_forms = [f for (t, _), f in forms.items() if t == 1]
    assert len(S_forms) >= 20 and len(K_forms) >= 20, (page, len(S_forms), len(K_forms))

    def near(v):
        p = plain(v)
        out = {p}
        for g in NEAR:
            if p in g:
                out |= g
        return out

    sk, kj = d["sk"], d["kj"]
    qv = ["「{V}」の %s は？" % sk if False else "「{V}」の " + sk + "は？", "「{V}」の " + kj + "は？"]
    qf = ["つぎのうち " + sk + "は どれ？", "つぎのうち " + kj + "は どれ？"]

    def ev(v, f):
        return plain(v) if not rb else v
    allf = [(0, f) for f in S_forms] + [(1, f) for f in K_forms]

    def verb_item(v, t):
        ans = rows_by[plain(v)][t]
        bad = set()
        for n in near(v):
            if n in rows_by:
                for x in rows_by[n]:
                    if x:
                        bad.add(plain(x))
        # 正しい 形（同じ 種類で その動詞に 合う もの）は 誤答に しない
        cand = [f for tt, (f, vs) in allf if plain(f) != plain(ans)
                and not (tt == t and any(plain(x) in near(v) for x in vs))]
        # まず 同じ 動詞の もう一方の 形、つぎに ほかの 形
        other = rows_by[plain(v)][1 - t]
        wr = []
        if other and plain(other) != plain(ans):
            wr.append(other)
        rnd.shuffle(cand)
        for f in cand:
            if plain(f) not in {plain(x) for x in wr + [ans]}:
                wr.append(f)
        c, k = place(rnd, ans, wr)
        return {"q": qv[t].replace("{V}", v), "c": c, "a": k, "e": v + " → " + ans}

    def form_item(t, f, vs):
        pool = [g for g, _ in (forms[(1 - t, p)] for (tt, p) in forms if tt == 1 - t)]
        pool = [g for g in pool if plain(g) != plain(f)]
        rnd.shuffle(pool)
        c, k = place(rnd, f, pool)
        if t == 0:
            e = f + " は" + "".join("「%s」" % v for v in vs) + "の " + sk + "。"
        else:
            e = "・".join(vs) + " → " + f
        return {"q": qf[t], "c": c, "a": k, "e": e}

    rows_by = {plain(v): (s, k) for v, s, k in rows}
    vs_s = [v for v, s, k in rows if s]
    vs_k = [v for v, s, k in rows if k]
    rnd.shuffle(vs_s)
    rnd.shuffle(vs_k)
    fs = list(forms.items())
    sf = [(f, vs) for (t, _), (f, vs) in fs if t == 0]
    kf = [(f, vs) for (t, _), (f, vs) in fs if t == 1]
    rnd.shuffle(sf)
    rnd.shuffle(kf)
    S = [[], [], [], [], []]
    S[0] = [verb_item(v, 0) for v in vs_s[:20]]
    S[1] = [verb_item(v, 1) for v in vs_k[:20]]
    S[2] = [form_item(0, f, vs) for f, vs in sf[:20]]
    S[3] = [form_item(1, f, vs) for f, vs in kf[:20]]
    rest = [verb_item(v, 0) for v in vs_s[20:]] + [verb_item(v, 1) for v in vs_k[20:]] \
        + [form_item(0, f, vs) for f, vs in sf[20:]] + [form_item(1, f, vs) for f, vs in kf[20:]]
    # 足りない分は ①〜④から（同じ問題は 入れない）
    extra = [verb_item(v, 0) for v in vs_s[:20]] + [verb_item(v, 1) for v in vs_k[:20]]
    rnd.shuffle(extra)
    seen = set()
    for it in rest + extra:
        key = plain(it["q"]) + "|" + plain(it["c"][it["a"]])
        if key not in seen and len(S[4]) < 20:
            seen.add(key)
            S[4].append(it)
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets
