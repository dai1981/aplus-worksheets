"""送りがなのページ（①書き方 ②正しいのは ③まちがい ④読み ⑤まとめ）。語を 30 にして 作り直す。
新しい語: よみ=漢字|送りがな=まちがい1,まちがい2（許容の 送りがなが ある 語は 使わない）"""
import random, re
from engine import plain, place

PAGES = {
    "4nen/okuri-01": """
つめたい=冷|たい=冷めたい,冷い
あたたかい=温|かい=温たかい,温あたたかい
あかるい=明|るい=明かるい,明い
かなしい=悲|しい=悲なしい,悲い
おもい=重|い=重もい,重おもい
かるい=軽|い=軽るい,軽かるい
つづける=続|ける=続づける,続る
きめる=決|める=決きめる,決る
なげる=投|げる=投なげる,投る
たすける=助|ける=助すける,助る
しらべる=調|べる=調らべる,調る
おぼえる=覚|える=覚ぼえる,覚おぼえる
しずか=静|か=静ずか,静しずか
よろこぶ=喜|ぶ=喜こぶ,喜ろこぶ
""",
    "6nen/okuri-01": """
あらためる=改|める=改ためる,改る
たしかめる=確|かめる=確める,確しかめる
こころよい=快|い=快よい,快ころよい
けわしい=険|しい=険い,険わしい
きびしい=厳|しい=厳い,厳びしい
あやまる=誤|る=誤まる,誤やまる
しりぞく=退|く=退ぞく,退りぞく
いとなむ=営|む=営なむ,営となむ
そなえる=備|える=備なえる,備る
あずける=預|ける=預ずける,預あずける
とうとい=尊|い=尊とい,尊うとい
いちじるしい=著|しい=著い,著るしい
はげしい=激|しい=激い,激げしい
ちぢむ=縮|む=縮ぢむ,縮ちぢむ
おさない=幼|い=幼ない,幼さない
うたがう=疑|う=疑がう,疑たがう
うつる=映|る=映つる,映うつる
になう=担|う=担なう,担る
やさしい=優|しい=優い,優さしい
むずかしい=難|しい=難かしい,難ずかしい
""",
}


def entries_from(sets):
    E = []
    for it in sets[0]["items"]:
        y = re.search("「(.*?)」", plain(it["q"])).group(1)
        ans = it["c"][it["a"]]
        ok = re.search("「(.*?)」", plain(it["e"])).group(1)
        k = ans[:len(ans) - len(ok)]
        wr = [x for x in it["c"] if x != ans and x.startswith(k)]
        if all(e[0] != y for e in E):
            E.append([y, ans, ok, wr])
        else:
            for e in E:
                if e[0] == y:
                    e[3] = sorted(set(e[3]) | set(wr))
    return E


def build(page, sets, data, seed):
    rnd = random.Random(seed)
    E = entries_from(sets)
    for line in data.strip().splitlines():
        y, kk, wr = line.split("=")
        k, ok = kk.split("|")
        E.append([y, k + ok, ok, wr.split(",")])
    assert len(E) == 30, (page, len(E))
    assert len({e[0] for e in E}) == 30 and len({e[1] for e in E}) == 30
    corr = {e[1] for e in E}
    for e in E:
        assert len(e[3]) >= 2 and not (set(e[3]) & corr), e
    it = [st["items"][0] for st in sets]
    pre0, suf0 = it[0]["q"][:it[0]["q"].index("「")], it[0]["q"][it[0]["q"].index("」") + 1:]
    e0 = it[0]["e"].replace("「%s」" % re.search("「(.*?)」", plain(it[0]["e"])).group(1), "「{O}」")
    q1, q2 = it[1]["q"], it[2]["q"]
    w1 = plain(it[1]["c"][it[1]["a"]])
    e1 = it[1]["e"]
    i1 = e1.index(w1)
    e1 = e1[:i1] + "{W}（{Y}）" + e1[e1.index("）", i1) + 1:]
    e2 = it[2]["e"].replace("「%s」" % re.search("「(.*?)」", plain(it[2]["e"])).group(1), "「{W}」")
    suf3 = it[3]["q"][it[3]["q"].index("」") + 1:]
    e3 = "{W} … {Y}"
    allw = [(i, w) for i, e in enumerate(E) for w in e[3]]

    def other_wrong(i, n):
        c = [w for j, w in allw if j != i]
        rnd.shuffle(c)
        out = []
        for w in c:
            if w not in out:
                out.append(w)
        return out[:n]

    def other_corr(i):
        c = [E[j][1] for j in range(30) if j != i]
        rnd.shuffle(c)
        return c[:3]

    def mk(q, ans, wr, e):
        c, k = place(rnd, ans, wr)
        return {"q": q, "c": c, "a": k, "e": e}

    def s0(i):
        y, w, ok, wr = E[i]
        own = wr[:]
        rnd.shuffle(own)
        return mk(pre0 + "「" + y + "」" + suf0, w, own[:2] + other_wrong(i, 1), e0.replace("{O}", ok))

    def s1(i):
        y, w, ok, wr = E[i]
        return mk(q1, w, other_wrong(i, 3), e1.replace("{W}", w).replace("{Y}", y))

    def s2(i):
        y, w, ok, wr = E[i]
        return mk(q2, rnd.choice(wr), other_corr(i), e2.replace("{W}", w))

    def s3(i):
        y, w, ok, wr = E[i]
        ys = [E[j][0] for j in range(30) if j != i]
        rnd.shuffle(ys)
        return mk("「" + w + "」" + suf3, y, ys[:3], e3.replace("{W}", w).replace("{Y}", y))

    idx = list(range(30))
    rnd.shuffle(idx)
    S = [[s0(i) for i in idx[:20]], [s1(i) for i in idx[10:30]],
         [s2(i) for i in idx[5:25]], [s3(i) for i in idx[:10] + idx[20:30]],
         [s0(i) for i in idx[20:30]] + [s1(i) for i in idx[:10]]]
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets
