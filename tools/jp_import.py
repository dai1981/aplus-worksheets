# -*- coding: utf-8 -*-
"""
英語漬け.com の算数・数学・理科のページ（問題がページの中にあるHTML）を、apu2 の単元JSONに移す。
日本のページは英語漬け.com と同じ内容なので、apu2 では検索に出さない（noindex。core.php の NOINDEX_COUNTRIES）。

  python3 tools/jp_import.py <英語漬け.com の sansu フォルダ> 3nen [3nen …]

出力: content/jp/math/grade-N/{ファイル名}.json（ファイル名がそのまま slug）
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")
STD_URL = "https://www.mext.go.jp/a_menu/shotou/new-cs/1384661.htm"


def plain(s):
    """ruby の読みを外し、タグを外した文字（タイトル・key 用）"""
    s = re.sub(r"<rt>.*?</rt>|<rp>.*?</rp>", "", s or "", flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def sq(s):
    """HTML の属性をシングルクォートに（apu2 の決まり）。バックスラッシュも外す"""
    def tag(m):
        t = m.group(0)
        return re.sub(r'=\s*"([^"]*)"', lambda a: "='" + a.group(1).replace("'", "&#39;") + "'", t)
    s = re.sub(r"<[a-zA-Z][^<>]*>", tag, s or "")
    return s.replace("\\", "")


def between(s, a, b):
    i = s.find(a)
    if i < 0:
        return ""
    j = s.find(b, i + len(a))
    return s[i + len(a):j if j >= 0 else len(s)]


def unit(path, grade_n, sort, slug):
    s = open(path, encoding="utf-8").read()
    h1 = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)
    dom = re.sub(r"^小学\s*\d+\s*年生\s*", "", plain(re.search(r'<span class="sn-grade">(.*?)</span>\s*\n', s, re.S).group(1)))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    upd = re.search(r'article:modified_time" content="([^"]+)"', s)
    key = re.search(r'<div class="sn-key-b">(.*?)</div>\s*</div>', s, re.S).group(1)
    big = plain(re.search(r'<span class="big">(.*?)</span>', key, re.S).group(1))
    sub = re.search(r'<p class="sub">(.*?)</p>', key, re.S)
    sub = plain(sub.group(1)) if sub else ""
    # 本文: 「これだけ おぼえよう」の後ろから、100問の見出しの前まで
    i = s.find("</div>", s.find('<div class="sn-key-b">'))
    i = s.find("</div>", i + 6) + 6
    j = s.find('<h2 id="quiz">')
    body = s[i:j].strip()
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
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
    title = plain(h1)
    gname = "小学%d年生" % grade_n
    return {
        "country": "jp", "subject": "math", "grade": "grade-%d" % grade_n, "slug": slug,
        "title": title,
        "seo_title": "%s｜%sの算数 練習問題100問と印刷プリント（答えつき）" % (title, gname),
        "short_title": title, "domain": dom or "算数",
        "standard_code": "小学校学習指導要領 算数 · 第%d学年 · %s" % (grade_n, dom or "算数"),
        "standard_url": STD_URL,
        "standard_text": desc,
        "meta_desc": desc, "key_big": big, "key_sub": sub,
        "body_html": sq(body), "faq": faq, "sets": sets,
        "pdf_url": "", "sort": sort, "updated": upd.group(1)[:10] if upd else "2026-10-01",
    }


def order(src, nen):
    """学年の単元の並び（ページの「◯年生の算数」の一覧の順）"""
    for p in sorted(glob.glob(os.path.join(src, nen, "*.html"))):
        if p.endswith("index.html"):
            continue
        s = open(p, encoding="utf-8").read()
        lst = between(s, '<ul class="sn-links">', "</ul>")
        sl = re.findall(r'href="/sansu/%s/([a-z0-9-]+)\.html"' % nen, lst)
        if sl:
            return sl
    return []


def main():
    src = sys.argv[1]
    for nen in sys.argv[2:]:
        n = int(re.match(r"(\d+)", nen).group(1))
        out = os.path.join(CONTENT, "jp", "math", "grade-%d" % n)
        os.makedirs(out, exist_ok=True)
        for k, slug in enumerate(order(src, nen), 1):
            u = unit(os.path.join(src, nen, slug + ".html"), n, k, slug)
            json.dump(u, open(os.path.join(out, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(nen, slug, len(u["sets"]), sum(len(x["items"]) for x in u["sets"]))


if __name__ == "__main__":
    main()
