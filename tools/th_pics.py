# -*- coding: utf-8 -*-
"""ประถมศึกษาตอนต้น（ป.1–ป.3）の絵：k_pics・tw_pics の絵をタイ語の aria-label で使う"""
import re
import k_pics as K
from ws_common import svg_wrap, text, fig, INK, GREEN, RED, FILL
from th_common import ri, ch, num

KIND = {"apple": ("แอปเปิล", "ผล"), "star": ("ดาว", "ดวง"), "ball": ("ลูกบอล", "ลูก"), "button": ("กระดุม", "เม็ด"),
        "fish": ("ปลา", "ตัว"), "flower": ("ดอกไม้", "ดอก"), "heart": ("รูปหัวใจ", "ดวง"), "duck": ("เป็ด", "ตัว"),
        "cup": ("แก้วน้ำ", "ใบ"), "bug": ("เต่าทอง", "ตัว")}
KINDS = list(KIND)
SHAPE = {"circle": "รูปวงกลม", "square": "รูปสี่เหลี่ยมจัตุรัส", "rectangle": "รูปสี่เหลี่ยมผืนผ้า", "triangle": "รูปสามเหลี่ยม", "hexagon": "รูปหกเหลี่ยม"}
SOLID = {"sphere": "ทรงกลม", "cube": "ทรงสี่เหลี่ยมมุมฉาก", "cylinder": "ทรงกระบอก", "cone": "กรวย"}
COLORS = {"red": "สีแดง", "blue": "สีน้ำเงิน", "yellow": "สีเหลือง", "green": "สีเขียว"}


def nm(kind):
    return KIND[kind][0]


def cl(kind):
    return KIND[kind][1]


def kind():
    return ch(KINDS)


def th(svg, label, lg=False):
    svg = re.sub(r"aria-label='[^']*'", "aria-label='%s'" % label, svg, count=1)
    if lg:
        svg = svg.replace("<svg ", "<svg data-pf='lg' ", 1)
    return fig(svg)


def row(n, k, per_row=10):
    return th(K.row_svg(n, k, per_row), "%s %d %s" % (nm(k), n, cl(k)))


def scatter(n, k, seed):
    return th(K.scatter_svg(n, k, seed), nm(k))


def groups(gs):
    return th(K.groups_svg(gs), "ของสองกลุ่ม")


def crossed(n, k, x):
    return th(K.crossed_row_svg(n, k, x), "%s %d %s ขีดฆ่า %d %s" % (nm(k), n, cl(k), x, cl(k)))


def tenframe(n, frames=None):
    return th(K.tenframe_svg(n, frames), "ตารางสิบช่อง")


def rods(t, o):
    return th(K.rods_svg(t, o), "%d สิบ %d หน่วย" % (t, o))


def numline(lo, hi, marks=None, sp=40):
    return th(K.number_line_svg(lo, hi, marks, sp), "เส้นจำนวน")


def hops(start, hs, lo=0, hi=10, sp=40):
    return th(K.hop_line_svg(start, hs, lo, hi, sp), "เส้นจำนวน")


def towers(hs, labels=None):
    return th(K.towers_svg(hs, labels or ["ก", "ข", "ค", "ง"][:len(hs)]), "ตึกลูกบาศก์")


def pencils(lengths, labels=None, unit=34):
    return th(K.pencils_svg(lengths, labels or ["ก", "ข", "ค", "ง"][:len(lengths)], unit), "ดินสอ")


def balance(left, right, tilt):
    return th(K.balance_svg(left, right, tilt), "เครื่องชั่งสองแขน")


def one_shape(k, color, rot=0):
    return th(K.one_shape_svg(k, color, 40, rot), SHAPE[k])


def one_solid(k, color):
    return th(K.one_solid_svg(k, color), SOLID[k])


def lettered(items):
    """items: [('flat'|'solid', kind, color, rot)] with ก ข ค ง"""
    sp = 100
    s = []
    for i, (t, k, col, rot) in enumerate(items):
        cx = 8 + sp / 2 + i * sp
        s.append(K.shape_rot(k, cx, 50, 24, col, rot) if t == "flat" else K.solid(k, cx, 50, 24, col))
        s.append(text(cx, 112, "กขคง"[i], 18, col=GREEN))
    return fig(svg_wrap(16 + len(items) * sp, 122, "".join(s), "รูป ก ถึง %s" % "กขคง"[len(items) - 1]).replace("<svg ", "<svg data-pf='lg' ", 1))


def shapes_mix(items, seed):
    return th(K.shapes_mix_svg(items, seed), "รูปหลายสี")


def array(r, c, k):
    return th(K.array_svg(r, c, k), "%s %d แถว แถวละ %d %s" % (nm(k), r, c, cl(k)))


def plates(gs, k):
    return th(K.groups_svg([(n, k) for n in gs]), "แบ่งเป็นกลุ่ม")


def blocks(h, t, o):
    import tw_pics as T
    svg = T.blocks(h, t, o)
    return re.sub(r"aria-label='[^']*'", "aria-label='%d ร้อย %d สิบ %d หน่วย'" % (h, t, o), svg, count=1)


def ruler(n, start, length, label="ดินสอ"):
    import tw_pics as T
    svg = T.ruler(n, start, length)
    return re.sub(r"aria-label='[^']*'", "aria-label='วัด%sด้วยไม้บรรทัด'" % label, svg, count=1)


def frac(kind_, n, k=1):
    import tw_pics as T
    svg = T.frac(kind_, n, k)
    return re.sub(r"aria-label='[^']*'", "aria-label='แบ่ง %d ส่วนเท่ากัน ระบาย %d ส่วน'" % (n, k), svg, count=1)


def pictograph(cats, counts, k, each=1, title=""):
    """แผนภูมิรูปภาพ: แถวละหนึ่งรายการ（each = 1 รูปแทนกี่หน่วย）"""
    lw = 100
    cell = 34
    W = lw + max(counts) // each * cell + 30
    s = []
    if title:
        s.append(text(W / 2, 18, title, 15, weight=700))
    y0 = 30 if title else 8
    for i, (c, n) in enumerate(zip(cats, counts)):
        y = y0 + i * 40
        s.append(text(lw - 8, y + 24, c, 14, anchor="end"))
        s.append(line_(lw, y + 38, W - 10, y + 38))
        for j in range(n // each):
            s.append(K.obj(k, lw + cell / 2 + j * cell, y + 20, 13))
    H = y0 + len(cats) * 40 + (26 if each > 1 else 6)
    if each > 1:
        s.append(text(W - 10, H - 8, "1 รูป แทน %d %s" % (each, cl(k)), 13, anchor="end", col=RED))
    return fig(svg_wrap(max(W, 260), H, "".join(s), "แผนภูมิรูปภาพ").replace("<svg ", "<svg data-pf='lg' ", 1))


def line_(x1, y1, x2, y2):
    return "<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='#dddddd' stroke-width='1'/>" % (x1, y1, x2, y2)


def cards(items):
    return th(K.cards_svg(items), "บัตรตัวเลข")
