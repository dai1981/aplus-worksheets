"""助動詞のページ（①はたらきを答える ②助動詞を見つける ③はたらきから えらぶ ④手がかりから えらぶ ⑤まとめ）。
はたらき 1 つに 例文を 3 つ（元の 1 つ＋新しい 2 つ）。例文には その助動詞だけを 使う"""
import random, re
from engine import plain, place

NEW = """
犬に 追いかけられる。|られる|受け身
ぼくは 先生に 呼ばれる。|れる|受け身
故郷の ことが しのばれる。|れる|自発
将来が 案じられる。|られる|自発
弟に 荷物を 運ばせる。|せる|使役
子どもに 野菜を 食べさせる。|させる|使役
その 話は 知らない。|ない|打ち消し
今日は 雨が 降らない。|ない|打ち消し
午後には 雨も やもう。|う|推量
もうすぐ 夜も 明けよう。|よう|推量
明日から 早く 起きよう。|よう|意志
わたしが 手紙を 書こう。|う|意志
さっき 駅に 着いた。|た|過去
昨夜 星を 見た。|た|過去
あの 店は 安いそうだ。|そうだ|伝聞
兄は 来月 帰るそうだ。|そうだ|伝聞
その 声は 鈴のようだ。|ようだ|比況
彼の 手は 氷のようだ。|ようだ|比況
外は 寒いらしい。|らしい|推定
どうやら 彼は 留守らしい。|らしい|推定
明日は 日曜日だ。|だ|断定
この 花は バラだ。|だ|断定
毎朝 牛乳を 飲みます。|ます|丁寧
駅まで 歩きます。|ます|丁寧
海に 行きたい。|たい|希望
新しい 本を 読みたい。|たい|希望
もう うそは つくまい。|まい|打ち消しの意志
同じ 失敗は くり返すまい。|まい|打ち消しの意志
この きのこは 食べられる。|られる|可能
この 問題なら すぐ 答えられる。|られる|可能
先生が 新聞を 読まれる。|れる|尊敬
お客様が 席に 着かれる。|れる|尊敬
この ケーキは おいしそうだ。|そうだ|様態
荷物が 落ちそうだ。|そうだ|様態
"""

PAGES = {"chu3/jodoushi-01": NEW}


def build(page, sets, new, seed):
    rnd = random.Random(seed)
    # 元の 例文
    desc, E = {}, []
    for it in sets[0]["items"]:
        q = it["q"]
        s = re.search("「(.*?)」の「", q).group(1)
        aux = re.search("」の「(.*?)」", q).group(1)
        fn = it["c"][it["a"]]
        desc[fn] = re.search("。(.*)$", it["e"]).group(1)
        if all(e[0] != s for e in E):
            E.append((s, aux, fn))
    for line in new.strip().splitlines():
        s, aux, fn = line.split("|")
        assert fn in desc, fn
        assert s not in [e[0] for e in E]
        E.append((s, aux, fn))
    fns = sorted(desc)
    auxs = sorted({e[1] for e in E})
    N = len(E)
    assert N == 51, N
    it = [st["items"][0] for st in sets]
    t0 = re.sub("「.*?」の「.*?」", "「{S}」の「{A}」", it[0]["q"])
    t1 = re.sub("「.*?」", "「{S}」", it[1]["q"], count=1)
    t2 = it[2]["q"][it[2]["q"].index("が"):]
    t3 = it[3]["q"][it[3]["q"].rindex("」") + 1:]

    def mk(q, ans, wr, e):
        c, k = place(rnd, ans, wr)
        return {"q": q, "c": c, "a": k, "e": e}

    def s0(i):
        s, a, f = E[i]
        wr = [x for x in fns if x != f]
        rnd.shuffle(wr)
        return mk(t0.replace("{S}", s).replace("{A}", a), f, wr, "この「%s」は %s。%s" % (a, f, desc[f]))

    def s1(i):
        s, a, f = E[i]
        wr = [x for x in auxs if x != a and x not in s.replace(" ", "")]
        rnd.shuffle(wr)
        return mk(t1.replace("{S}", s), a, wr, "「%s」が %s。%s" % (a, f, desc[f]))

    def others(f):
        o = [e[0] for e in E if e[2] != f]
        rnd.shuffle(o)
        return o[:3]

    def s2(i):
        s, a, f = E[i]
        return mk(f + t2, s, others(f), "「%s」の「%s」が %s。" % (s, a, f))

    def s3(i):
        s, a, f = E[i]
        return mk("「%s」" % desc[f] + t3, s, others(f), "「%s」の「%s」… %s（%s）" % (s, a, desc[f], f))

    idx = list(range(N))
    rnd.shuffle(idx)
    S = [[s0(i) for i in idx[0:20]], [s1(i) for i in idx[20:40]], [s2(i) for i in idx[31:51]],
         [s3(i) for i in idx[11:31]], [s0(i) for i in idx[40:51]] + [s1(i) for i in idx[0:9]]]
    for k in range(5):
        rnd.shuffle(S[k])
        sets[k]["items"] = S[k]
    return sets
