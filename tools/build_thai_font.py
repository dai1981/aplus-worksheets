# -*- coding: utf-8 -*-
"""
プレビュー画像（preview.png）用のタイ語フォントを作る。
Noto Sans Thai（タイ文字）と Noto Sans（ラテン文字・数字・記号）（どちらも SIL OFL）を 1 つにまとめて
site/worksheets/assets/fonts/NotoSansThaiUI-{Regular,Bold}.ttf に書く（GD は 1 行に 1 つのフォントしか使えないため）。

  python3 tools/build_thai_font.py

フォントの文字はタイ文字すべてと、ASCII・よく使う記号なので、単元を足しても作り直す必要はない。
"""
import os
import urllib.request

from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site", "worksheets", "assets", "fonts")
SRC = "https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/%s/hinted/ttf/%s-%s.ttf"
CACHE = os.environ.get("THAI_FONT_CACHE", "/tmp/noto-thai")
# GD は GSUB・GPOS を使わないので、上の母音の上に乗る声調記号（.small）と、ป ฝ ฟ ฬ の上で左に寄せる形（.narrow）を
# 私用領域の文字に割り当てる（preview.php の pv_thai() が置き換える）
PUA = {0xF700: "uni0E48.small", 0xF701: "uni0E49.small", 0xF702: "uni0E4A.small", 0xF703: "uni0E4B.small", 0xF704: "uni0E4C.small",
       0xF710: "uni0E48.narrow", 0xF711: "uni0E49.narrow", 0xF712: "uni0E4A.narrow", 0xF713: "uni0E4B.narrow", 0xF714: "uni0E4C.narrow",
       0xF715: "uni0E31.narrow", 0xF716: "uni0E34.narrow", 0xF717: "uni0E35.narrow", 0xF718: "uni0E36.narrow", 0xF719: "uni0E37.narrow",
       0xF71A: "uni0E47.narrow", 0xF71B: "uni0E4D.narrow"}
LATIN = [c for c in range(0x20, 0x7f)] + [ord(c) for c in "×÷−±≤≥≠≈°²³·–—‘’“”…•√π%₂₃"] + [0xa0]


def get(fam, w):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, "%s-%s.ttf" % (fam, w))
    if not os.path.exists(p):
        urllib.request.urlretrieve(SRC % (fam, fam, w), p)
    return p


def sub(path, uni, out, pua=False):
    f = TTFont(path)
    if pua:
        for t in f["cmap"].tables:
            if t.isUnicode():
                t.cmap.update(PUA)
        uni = uni + list(PUA)
    o = subset.Options()
    o.layout_features = ["*"]
    o.name_IDs = ["*"]
    o.notdef_outline = True
    s = subset.Subsetter(o)
    s.populate(unicodes=uni)
    s.subset(f)
    for t in ("GSUB", "GPOS", "GDEF", "vhea", "vmtx", "DSIG"):   # 合わせられない表は外す（GD は使わない）
        if t in f:
            del f[t]
    f.save(out)


def main():
    for w in ("Regular", "Bold"):
        th = os.path.join(CACHE, "th-%s.ttf" % w)
        la = os.path.join(CACHE, "la-%s.ttf" % w)
        sub(get("NotoSansThai", w), list(range(0x0e00, 0x0e80)) + [0x200b], th, pua=True)
        sub(get("NotoSans", w), LATIN, la)
        a, b = TTFont(la), TTFont(th)
        upm = a["head"].unitsPerEm
        assert upm == b["head"].unitsPerEm, (upm, b["head"].unitsPerEm)
        m = Merger()
        font = m.merge([la, th])
        name = font["name"]
        for rec in name.names:
            if rec.nameID in (1, 4, 16):
                rec.string = "Noto Sans Thai UI" + ("" if rec.nameID != 4 else " " + w)
            elif rec.nameID == 6:
                rec.string = "NotoSansThaiUI-" + w
        out = os.path.join(OUT, "NotoSansThaiUI-%s.ttf" % w)
        font.save(out)
        cm = TTFont(out).getBestCmap()
        assert all(c in cm for c in [ord("5"), ord("A"), 0x0e01, 0x0e48] + list(PUA)), out
        print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
