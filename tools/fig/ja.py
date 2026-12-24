"""Figure quiz and free play for 英語漬け.com (eigo-duke.com, static pages; the files are uploaded by hand, not by this repository).
Makes /common/js/fig.js (small: list of pages, tabs) and /common/js/fig-main.js (words, css, fig.js, fig-lab.js of apu2) into the folder given.
The page itself is not changed: common.js loads fig.js, fig.js waits for the 10-question box (.sn-quiz.sn-mix, made by sansu-quiz.js) and puts the tabs around it.
python3 tools/fig/ja.py OUT_FOLDER"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(H, "../../site/worksheets/assets"); VER = "20261224a"
sys.path.insert(0, H); import units, ruby_ja as RJ
G = {"__file__": os.path.join(H, "build.py"), "__name__": "x"}; exec(open(os.path.join(H, "build.py"), encoding="utf-8").read().split("os.makedirs(OUT")[0], G)
P = {k: v[0] for k, v in units.P.items()}
# page: (question types, free play, its modes or None = all, first mode)
PAGES = {
 "sansu/2nen/hako": (["net:yn", "net:opp", "net:yn"], "net", ["box"]),
 "sansu/3nen/en-kyu": (["circle:diam", "circle:rad", "circle:diam"], "", None),
 "sansu/3nen/sankakukei": (["sides:iso", "sides:eq", "sides:iso"], "", None),
 "sansu/4nen/kaku": (P["AM"], "angle", None),
 "sansu/4nen/menseki": (P["A3"] + ["rect:both", "rect:most"], "rect4", None),
 "sansu/4nen/chokuhoutai": (["net:yn", "net:opp", "net:yn"], "net", ["box"]),
 "sansu/5nen/gousei": (["tsum:two", "tsum:right", "tsum:two"], "", None),
 "sansu/5nen/zukei-kaku": (P["TS"], "para", ["tri"]),
 "sansu/5nen/menseki": (P["TP"], "poly", None),
 "sansu/5nen/seitakakukei-en": (["circle:diam", "roll", "circle:circ"], "circle", ["roll"]),
 "sansu/5nen/taiseki": (["vol:box", "vol:side", "vol:cube"], "vol", ["box"]),
 "sansu/6nen/en-menseki": (["circle:area", "circle:times", "circle:diam"], "circle", ["cut", "size"]),
 "sansu/6nen/kakuchu-taiseki": (["vol:pri", "vol:cyl", "vol:side"], "vol", ["pri", "cyl", "box"]),
 "sansu/6nen/kakudai-shukuzu": (["sim:scale", "sim:scale", "sim:scale"], "sim", ["scale"]),
 "sansu/6nen/taishou": (P["SY"], "sym", None),
 "sugaku/chu1/gurafu": (["coord:pt", "coord:sym", "coord:slope"], "coord", ["pt"]),
 "sugaku/chu1/heimen-zukei": (P["MV"] + ["circle:circ"], "move", ["trans", "refl", "rot"]),
 "sugaku/chu1/kuukan-zukei": (["vol:cone", "net:opp", "vol:cyl"], "vol", ["cone", "cyl", "pri"]),
 "sugaku/chu2/ichiji-graph": (["coord:slope", "coord:pt", "coord:slope"], "coord", ["line"]),
 "sugaku/chu2/heikou-to-kaku": (["pairs:vert", "para:corr", "para:alt"], "para", None),
 "sugaku/chu2/takakukei-no-kaku": (P["TS"], "para", ["tri"]),
 "sugaku/chu2/sankakukei-no-goudou": (["tsum:two", "tsum:right", "tsum:two"], "move", ["trans", "rot", "refl"]),
 "sugaku/chu2/nitouhen-sankakukei": (["tsum:iso", "sides:iso", "tsum:iso", "sides:eq"], "para", ["tri"]),
 "sugaku/chu2/heikou-shihenkei": (["quad:para", "quad:rhom", "quad:rect"], "", None),
 "sugaku/chu3/souji": (["sim:scale", "sim:par", "sim:area"], "sim", None),
 "sugaku/chu3/heikousen-to-senbun-hi": (["sim:par", "sim:mid", "sim:par"], "sim", ["par"]),
 "sugaku/chu3/souji-to-menseki-taiseki": (["sim:area", "sim:scale", "sim:area"], "sim", ["scale"]),
 "sugaku/chu3/enshuukaku": (["insc:insc", "insc:dia", "insc:quad", "insc:cen"], "insc", None),
 "sugaku/chu3/sanheihou-no-teiri": (["pyth:sq", "pyth:leg", "pyth:sq"], "pyth", None),
 "sugaku/chu3/sanheihou-no-riyou": (["pyth:dist", "pyth:leg", "pyth:dist"], "pyth", ["ang", "sq", "proof"]),
}
FLAG = {"handle", "face", "rl", "dl", "halfC", "jp", "hun", "pi", "tm", "rS", "dS", "un", "su", "cu"}
MORE = """対称 たいしょう|軸 じく|面積 めんせき|体積 たいせき|底面積 ていめんせき|底面 ていめん|底辺 ていへん|上底 じょうてい|下底 かてい|高さ たかさ:たか|円柱 えんちゅう|三角柱 さんかくちゅう|直径 ちょっけい|結果 けっか|決まり きまり:き|一回 いっかい|矢印 やじるし|車輪 しゃりん|旗 はた|組み立て くみたて:く,た|頭 あたま|本当 ほんとう|折る おる:お|折っ おっ:お|折り おり:お|正解 せいかい|鋭角 えいかく|鈍角 どんかく|広い ひろい:ひろ|横 よこ|真上 まうえ|合っ あっ:あ|変え かえ:か|変わ かわ:か|点線 てんせん|完成 かんせい|対応 たいおう|左右 さゆう|選ん えらん:えら|未 み|車 くるま|立て たて:た|展開図 てんかいず|1辺 1ぺん:ぺん|2辺 2へん:へん|拡大 かくだい|縮小 しゅくしょう|倍率 ばいりつ|転がす ころがす:ころ|開く ひらく:ひら|細かく こまかく:こま|細長く ほそながく:ほそなが|自由 じゆう|確かめ たしかめ:たし|逆さま さかさま:さか|時計 とけい|通り とおり:とお|途中 とちゅう|合計 ごうけい|表せ あらわせ:あらわ|九九 くく|字 じ|進ま すすま:すす|1つ分 1つぶん:ぶん|増え ふえ:ふ|鏡 かがみ|雪 ゆき|平たい ひらたい:ひら|直角三角形 ちょっかくさんかくけい|残り のこり:のこ|集め あつめ:あつ|止め とめ:と|半 はん|全部 ぜんぶ|閉じ とじ:と|開き ひらき:ひら|作ら つくら:つく|作 つく|立 りつ|外 そと|今 いま|早 はや|底 そこ|生 せい|色 いろ|変 へん|中 なか|上 うえ|下 した|切っ きっ:き|切り きり:き|辺 へん|比べ くらべ:くら|公式 こうしき|開か ひらか:ひら|開け ひらけ:ひら|動 うご|回転 かいてん|分け わけ:わ|来 き|重なる かさなる:かさ|重なり かさなり:かさ|重なら かさなら:かさ|所 ところ|部分 ぶぶん|小さく ちいさく:ちい|低く ひくく:ひく|側面 そくめん|お題 おだい:だい|置く おく:お|もう一度 もういちど:いちど|赤 あか|青 あお|高く たかく:たか|角柱 かくちゅう|次は つぎは:つぎ|間の あいだの:あいだ|印 しるし"""
for e in MORE.split("|"):
    k, v = e.split(" "); RJ.M[k] = v
RJ.P = re.compile(r'\{[^|{}"();]+\|[^{}|"();]+\}|' + "|".join(sorted(map(re.escape, RJ.M), key=lambda s: -len(s))))
SEEN = {}
def ruby(s):
    s = s.replace("分の", "{分|ぶん}の").replace("2つ分", "2つ{分|ぶん}").replace("時間分", "{時間|じかん}{分|ぶん}").replace("の 分だけ", "の {分|ぶん}だけ").replace("こ分", "こ{分|ぶん}").replace("今", "{今|いま}")
    s = RJ.auto(s)
    def r(m): SEEN[m.group(1)] = "/".join(sorted(set(SEEN.get(m.group(1), m.group(2)).split("/")) | {m.group(2)})); return "<ruby>%s<rt>%s</rt></ruby>" % m.groups()
    s = re.sub(r"\{([^|{}\"();]+)\|([^{}|\"();]+)\}", r, s)
    bad = re.sub(r"<ruby>.*?</ruby>", "", s)
    if re.search("[一-鿿]", bad): LEFT.add(re.sub(r"<rt>.*?</rt>|<[^>]+>", "", s) + "  ## " + "".join(re.findall("[一-鿿]+.?", bad)))
    return s
LEFT = set(); J = "ぁ-んァ-ヶー一-鿿、。「」（）々"
def join(s): return re.sub(r"(?<=[%s\w>}%%°²³]) (?=[%s])|(?<=[%s]) (?=[%s\w<{∠△])" % (J, J, J, J), "", s)
def words(lang, f):
    d = G["parse"](lang); G["check"](lang, d)
    for b in d:
        for k in d[b]:
            if k in FLAG: continue
            v = d[b][k]; d[b][k] = [f(x) for x in v] if isinstance(v, list) else f(v)
    t = d.pop("t"); d["all"]["sq"] = t["sq"]; return t, d
def main(out):
    os.makedirs(out + "/common/js", exist_ok=True)
    kt, kl = words("ja-kid", ruby); ct, cl = words("ja-chu", join)
    for ld in (kl, cl):
        used = {v[1] for k, v in PAGES.items() if v[1] and k.startswith("sansu" if ld is kl else "sugaku")}
        for b in list(ld):
            if b != "all" and b not in used: del ld[b]
    simple = {"sansu/2nen/hako", "sansu/4nen/chokuhoutai"}
    U = {"/" + k + ".html": [v[0], v[1], v[2] or 0] + ([1] if k in simple else []) for k, v in PAGES.items()}
    js = lambda n: open(os.path.join(A, n), encoding="utf-8").read()
    dj = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    load = open(os.path.join(H, "ja_loader.js"), encoding="utf-8").read().replace("__VER__", VER).replace("__PAGES__", "{\n" + ",\n".join(' %s:%s' % (json.dumps(k), dj(v)) for k, v in U.items()) + "\n}")
    open(out + "/common/js/fig.js", "w", encoding="utf-8").write(load)
    css = re.sub(r"/\*.*?\*/|\n", "", js("fig.css")) + ".fg-st{display:flex;justify-content:center;gap:6px}.fg-st i svg{width:44px;height:44px}.fg-st i{color:#ddd6c9}.fg-st i.on{color:#f2b01e}.fg-q ruby rt,.fg-m ruby rt,.lb rt,.fg-tab rt{font-size:.5em;font-weight:600}.fg,.fg-b,.fg-s{position:relative}.fg-h rt,.fg-btn rt,.fg-tab rt,.lb button rt{color:inherit}.sn-wrap .fg-q{line-height:1.75}.sn-wrap .fg-m{line-height:1.7}"
    main_ = "/*! 英語漬け.com 図形を動かす 本体 /common/js/fig-main.js（fig.js が図形のページでだけ読む）。直すときは作り直す */\n" \
        + "(function(){var P=window.FIGPAGE,K=P.kid,W=K?" + dj({"t": kt, "lab": kl}) + ":" + dj({"t": ct, "lab": cl}) + ";" \
        + "P.start(" + json.dumps(css) + ",W)})();\n" + js("fig.js") + "\n" + js("fig-lab.js") + "\nwindow.FIGPAGE.ready();\n"
    open(out + "/common/js/fig-main.js", "w", encoding="utf-8").write(main_)
    show = {x for b in kl.values() for v in b.values() for x in (v if isinstance(v, list) else [v])}
    for v in sorted(show):
        r = re.sub(r"<ruby>.*?</ruby>|<[^>]+>", "", v)
        if re.search("[一-鿿]", r): print("no reading:", re.sub("<rt>.*?</rt>|<[^>]+>", "", v), "##", r)
    print(len(load), len(main_), len(PAGES))
if __name__ == "__main__":
    main(sys.argv[1])
    if "-r" in sys.argv: print("  ".join(k + "=" + v for k, v in sorted(SEEN.items())))
