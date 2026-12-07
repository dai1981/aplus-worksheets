# -*- coding: utf-8 -*-
"""
台灣 / 數學 / 高中（十二年國教課綱 數學領域，普通型高級中等學校）。grade-10（高中一年級：部定必修）、grade-11（高中二年級：數學A／B）、
grade-12（高中三年級：數學甲／乙）。
中国の高中の単元（cn_hsa・cn_hsb・cn_hsc）を新しい seed で作り、cn_common.write_unit を横取りして OpenCC s2twp と TERMS で台灣の用語
（函數、變異數、常態分佈、期望值、坐標、機率…）にする。standard は 108 課綱の主題（N 數與量、S 空間與形狀、G 坐標幾何、A 代數、F 函數、D 資料與不確定性）。
  python3 tw_hsm.py [grade-10|slug …]     seed: 中国の単元の seed + 50000
"""
import re
import sys
import random
import importlib
import opencc
import cn_common
import cn_hsu as U
from ws_common import write_unit

_S2T = opencc.OpenCC("s2twp")
_T2S = opencc.OpenCC("t2s")
GNAME = {"grade-10": "高一", "grade-11": "高二", "grade-12": "高三"}
DOM = {"N": "數與量", "S": "空間與形狀", "G": "坐標幾何", "A": "代數", "F": "函數", "D": "資料與不確定性"}
STD_URL = "https://www.naer.edu.tw/upload/1/16/doc/288/十二年國教課程綱要國民中小學暨普通型高級中等學校-數學領域.pdf"
# (tw grade, sort, slug, cn module, cn grade, cn slug, domain, std)
UNITS = [
    ("grade-10", 1, "quadratic-inequalities", "cn_hsa", "required-1", "quadratic-inequalities", "A", "能解一元二次不等式，並用二次函數的圖形說明解的意義。"),
    ("grade-10", 2, "lines-and-slope", "cn_hsb", "elective-1", "lines", "G", "能求直線的斜率、方程式，判斷兩直線的平行與垂直，並計算點到直線的距離。"),
    ("grade-10", 3, "equations-of-circles", "cn_hsb", "elective-1", "equations-of-circles", "G", "能寫出圓的標準式與一般式，並判斷點、直線與圓的位置關係。"),
    ("grade-10", 4, "sequences-and-series", "cn_hsc", "elective-2", "sequences", "N", "能求等差、等比數列的一般項與前 n 項和，並用 Σ 符號表示級數。"),
    ("grade-10", 5, "data-analysis", "cn_hsb", "required-2", "statistics", "D", "能用平均數、中位數、四分位數、標準差描述一維數據，並解讀統計圖。"),
    ("grade-10", 6, "permutations-and-combinations", "cn_hsc", "elective-3", "counting-principles", "D", "能用加法原理、乘法原理、排列與組合解決計數問題。"),
    ("grade-10", 7, "binomial-theorem", "cn_hsc", "elective-3", "binomial-theorem", "A", "能用二項式定理展開 (a ＋ b)ⁿ，並求指定項的係數。"),
    ("grade-10", 8, "probability", "cn_hsb", "required-2", "probability", "D", "能用樣本空間、事件與古典機率計算機率，並理解互斥事件與獨立事件。"),
    ("grade-10", 9, "trigonometric-ratios-and-the-law-of-sines-and-cosines", "cn_hsb", "required-2", "solving-triangles", "S", "能用正弦定理、餘弦定理與三角形面積公式解三角形。"),
    ("grade-11", 1, "angles-and-trigonometric-functions", "cn_hsa", "required-1", "angles-and-trigonometric-functions", "F", "能用弧度表示廣義角，理解三角函數的定義與同界角、象限角的正負。"),
    ("grade-11", 2, "trigonometric-identities", "cn_hsa", "required-1", "trigonometric-identities", "F", "能用平方關係、商數關係與和角、倍角公式化簡與求值。"),
    ("grade-11", 3, "graphs-of-trigonometric-functions", "cn_hsa", "required-1", "graphs-of-trigonometric-functions", "F", "能描述正弦函數的週期、振幅與圖形的平移、伸縮。"),
    ("grade-11", 4, "exponents-and-logarithms", "cn_hsa", "required-1", "exponents-and-logarithms", "N", "能做指數與對數的運算，並用對數律化簡。"),
    ("grade-11", 5, "exponential-and-logarithmic-functions", "cn_hsa", "required-1", "exponential-and-logarithmic-functions", "F", "能描述指數函數與對數函數的圖形與性質，並比較大小。"),
    ("grade-11", 6, "plane-vectors", "cn_hsb", "required-2", "plane-vectors", "G", "能做平面向量的加減、係數積與內積，並用內積求夾角與垂直。"),
    ("grade-11", 7, "space-vectors", "cn_hsb", "elective-1", "space-vectors", "G", "能用空間坐標與空間向量計算長度、內積、夾角，並判斷平行與垂直。"),
    ("grade-11", 8, "lines-and-planes-in-space", "cn_hsb", "required-2", "solid-geometry", "S", "能判斷空間中直線與平面的位置關係，並計算柱體、錐體與球的體積與表面積。"),
    ("grade-11", 9, "ellipses", "cn_hsb", "elective-1", "ellipses", "G", "能寫出橢圓的標準式，求焦點、長軸、短軸與離心率。"),
    ("grade-11", 10, "hyperbolas", "cn_hsb", "elective-1", "hyperbolas", "G", "能寫出雙曲線的標準式，求焦點、頂點與漸近線。"),
    ("grade-11", 11, "parabolas", "cn_hsb", "elective-1", "parabolas", "G", "能寫出拋物線的標準式，求焦點與準線。"),
    ("grade-12", 1, "complex-numbers", "cn_hsb", "required-2", "complex-numbers", "N", "能做複數的四則運算，並在複數平面上表示複數與共軛複數。"),
    ("grade-12", 2, "derivatives", "cn_hsc", "elective-2", "derivatives", "F", "能用極限理解導數，並用微分公式求多項式函數的導數與切線。"),
    ("grade-12", 3, "applications-of-derivatives", "cn_hsc", "elective-2", "applications-of-derivatives", "F", "能用導數判斷函數的遞增、遞減與極值，並解決最大值、最小值的問題。"),
    ("grade-12", 4, "random-variables-and-expected-value", "cn_hsc", "elective-3", "random-variables", "D", "能寫出離散型隨機變數的機率分佈，並計算期望值、變異數與二項分佈。"),
    ("grade-12", 5, "conditional-probability-and-normal-distribution", "cn_hsc", "elective-3", "conditional-probability-and-normal-distribution", "D", "能計算條件機率、使用貝氏定理，並理解常態分佈。"),
    ("grade-12", 6, "correlation-and-regression", "cn_hsc", "elective-3", "paired-data", "D", "能用散布圖與相關係數描述二維數據，並求迴歸直線。"),
]
TERMS = [("立方厘米", "立方公分"), ("平方厘米", "平方公分"), ("厘米", "公分"), ("釐米", "公分"), ("立方米", "立方公尺"), ("平方米", "平方公尺"),
         ("千米", "公里"), ("千克", "公斤"), ("后", "後"), ("數量積", "內積"), ("向量的模", "向量的長度"), ("模和夾角", "長度和夾角"), ("求模", "求長度"), ("模 |", "長度 |"), ("的模", "的長度"), ("函式", "函數"), ("方差", "變異數"), ("正態分佈", "常態分佈"), ("正態分布", "常態分佈"), ("數學期望", "期望值"), ("座標", "坐標"), ("圖象", "圖形"), ("圖像", "圖形"),
         ("弧度制", "弧度"), ("程式", "程序"), ("散點圖", "散布圖"), ("二項式分佈", "二項分佈"), ("迴歸直線方程", "迴歸直線"), ("經驗迴歸", "迴歸"),
         ("立體幾何", "空間幾何"), ("單調遞增", "遞增"), ("單調遞減", "遞減"), ("單調", "遞增或遞減"), ("單位圓", "單位圓"), ("象限角", "象限角")]
LEAKS = re.compile(r"必修|選擇性|課標|人教|课|國家|中國|大陸|人民幣|元/千克")


def conv(s):
    s = _S2T.convert(s)
    for a, b in TERMS:
        s = s.replace(a, b)
    s = re.sub(r"(\d)( ?)米(?![飯粒])", r"\1\2公尺", s)
    return s


def deep(x):
    if isinstance(x, str):
        return conv(x)
    if isinstance(x, list):
        return [deep(i) for i in x]
    if isinstance(x, dict):
        return {k: deep(v) for k, v in x.items()}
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
    g, sort, slug, dom, std = CUR["g"], CUR["sort"], CUR["slug"], CUR["dom"], CUR["std"]
    d = deep(d)
    gname = GNAME[g]
    short = d["short_title"]
    d.update(slug=slug, sort=sort, domain=DOM[dom], standard_code="十二年國教課綱 數學 · 第五學習階段（高中） · %s" % DOM[dom], standard_url=STD_URL,
             standard_text=std + "（十二年國民基本教育課程綱要 數學領域，普通型高級中等學校，學習內容摘要）",
             seo_title="%s｜%s數學練習題（附答案）" % (short, gname),
             meta_desc="%s數學練習：%s。100 題線上練習（立即批改、附詳解），另有可列印的 A4 學習單與答案。" % (gname, d["title"]))
    for s in _strings(d):
        t = re.sub(r"<[^>]+>", "", s)
        bad = [a for a in set(t) if "一" <= a <= "鿿" and _S2T.convert(a) != a and a not in "台著"]
        assert not bad, ("簡體字", slug, "".join(bad), t[:80])
        m = LEAKS.search(t)
        assert not m, ("leak", slug, m.group(0), t[:120])
    write_unit("tw", "math", g, d)
    print("wrote tw", g, slug)


def build(slug):
    for (g, sort, s, mod, cg, cslug, dom, std) in UNITS:
        if s != slug:
            continue
        M = importlib.import_module(mod)
        units = M.UNITS if mod == "cn_hsa" else M.UNITS[cg]
        u = dict(units[cslug])
        u["seed"] = u["seed"] + 50000
        CUR.update(g=g, sort=sort, slug=s, dom=dom, std=std)
        cn_common.write_unit = tw_write
        cn_common.run_grade(cg, {cslug: u}, lambda r: U.setup(random.Random(r.random())), [cslug])
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or u[0] in sys.argv[1:] or u[2] in sys.argv[1:]:
            build(u[2])
