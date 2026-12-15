# -*- coding: utf-8 -*-
"""
英語漬け.com の算数・数学・理科のページ（問題がページの中にあるHTML）を、apu2 の単元JSONに移す。
日本のページは英語漬け.com と同じ内容なので、apu2 では検索に出さない（noindex。core.php の NOINDEX_COUNTRIES）。

  python3 tools/jp_import.py <zip を広げたフォルダ（sansu・sugaku・rika・shakai が入っている）> [フォルダ …]
  フォルダは sansu/3nen・sugaku/su1・rika/sho3 などの形（省略するとぜんぶ）

出力: content/jp/{math|science}/{grade}/{ファイル名}.json（ファイル名がそのまま slug）
並びは英語漬け.com の学年の単元一覧の順。学年は下の FOLDERS（catalog.json にも同じ学年を入れる）
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")
STD_URL = "https://www.mext.go.jp/a_menu/shotou/new-cs/1384661.htm"

# フォルダ → (教科, grade, 学年名, 学校, 学年の数字 or 科目名, sort)
FOLDERS = {}
for n in range(1, 7):
    FOLDERS["sansu/%dnen" % n] = ("math", "grade-%d" % n, "小学%d年生" % n, "小学校", n, n)
for n in range(1, 4):
    FOLDERS["sugaku/chu%d" % n] = ("math", "grade-%d" % (n + 6), "中学%d年生" % n, "中学校", n, n + 6)
    FOLDERS["rika/chu%d" % n] = ("science", "grade-%d" % (n + 6), "中学%d年生" % n, "中学校", n, n + 6)
for n in range(3, 7):
    FOLDERS["rika/sho%d" % n] = ("science", "grade-%d" % n, "小学%d年生" % n, "小学校", n, n)
for k, (g, name, s) in {"su1": ("math-1", "数学I", 10), "sua": ("math-a", "数学A", 11), "su2": ("math-2", "数学II", 12),
                        "sub": ("math-b", "数学B", 13), "su3": ("math-3", "数学III", 14), "suc": ("math-c", "数学C", 15)}.items():
    FOLDERS["sugaku/" + k] = ("math", g, name, "高等学校", name, s)
for k, (g, name, s) in {"butsuri-kiso": ("physics-basic", "物理基礎", 10), "kagaku-kiso": ("chemistry-basic", "化学基礎", 11),
                        "seibutsu-kiso": ("biology-basic", "生物基礎", 12), "chigaku-kiso": ("earth-science-basic", "地学基礎", 13),
                        "butsuri": ("physics", "物理", 14), "kagaku": ("chemistry", "化学", 15),
                        "seibutsu": ("biology", "生物", 16), "chigaku": ("earth-science", "地学", 17)}.items():
    FOLDERS["rika/" + k] = ("science", g, name, "高等学校", name, s)
# 社会（日本史探究・世界史探究は英語漬け.com のまま。入れない）
for n in range(3, 7):
    FOLDERS["shakai/sho%d" % n] = ("social", "grade-%d" % n, "小学%d年生" % n, "小学校", n, n)
for k, (g, name, bun, s) in {"chiri": ("chu-geography", "中学地理", "地理的分野", 7), "rekishi": ("chu-history", "中学歴史", "歴史的分野", 8),
                             "koumin": ("chu-civics", "中学公民", "公民的分野", 9)}.items():
    FOLDERS["shakai/" + k] = ("social", g, name, "中学校", bun, s)
for k, (g, name, s) in {"chirisougou": ("geography-general", "地理総合", 10), "rekishisougou": ("history-general", "歴史総合", 11),
                        "koukyou": ("public", "公共", 12), "chiritankyu": ("geography-inquiry", "地理探究", 13),
                        "rinri": ("ethics", "倫理", 14), "seikei": ("politics-economics", "政治・経済", 15)}.items():
    FOLDERS["shakai/" + k] = ("social", g, name, "高等学校", name, s)
# 保健（小学校は体育の保健領域。3〜6年がひとつのフォルダ）
for k, (g, name, school, bun, s) in {"sho": ("elementary", "小学生の保健", "小学校", "保健領域", 1),
                                     "chu": ("chu-health", "中学保健", "中学校", "保健分野", 7),
                                     "kou": ("high-school", "高校保健", "高等学校", "科目保健", 10)}.items():
    FOLDERS["hoken/" + k] = ("health", g, name, school, bun, s)
# 家庭（小学校は5・6年。中学校は技術・家庭の家庭分野、高校は家庭基礎）
for k, (g, name, school, bun, s) in {"sho": ("elementary", "小学生の家庭科", "小学校", "第5学年及び第6学年", 5),
                                     "chu": ("chu-home", "中学家庭科", "中学校", "家庭分野", 7),
                                     "kou": ("high-school", "高校家庭科", "高等学校", "家庭基礎", 10)}.items():
    FOLDERS["katei/" + k] = ("home", g, name, school, bun, s)
# 国語（subject japanese）
for n in range(1, 7):
    FOLDERS["kokugo/%dnen" % n] = ("japanese", "grade-%d" % n, "小学%d年生" % n, "小学校", n, n)
for n in range(1, 4):
    FOLDERS["kokugo/chu%d" % n] = ("japanese", "grade-%d" % (n + 6), "中学%d年生" % n, "中学校", n, n + 6)
FOLDERS["kokugo/kou"] = ("japanese", "high-school", "高校国語", "高等学校", "現代の国語・言語文化", 10)


def plain(s):
    """ruby の読みを外し、タグを外した文字（タイトル・key 用）"""
    s = re.sub(r"<rt>.*?</rt>|<rp>.*?</rp>", "", s or "", flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


SUB = str.maketrans("0123456789+-−=()nkmixaje", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₙₖₘᵢₓₐⱼₑ")
SUP = str.maketrans("0123456789+-−=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿ")


def text(s):
    """説明文（meta）用: sub・sup は上付き・下付きの文字にしてからタグを外す"""
    s = re.sub(r"<sub>(.*?)</sub>", lambda m: plain(m.group(1)).translate(SUB), s or "")
    s = re.sub(r"<sup>(.*?)</sup>", lambda m: plain(m.group(1)).translate(SUP), s)
    return plain(s)


# 英語漬け.com のクラス名 → apu2 で ほかの国と ぶつからない名前（.mx は apu2 では行列、.va は .vec と同じ矢印）
CLS = {"mx": "jmx", "mi": "jmi", "mt": "jmt", "mt3": "jmt3", "rt": "jrt", "rn": "jrn", "va": "vec",
       # 国語の漢字表（.kj-tbl の中の短いクラス名）
       "c": "kj-c", "k": "kj-k", "on": "kj-on", "kun": "kj-kun", "w": "kj-w", "ex": "kj-ex"}


def sq(s):
    """HTML の属性をシングルクォートに（apu2 の決まり）。バックスラッシュも外す。クラス名を CLS で置き換える"""
    def cls(v):
        return " ".join(CLS.get(k, k) for k in v.split())

    def tag(m):
        t = m.group(0)
        t = re.sub(r'class="([^"]*)"', lambda a: 'class="' + cls(a.group(1)) + '"', t)
        return re.sub(r'=\s*"([^"]*)"', lambda a: "='" + a.group(1).replace("'", "&#39;") + "'", t)
    s = re.sub(r"<[a-zA-Z][^<>]*>", tag, s or "")
    return s.replace("\\", "")


SPRITE_RE = re.compile(r'<svg width="0" height="0" style="position:absolute" aria-hidden="true">(.*?)</svg>', re.S)


def sprite(s):
    """ページの見えない SVG（地図などの symbol・path・clipPath）を id → (タグ, 属性, 中身) に"""
    out = {}
    for m in SPRITE_RE.finditer(s):
        for e in re.finditer(r'<(symbol|clipPath|g|linearGradient|radialGradient|pattern|marker)\b([^>]*)\bid="([^"]+)"([^>]*)>(.*?)</\1>'
                             r'|<(path|rect|circle|polygon|polyline|ellipse|line)\b([^>]*)\bid="([^"]+)"([^>]*?)/>', m.group(1), re.S):
            if e.group(1):
                out[e.group(3)] = (e.group(1), (e.group(2) + " " + e.group(4)).strip(), e.group(5))
            else:
                out[e.group(8)] = (e.group(6), (e.group(7) + " " + e.group(9)).strip().rstrip("/").strip(), None)
    return out


def _attrs(t):
    return dict(re.findall(r'([a-zA-Z:-]+)="([^"]*)"', t))


def expand(h, sp):
    """<use href="#id"> を中身に置き換える（アプリの SvgXml は ページの別の SVG を見られないため）。
    clip-path などで参照する sprite の要素は、その SVG の <defs> に入れる"""
    if not sp or "<svg" not in (h or ""):
        return h

    def use(m, depth=0):
        a = _attrs(m.group(1))
        ref = (a.pop("href", "") or a.pop("xlink:href", "")).lstrip("#")
        if ref not in sp or depth > 5:
            return m.group(0)
        tag, at, inner = sp[ref]
        x, y = float(a.pop("x", 0) or 0), float(a.pop("y", 0) or 0)
        w, hh = a.pop("width", None), a.pop("height", None)
        rest = " ".join('%s="%s"' % kv for kv in a.items())
        if tag == "symbol":
            vb = [float(v) for v in re.split(r"[\s,]+", _attrs(at).get("viewBox", "").strip()) if v] or None
            tr = "translate(%g %g)" % (x, y)
            if vb and w and hh:
                tr += " scale(%g %g) translate(%g %g)" % (float(w) / vb[2], float(hh) / vb[3], -vb[0], -vb[1])
            body = re.sub(r"<use\b([^>]*?)/>", lambda k: use(k, depth + 1), inner)
            return '<g transform="%s"%s>%s</g>' % (tr, " " + rest if rest else "", body)
        at2 = re.sub(r'\s*\bid="[^"]*"', "", " " + at).strip()
        el = "<%s %s/>" % (tag, at2) if inner is None else "<%s %s>%s</%s>" % (tag, at2, inner, tag)
        if x or y:
            rest = ('transform="translate(%g %g)" ' % (x, y) + rest).strip()
        return "<g%s>%s</g>" % (" " + rest if rest else "", el)

    def one(m):
        t = m.group(0)
        if 'width="0" height="0"' in t[:80]:
            return t
        t = re.sub(r"<use\b([^>]*?)/>", use, t)
        need, add = set(re.findall(r"url\(#([^)]+)\)", t)), []
        for i in sorted(need):
            if i in sp and not re.search(r'id="%s"' % re.escape(i), t):
                tag, at, inner = sp[i]
                add.append('<%s id="%s" %s>%s</%s>' % (tag, i, at, inner or "", tag))
        if add:
            t = re.sub(r"(<svg\b[^>]*>)", lambda k: k.group(1) + "<defs>" + "".join(add) + "</defs>", t, count=1)
        return t
    h = re.sub(r"<svg\b.*?</svg>", one, h, flags=re.S)
    return re.sub(r'\bd="([^"]*)"', lambda k: 'd="%s"' % slim_d(k.group(1)), h)


def _n(v):
    """10倍した整数 → 短い数（-0.5 → -.5）"""
    t = ("%d" % (v // 10)) if v % 10 == 0 else ("%.1f" % (v / 10.0))
    return t.replace("0.", ".", 1) if t.startswith("0.") else t.replace("-0.", "-.", 1)


def slim_d(d):
    """地図の path（M・L・Z と小数第1位までの数だけ）を、相対座標にして短くする。
    同じ点の繰り返しと 一直線の途中の点も外す（見た目は同じ）"""
    if not re.fullmatch(r"[MLZ0-9.,\-\s]+", d) or re.search(r"\.\d\d", d):
        return d
    out = []
    cur = (0, 0)
    for sub in re.findall(r"M[^M]*", d):
        pts = [(int(round(float(a) * 10)), int(round(float(b) * 10))) for a, b in re.findall(r"(-?[\d.]+),(-?[\d.]+)", sub)]
        z = "Z" in sub
        q = []
        for pt in pts:
            if q and q[-1] == pt:
                continue
            if len(q) >= 2:
                (ax, ay), (bx, by) = q[-2], q[-1]
                if (bx - ax) * (pt[1] - by) == (by - ay) * (pt[0] - bx) and (bx - ax) * (pt[0] - bx) >= 0 and (by - ay) * (pt[1] - by) >= 0:
                    q[-1] = pt
                    continue
            q.append(pt)
        if not q or (len(q) < 2 and z):
            continue
        seg = "m%s,%s" % (_n(q[0][0] - cur[0]), _n(q[0][1] - cur[1]))
        if len(q) > 1:
            seg += "l" + " ".join("%s,%s" % (_n(b[0] - a[0]), _n(b[1] - a[1])) for a, b in zip(q, q[1:]))
        out.append(seg + ("z" if z else ""))
        cur = q[0] if z else q[-1]
    return ("M" + out[0][1:] if out else "")  + "".join(out[1:])


def between(s, a, b):
    i = s.find(a)
    if i < 0:
        return ""
    j = s.find(b, i + len(a))
    return s[i + len(a):j if j >= 0 else len(s)]


def subj_name(sub, school):
    if sub == "science":
        return "理科"
    if sub == "social":
        return "社会"
    if sub == "japanese":
        return "国語"
    if sub == "home":
        return {"小学校": "家庭", "中学校": "技術・家庭"}.get(school, "家庭")
    if sub == "health":
        return "体育" if school == "小学校" else "保健体育"
    return "算数" if school == "小学校" else "数学"


def unit(path, folder, sort, slug):
    sub, grade, gname, school, num, _ = FOLDERS[folder]
    s = open(path, encoding="utf-8").read()
    sp = sprite(s)
    h1 = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)
    g = re.search(r'<span class="sn-grade">(.*?)</span>', s, re.S).group(1)
    dom = plain(g.split("　", 1)[1]) if "　" in g else ""      # 「小学3年生　数と計算」の後ろ
    dom = re.sub(r"^(理科|社会)・", "", dom) or subj_name(sub, school)
    desc = text(html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1)))
    upd = re.search(r'article:modified_time" content="([^"]+)"', s)
    if '<div class="sn-key-b">' in s:
        key = re.search(r'<div class="sn-key-b">(.*?)</div>\s*</div>', s, re.S).group(1)
        big = plain(re.search(r'<span class="big">(.*?)</span>', key, re.S).group(1))
        sb = re.search(r'<p class="sub">(.*?)</p>', key, re.S)
        sb = plain(sb.group(1)) if sb else ""
        # 本文: 「これだけ おぼえよう」の後ろから、100問の見出しの前まで
        i = s.find("</div>", s.find('<div class="sn-key-b">'))
        i = s.find("</div>", i + 6) + 6
    else:                                                   # 国語: <div class="sn-key"><p class="k1">…<p class="k2">…</div>
        m = re.search(r'<div class="sn-key">(.*?)</div>', s, re.S)
        big = plain(re.search(r'<p class="k1">(.*?)</p>', m.group(1), re.S).group(1))
        sb = re.search(r'<p class="k2">(.*?)</p>', m.group(1), re.S)
        sb = plain(sb.group(1)) if sb else ""
        i = m.end()
    j = s.find('<h2 id="quiz">')
    body = re.sub(r"<!--.*?-->", "", s[i:j].strip(), flags=re.S)
    body = re.sub(r'<div class="qz-hook".*?<!--/qz-hook-->', "", body, flags=re.S)
    body = expand(SPRITE_RE.sub("", body), sp)
    faq = []
    for q, a in re.findall(r"<details><summary>(.*?)</summary>\s*<div class=\"sn-a\">(.*?)</div></details>", s, re.S):
        faq.append({"q": plain(q), "a": plain(a)})
    sets = []
    for m in re.finditer(r'<h3>(.*?)</h3>\s*<div class="sn-quiz"[^>]*></div>\s*<script type="application/json"[^>]*>(.*?)</script>', s, re.S):
        d = json.loads(m.group(2))
        t = plain(d.get("title") or m.group(1))
        t = re.sub(r"^セット\s*\d+\s*", "", t).strip() or t
        br = lambda x: x.replace("\r", "").replace("\n", "<br>")      # 国語の読解: 本文と問いの間の改行
        items = [{"q": sq(expand(br(it["q"]), sp)), "c": [sq(expand(br(c), sp)) for c in it["c"]], "a": it["a"],
                  "e": sq(expand(br(it.get("e", "")), sp))} for it in d["items"]]
        sets.append({"title": t, "items": items})
    # 同じ問題（選択肢の順も同じ）がまとめのセットに出るときは、選択肢の順を変える（check.py の repeated）
    seen = set()
    for st in sets:
        for it in st["items"]:
            k = json.dumps([it["q"], it["c"]], ensure_ascii=False)
            if k in seen:
                it["c"] = it["c"][1:] + it["c"][:1]
                it["a"] = (it["a"] - 1) % len(it["c"])
                k = json.dumps([it["q"], it["c"]], ensure_ascii=False)
            seen.add(k)
    # 元のページが正解を 1 番目に置いている教科（算数・数学）は、印刷で答えが全部 A にならないよう散らす
    if all(it["a"] == 0 for st in sets for it in st["items"]) and all(len(st["items"]) == 20 for st in sets):
        import random as _r, ws_common as _W
        _W.balance(sets, _r.Random("pos:" + slug))
    title = plain(h1)
    sn = subj_name(sub, school)
    if school == "高等学校" and sub not in ("health", "japanese", "home"):
        seo_g = "高校" + gname
        hs = {"science": "理科", "math": "数学"}.get(sub) or ("地理歴史" if gname in ("地理総合", "歴史総合", "地理探究") else "公民")
        std = "高等学校学習指導要領 %s · %s · %s" % (hs, gname, dom)
    elif not isinstance(num, int):                      # 中学社会の分野（地理的分野など）
        seo_g = gname
        std = "%s学習指導要領 %s · %s · %s" % (school, sn, num, dom)
    else:
        seo_g = gname + "の" + sn
        std = "%s学習指導要領 %s · 第%d学年 · %s" % (school, sn, num, dom)
    return {
        "country": "jp", "subject": sub, "grade": grade, "slug": slug,
        "title": title,
        "seo_title": "%s｜%s 練習問題100問と印刷プリント（答えつき）" % (title, seo_g),
        "short_title": title, "domain": dom,
        "standard_code": std, "standard_url": STD_URL,
        "standard_text": desc,
        "meta_desc": desc, "key_big": big, "key_sub": sb,
        "body_html": sq(body), "faq": faq, "sets": sets,
        "pdf_url": "", "sort": sort, "updated": upd.group(1)[:10] if upd else "2026-10-01",
    }


def order(src, folder):
    """学年の単元の並び（ページの単元一覧の順）。一覧にないページは後ろに"""
    files = [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(src, folder, "*.html")))
             if not p.endswith("index.html")]
    out = []
    for f in files:
        s = open(os.path.join(src, folder, f + ".html"), encoding="utf-8").read()
        lst = between(s, '<ul class="sn-links">', "</ul>")
        sl = re.findall(r'href="/%s/([a-z0-9-]+)\.html"' % re.escape(folder), lst)
        sl = [x for x in sl if x in files]
        if len(sl) > len(out):
            out = list(dict.fromkeys(sl))
    return out + [f for f in files if f not in out]


def main():
    src = sys.argv[1]
    folders = sys.argv[2:] or list(FOLDERS)
    for folder in folders:
        sub, grade = FOLDERS[folder][:2]
        out = os.path.join(CONTENT, "jp", sub, grade)
        os.makedirs(out, exist_ok=True)
        for k, fn in enumerate(order(src, folder), 1):
            slug = fn if len(fn) <= 80 else fn[:81].rsplit("-", 1)[0]     # DB の slug は 80 文字まで
            u = unit(os.path.join(src, folder, fn + ".html"), folder, k, slug)
            n = sum(len(x["items"]) for x in u["sets"])
            if len(u["sets"]) != 5 or n != 100:
                print("  !", folder, slug, len(u["sets"]), n)
            json.dump(u, open(os.path.join(out, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(folder, grade, k)


if __name__ == "__main__":
    main()
