# -*- coding: utf-8 -*-
"""
台灣 / 國語文（十二年國教課綱 語文領域—國語文）。country `tw`、subject `guoyu`（name「國語文」）、grade `grade-1`〜`grade-9`。
  中国の语文の単元（cn_yw*）を新しい seed で作り、cn_yw.write_unit を横取りして OpenCC s2twp と TERMS で台灣の言葉にする（引號は「」『』）。
  拼音・簡體字の筆畫と部首・音序・形近字・名著導讀の単元は使わず、注音符號・筆畫・部首・查字典・破音字は自前（tw_yw_own、繁體字で直接書く）。
  python3 tw_yw.py 3 [slug …]   seed は cn の seed ＋ 40000
"""
import re
import sys
import importlib
import opencc
import cn_sci
cn_sci._ok_text = lambda s, where: s          # 繁體字を書くので簡體字用の検査を外す（下で台灣用に検査する）
import cn_yw
import sci_common
from ws_common import write_unit

_S2T = opencc.OpenCC("s2twp")
UPDATED = "2026-12-14"
STD_URL = "https://www.naer.edu.tw/PageSyllabus?fid=52"
GNAME = {1: "國小一年級", 2: "國小二年級", 3: "國小三年級", 4: "國小四年級", 5: "國小五年級", 6: "國小六年級", 7: "國中七年級", 8: "國中八年級", 9: "國中九年級"}
STAGE = {1: "第一學習階段（國小一、二年級）", 2: "第一學習階段（國小一、二年級）", 3: "第二學習階段（國小三、四年級）", 4: "第二學習階段（國小三、四年級）",
         5: "第三學習階段（國小五、六年級）", 6: "第三學習階段（國小五、六年級）", 7: "第四學習階段（國中七～九年級）", 8: "第四學習階段（國中七～九年級）",
         9: "第四學習階段（國中七～九年級）"}
DOM = {"S": "識字與寫字", "R": "閱讀", "E": "寫作", "T": "文字篇章", "Z": "標音符號與運用"}
DROP = {"hanyu-pinyin", "pinyin-and-words", "strokes", "radicals", "alphabetical-lookup", "radical-lookup", "similar-characters",
        "polyphonic-characters", "famous-books"}
ZY = {"zhuyin-symbols", "zhuyin-and-tones"}
TERMS = [("省略號", "刪節號"), ("感嘆號", "驚嘆號"), ("感歎號", "驚嘆號"), ("誇張", "誇飾"), ("普通話", "國語"), ("千克", "公斤"), ("厘米", "公分"),
         ("七年級）", "七年級）"), ("語文練習", "國語文練習"), ("型別", "類型"), ("彆", "別"), ("物件", "對象"), ("代詞", "代名詞"), ("連詞", "連接詞"), ("初中", "國中")]
LEAKS = re.compile(r"拼音|統編|部編|人教|大陸|國務院|毛澤東|周恩來|紅軍|課程標準|課標|[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]")


def conv(s):
    s = _S2T.convert(s)
    for a, b in TERMS:
        s = s.replace(a, b)
    return quotes(s)


def quotes(s):
    return s.replace("“", "「").replace("”", "」").replace("‘", "『").replace("’", "』")


def deep(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [deep(i, f) for i in x]
    if isinstance(x, dict):
        return {k: deep(v, f) for k, v in x.items()}
    return x


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for i in x:
            yield from _strings(i)
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)


CUR = {}


def tw_write(country, subject, grade, d):
    g, sort, own, dom, slug = CUR["g"], CUR["sort"], CUR["own"], CUR["dom"], CUR["slug"]
    std = d["standard_text"].replace("（义务教育语文课程标准学段要求摘要）", "")
    d = deep(d, conv)
    std = conv(std)
    gn = GNAME[g]
    sub = "國語" if g <= 6 else "國文"
    d.update(sort=sort, domain=DOM[dom], standard_code="十二年國教課綱 國語文 · %s · %s" % (STAGE[g], DOM[dom]), standard_url=STD_URL,
             standard_text=std + "（十二年國民基本教育課程綱要 語文領域—國語文，學習表現與學習內容摘要）",
             seo_title="%s｜%s%s練習題（附答案）" % (d["short_title"], gn, sub),
             meta_desc="%s%s「%s」練習題：100題線上練習（立即批改、附詳解），另有可列印的 A4 學習單與答案。" % (gn, sub, d["title"]), updated=UPDATED)
    for s in _strings(d):
        t = re.sub(r"<[^>]+>", "", s)
        bad = [a for a in set(t) if "一" <= a <= "鿿" and _S2T.convert(a) != a and a not in "台著里采岩才只面游于夸范斗余谷征后岳干"]
        assert not bad, ("簡體字", slug, "".join(bad), t[:80])
        m = LEAKS.search(t)
        assert not m, ("leak", slug, m.group(0), t[:120])
    for st in d["sets"]:
        for x in st["items"]:
            assert len(set(x["c"])) == 4, ("dup", slug, x["q"], x["c"])
    write_unit("tw", "guoyu", "grade-%d" % g, d)
    print("wrote tw", g, slug)


def plan(g):
    import tw_yw_own
    own = [(u, True) for u in tw_yw_own.UNITS(g)]
    cn = importlib.import_module(cn_yw.module_of(g)).UNITS(g)
    port = [((u, i + 1), False) for i, u in enumerate(cn) if u["slug"] not in DROP]
    return own + port


def build(g, only=()):
    base_unit = sci_common.Unit
    cn_yw.write_unit = tw_write
    for sort, (x, own) in enumerate(plan(g), 1):
        u, csort = (x, 50 + sort) if own else x
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        CUR.update(g=g, sort=sort, own=own, slug=u["slug"], dom="Z" if u["slug"] in ZY else u["dom"])
        cn_yw.Unit = lambda seed: base_unit(seed + 40000)
        cn_yw.build(g, u, csort)


if __name__ == "__main__":
    build(int(sys.argv[1]), sys.argv[2:])
