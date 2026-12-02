# -*- coding: utf-8 -*-
"""
英語漬け.com の算数・数学・理科のページ（問題がページの中にあるHTML）を、apu2 の単元JSONに移す。
日本のページは英語漬け.com と同じ内容なので、apu2 では検索に出さない（noindex。core.php の NOINDEX_COUNTRIES）。

  python3 tools/jp_import.py <sansu.zip を広げたフォルダ（sansu・sugaku・rika が入っている）> [フォルダ …]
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
CLS = {"mx": "jmx", "mi": "jmi", "mt": "jmt", "mt3": "jmt3", "rt": "jrt", "rn": "jrn", "va": "vec"}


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


def between(s, a, b):
    i = s.find(a)
    if i < 0:
        return ""
    j = s.find(b, i + len(a))
    return s[i + len(a):j if j >= 0 else len(s)]


def subj_name(sub, school):
    if sub == "science":
        return "理科"
    return "算数" if school == "小学校" else "数学"


def unit(path, folder, sort, slug):
    sub, grade, gname, school, num, _ = FOLDERS[folder]
    s = open(path, encoding="utf-8").read()
    h1 = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)
    g = re.search(r'<span class="sn-grade">(.*?)</span>', s, re.S).group(1)
    dom = plain(g.split("　", 1)[1]) if "　" in g else ""      # 「小学3年生　数と計算」の後ろ
    dom = re.sub(r"^理科・", "", dom) or subj_name(sub, school)
    desc = text(html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1)))
    upd = re.search(r'article:modified_time" content="([^"]+)"', s)
    key = re.search(r'<div class="sn-key-b">(.*?)</div>\s*</div>', s, re.S).group(1)
    big = plain(re.search(r'<span class="big">(.*?)</span>', key, re.S).group(1))
    sb = re.search(r'<p class="sub">(.*?)</p>', key, re.S)
    sb = plain(sb.group(1)) if sb else ""
    # 本文: 「これだけ おぼえよう」の後ろから、100問の見出しの前まで
    i = s.find("</div>", s.find('<div class="sn-key-b">'))
    i = s.find("</div>", i + 6) + 6
    j = s.find('<h2 id="quiz">')
    body = re.sub(r"<!--.*?-->", "", s[i:j].strip(), flags=re.S)
    body = re.sub(r'<div class="qz-hook".*?<!--/qz-hook-->', "", body, flags=re.S)
    faq = []
    for q, a in re.findall(r"<details><summary>(.*?)</summary>\s*<div class=\"sn-a\">(.*?)</div></details>", s, re.S):
        faq.append({"q": plain(q), "a": plain(a)})
    sets = []
    for m in re.finditer(r'<h3>(.*?)</h3>\s*<div class="sn-quiz"[^>]*></div>\s*<script type="application/json"[^>]*>(.*?)</script>', s, re.S):
        d = json.loads(m.group(2))
        t = plain(d.get("title") or m.group(1))
        t = re.sub(r"^セット\s*\d+\s*", "", t).strip() or t
        items = [{"q": sq(it["q"]), "c": [sq(c) for c in it["c"]], "a": it["a"], "e": sq(it.get("e", ""))} for it in d["items"]]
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
    title = plain(h1)
    sn = subj_name(sub, school)
    if school == "高等学校":
        seo_g = "高校" + gname
        std = "高等学校学習指導要領 %s · %s · %s" % ("理科" if sub == "science" else "数学", gname, dom)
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
        for k, slug in enumerate(order(src, folder), 1):
            u = unit(os.path.join(src, folder, slug + ".html"), folder, k, slug)
            n = sum(len(x["items"]) for x in u["sets"])
            if len(u["sets"]) != 5 or n != 100:
                print("  !", folder, slug, len(u["sets"]), n)
            json.dump(u, open(os.path.join(out, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(folder, grade, k)


if __name__ == "__main__":
    main()
