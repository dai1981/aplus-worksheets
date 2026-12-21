# -*- coding: utf-8 -*-
"""机动车驾驶人科目一练习（drv.py cn）的图片题：标志、信号灯、标线。"""
from sci_common import item
import cn_drv_signs as S
from us_dmv import near

KINDS = ["警告标志", "禁令标志", "指示标志", "指路标志"]
LET = "ABCD"


def dot(t):
    t = t.strip()
    return t if t[-1:] in "。？！" else t + "。"


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "「%s」标志" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["这个标志是什么意思？", "这个标志告诉驾驶人什么？", "图中的标志表示什么？"])
        return item(S.one(k) + q, a, w, "这是%s：%s。" % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["看到这个标志，驾驶人应该怎么做？", "遇到这个标志，正确的做法是什么？", "依照这个标志，驾驶人应该如何行驶？"])
        return item(S.one(k) + q, a, w, "%s表示%s。所以：%s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["这个标志叫什么？", "图中是哪一个标志？"]), a, w,
                    "这是%s，表示%s。" % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "这个标志属于哪一类？", a, w,
                    "%s属于%s。警告标志是黄底黑边的等边三角形；禁令标志多为白底红圈的圆形，另有八角形的「停」与倒三角形的「让」；"
                    "指示标志是蓝底白图案；指路标志在一般道路上是蓝底白字，在高速公路上是绿底白字。" % (nm(k), a))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("哪一个标志的意思是「%s」？%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i],
                  [x for x in LET if x != LET[i]],
                  "答案是 %s：%s。其他：%s。" % (LET[i], nm(k), "；".join("%s 是%s" % (LET[j], nm(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("哪一个是「%s」？%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "答案是 %s：%s属于%s。%s" % (LET[i], nm(k), kk, "".join("%s：%s。" % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1：%s；2：%s" % (ma, mb)
        w = ["1：%s；2：%s" % (mb, ma), "1：%s；2：%s" % (ma, o1), "1：%s；2：%s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='两个交通标志' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("标志 1 和标志 2 的名称依序是什么？" + svg, ans, w,
                  "标志 1 是%s，表示%s。标志 2 是%s，表示%s。" % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("黄底黑边的等边三角形", "警告标志，提醒前方有危险或需要注意的情况"),
          ("白底红圈的圆形", "禁令标志，禁止或限制车辆、行人的某种交通行为"),
          ("蓝底白色图案的圆形", "指示标志，指示车辆、行人应当遵守的行进方向"),
          ("绿底白字的长方形", "高速公路的指路标志，提供方向、地点和距离的信息"),
          ("红底白字「停」的八角形", "停车让行标志，必须在停止线以外停车瞭望"),
          ("白底红边的倒三角形，写着「让」", "减速让行标志，应当减速或停车，让干路车辆先行")]
MARKS = [("黄色虚线（中心线）", "分隔对向车道，在确保安全时可以越线超车或转弯"),
         ("双黄实线（中心线）", "分隔对向车道，禁止跨越和压线"),
         ("白色虚线（车道分界线）", "分隔同向车道，在确保安全时可以变更车道"),
         ("白色实线（车道分界线）", "分隔同向车道，禁止跨越变更车道"),
         ("路口前横划的白色实线（停止线）", "车辆等候放行或停车让行时，应当停在这条线以外"),
         ("路边的黄色实线（禁止停车线）", "禁止临时停车，也禁止长时停车"),
         ("路边的黄色虚线（禁止长时停车线）", "禁止长时停车，但可以临时停车"),
         ("黄色网状线", "禁止以任何原因停车，前方拥堵时不要驶入")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [x[1] for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("%s的标志是哪一种？" % s, m, w[:3], "%s是%s。" % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("下列哪一种外形是「%s」？" % m, s, w[:3], "%s：外形是%s。" % (m, s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("%s是什么意思？" % s, m, w[:3], "%s：%s。" % (s, m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("哪一种标线的意思是「%s」？" % m, s, w[:3], "%s：%s。" % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key and x[3] != act] + ["加速抢在信号灯变换前通过路口。",
                                                                              "连续鸣喇叭提醒行人后继续前进。"], act)
        return item(S.light_svg(st) + "信号灯亮起如图。驾驶人应该怎么做？", act, w,
                    "图中是%s：%s" % (nmz, act))
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "图中亮的是哪一种信号灯？", nmz, w[:3], "图中是%s：%s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "可以，在对向没有来车且安全时" if ok else "不可以"
    w = ["不可以", "可以，在对向没有来车且安全时", "可以，只要鸣喇叭两响", "可以，只要打开危险报警闪光灯"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "蓝色车跟在一辆慢速货车后面，道路中央是%s。蓝色车可以跨越这条线超车吗？" % S.CENTRE[k][0], a, w,
                "虚线在安全时可以跨越；实线不可跨越。虚实线要看靠自己这一侧是虚线还是实线。")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "蓝色车在右侧车道往上行驶。道路中央是哪一种标线？", a, w[:3],
                "图中是%s。%s" % (a, "安全时可以跨越。" if S.may_cross(k) else "不可以跨越。"))


SEQ = ["绿灯", "黄灯", "红灯"]


def sequence(R, lv):
    i = R.randrange(3)
    a = SEQ[(i + 1) % 3]
    w = [x for x in SEQ if x != a] + ["黄灯持续闪烁"]
    return item("三色信号灯现在是%s，接下来通常会变成什么灯？" % SEQ[i], a, w,
                "一般的顺序是：绿灯 → 黄灯 → 红灯 → 绿灯。")
