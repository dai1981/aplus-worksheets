"""juken/data/*.json の読みがなの直し。
漢字ごとに分かれたルビ（文<ぶん>学<まな> など）の並びを、MeCab（unidic-lite）の読みとくらべる。
python3 reruby.py <root> [--apply] [--show N]"""
import re, sys, json, glob, os, collections
import fugashi
T = fugashi.Tagger()
RUBY = re.compile(r"<ruby>([^<]+)<rt>([^<]+)</rt></ruby>")

def hira(s):
    return "".join(chr(ord(ch) - 0x60) if "ァ" <= ch <= "ヶ" else ch for ch in s)

def kana_of(word):
    out = []
    for m in T(word):
        k = m.feature.kana
        if not k or k == "*":
            return None
        out.append(hira(k))
    return out

def plain_and_runs(s):
    """プレーン文字列と、ルビの連続（[(start, end, [(base, rt, m.start, m.end)])]）"""
    plain = []; pos = 0; runs = []; cur = None; last_end = None; i = 0
    for m in RUBY.finditer(s):
        if m.start() > i:
            seg = re.sub(r"<[^>]+>", "", s[i:m.start()])
            plain.append(seg); pos += len(seg)
            if seg:
                cur = None
        b, r = m.group(1), m.group(2)
        if cur is None or last_end != m.start():
            cur = [pos, pos, []]; runs.append(cur)
        cur[2].append((b, r, m.start(), m.end())); pos += len(b); cur[1] = pos
        plain.append(b); last_end = m.end(); i = m.end()
    plain.append(re.sub(r"<[^>]+>", "", s[i:]))
    return "".join(plain), [r for r in runs if len(r[2]) >= 2]

def mecab_span(plain, a, b):
    """plain[a:b] の読み（形態素の境界が合わないときは None）"""
    p = 0; out = []
    for m in T(plain):
        s = m.surface; st = plain.find(s, p)
        if st < 0: return None
        en = st + len(s); p = en
        if en <= a: continue
        if st >= b: break
        k = m.feature.kana
        if not k or k == "*": return None
        k = hira(k)
        if st < a: return None
        if en > b:
            tail = s[b - st:]
            if not re.fullmatch(r"[ぁ-ん]+", tail) or not k.endswith(tail): return None
            k = k[: len(k) - len(tail)]
        out.append(k)
    return "".join(out)

KEEP = {"国民皆年金", "日以内", "瀬戸内工業地域", "瀬戸内地方", "沖縄島北部及", "沖縄島北部", "八丁原発電所",
        "口約束", "憲法記念日", "燕市", "広島県熊野町", "軽井沢町", "作業場"}
OVR = {"日本人": "にほんじん", "日本永代蔵": "にっぽんえいたいぐら", "車借": "しゃしゃく", "日向灘": "ひゅうがなだ",
       "北前船": "きたまえぶね", "七道": "しちどう", "一向宗": "いっこうしゅう", "三宝": "さんぽう", "大豆油": "だいずゆ",
       "陸奥湾": "むつわん", "生年月日": "せいねんがっぴ", "天橋立": "あまのはしだて", "門前町": "もんぜんまち",
       "一地一作人": "いっちいっさくにん", "小野小町": "おののこまち", "清水焼": "きよみずやき", "太田川": "おおたがわ",
       "豊川用水": "とよがわようすい", "渡良瀬川": "わたらせがわ", "矢作川": "やはぎがわ", "四万十川": "しまんとがわ",
       "小作料": "こさくりょう", "両国橋": "りょうごくばし", "道祖神": "どうそじん", "秋雨": "あきさめ",
       "八幡製鉄所": "やはたせいてつしょ", "徳川家": "とくがわけ", "日前": "にちまえ", "富本銭": "ふほんせん"}

def fix_str(s, log, key):
    plain, runs = plain_and_runs(s)
    reps = []
    for a, b, segs in runs:
        orig = "".join(r for _, r, _, _ in segs)
        mk = mecab_span(plain, a, b)
        w = plain[a:b]
        if w in KEEP: continue
        if w in OVR: mk = OVR[w]
        elif mk and "にほん" in orig and "にっぽん" in mk: mk = mk.replace("にっぽん", "にほん")
        if not mk or mk == orig: continue
        if not re.fullmatch(r"[一-龥々]+", plain[a:b]): continue
        log.append((key, plain[a:b], orig, mk, plain[max(0, a-8):b+8]))
        reps.append((segs[0][2], segs[-1][3], "<ruby>%s<rt>%s</rt></ruby>" % (plain[a:b], mk)))
    for st, en, new in sorted(reps, reverse=True):
        s = s[:st] + new + s[en:]
    return s

NUM = re.compile(r"([0-9０-９]+)<ruby>(銭|日|人|石|代|平|次|道|港)<rt>(ぜに|ひ|ひと|いし|か|たい|つぎ|みち|みなと)</rt></ruby>")
def num_rd(m):
    n, k, r = m.group(1), m.group(2), m.group(3)
    new = {"銭": "せん", "石": "こく", "平": "へい", "次": "じ", "道": "どう", "港": "こう"}.get(k)
    if k == "日" and r == "ひ": new = "か" if n == "20" else "にち"
    if k == "人" and r == "ひと": new = "り" if n in ("1", "2") else "にん"
    if k == "代" and r == "か": new = "だい"
    if not new or new == r: return m.group(0)
    return "%s<ruby>%s<rt>%s</rt></ruby>" % (n, k, new)

def walk(o, log, key):
    if isinstance(o, str):
        o2 = NUM.sub(num_rd, o)
        if o2 != o: log.append((key, "num", "", "", ""))
        return fix_str(o2, log, key)
    if isinstance(o, list): return [walk(x, log, key) for x in o]
    if isinstance(o, dict): return {k: walk(v, log, key) for k, v in o.items()}
    return o

if __name__ == "__main__":
    root = sys.argv[1]; apply = "--apply" in sys.argv
    log = []; n = 0
    for f in sorted(glob.glob(os.path.join(root, "juken/data/*.json"))):
        src = open(f, encoding="utf-8").read(); d = json.loads(src)
        d2 = walk(d, log, os.path.basename(f))
        if apply and d2 != d:
            open(f, "w", encoding="utf-8").write(json.dumps(d2, ensure_ascii=False, separators=(",", ":"))); n += 1
    c = collections.Counter((w, o, m) for _, w, o, m, _ in log)
    for (w, o, m), v in c.most_common():
        print(v, w, o, "->", m)
    print(len(c), "kinds", len(log), "places", n, "files")
