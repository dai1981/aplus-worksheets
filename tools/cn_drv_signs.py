# -*- coding: utf-8 -*-
"""
机动车驾驶人科目一练习（drv.py cn）用的交通标志、信号灯与标线，画在 100 x 100 的框内。
按 GB 5768《道路交通标志和标线》分组：
  W = 警告标志（等边三角形，黄底、黑边、黑图案）
  P = 禁令标志（白底红圈的圆形；停车让行为八角形，减速让行为倒三角形）
  I = 指示标志（蓝底白图案的圆形或长方形）
  G = 指路标志（一般道路蓝底白字，高速公路绿底白字）
中国车辆靠右行驶，环岛内按逆时针方向绕行。
  SIGNS[key]: group, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import pl_drv_signs as PL
import kr_drv_signs as KR
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light, n

RED, BLU, BLK, WHT, GRN = KR.RED, KR.BLU, KR.BLK, KR.WHT, "#00703c"
ring, bcirc, bsq = KR.ring, KR.bcirc, KR.bsq

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def white(f):
    """warning signs in Taiwan: white inside the red triangle"""
    return lambda: f().replace("#ffd200", WHT).replace("#ffc20e", WHT)


def pl(k):
    return PL.SIGNS[k]["draw"]


def plw(k):
    return white(pl(k))


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def mirror(f):
    return lambda: "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % f()


def wtri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 20), (84, 81), (16, 81)], WHT) + inner


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def no_car():
    return ring(rect(26, 40, 48, 18, BLK, r=5) + rect(32, 32, 36, 12, BLK, r=4) + circ(36, 62, 6, BLK) + circ(64, 62, 6, BLK)
                + path("M20 20L80 80", RED, 7))


def no_horn():
    return ring(poly([(28, 42), (40, 42), (60, 28), (60, 72), (40, 58), (28, 58)], BLK) + path("M20 20L80 80", RED, 7))


def stop():
    return octagon() + T(50, 66, "停", 46, WHT)


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 75)], WHT) + T(50, 50, "让", 28, BLK)


def slow():
    return wtri(T(50, 76, "慢", 36, BLK))


def min_speed(v):
    return lambda: bcirc(T(50, 62, str(v), 34, WHT))


def keep_right():
    return bcirc(arrow("M34 30L62 66", (68, 74), 52, 8, 16, WHT))


def hospital():
    return bsq(rect(26, 22, 48, 56, WHT, r=4) + T(50, 66, "H", 42, BLU))


def fuel():
    return bsq(rect(28, 26, 30, 52, WHT, r=3) + rect(33, 32, 20, 14, BLU, r=1) + path("M58 40H66V66", WHT, 4) + rect(22, 76, 42, 6, WHT, r=1))


def bus_stop():
    return bsq(rect(22, 30, 56, 36, WHT, r=6) + rect(28, 36, 44, 12, BLU, r=2) + circ(34, 68, 6, WHT) + circ(66, 68, 6, WHT))


def u_ok():
    return bsq(path("M64 82V44Q64 26 48 26Q32 26 32 44V60", WHT, 7) + poly([(22, 58), (42, 58), (32, 74)], WHT))


def freeway(end=False):
    g = rect(6, 6, 88, 88, GRN, WHT, 2, 6) + path("M34 86L44 26M66 86L56 26", WHT, 5) + path("M50 82V72M50 62V52M50 42V34", WHT, 3)
    g += T(50, 22, "高速", 14, WHT)
    if end:
        g += path("M14 86L86 14", RED, 7)
    return g


def place():
    return rect(4, 22, 92, 56, BLU, WHT, 2, 5) + T(42, 47, "苏州", 18, WHT) + T(42, 69, "25 km", 13, WHT) + arrow("M72 60V36", (72, 28), 270, 5, 12, WHT)


def lane_dir():
    return bsq(arrow("M30 82V40", (30, 28), 270, 7, 14, WHT) + arrow("M50 82V40", (50, 28), 270, 7, 14, WHT)
               + path("M70 82V54Q70 40 80 40", WHT, 6) + poly([(78, 30), (78, 50), (92, 40)], WHT))


def rockfall():
    return wtri(poly([(30, 78), (44, 40), (52, 78)], BLK) + circ(62, 50, 5, BLK) + circ(68, 64, 4, BLK) + circ(60, 72, 4, BLK))


def wind():
    return wtri(path("M30 50H58Q66 50 66 44Q66 38 60 38", BLK, 5) + path("M28 62H66Q74 62 74 68Q74 74 68 74", BLK, 5))


def tee():
    return wtri(path("M50 80V50", BLK, 9) + path("M24 48H76", BLK, 9))


# ---------------------------------------------------------------- W: 警告标志（黄底、黑边、黑图案的等边三角形）
S("right-bend", "W", "向右急弯路", "前方道路向右急转弯", "提前减速，靠右行驶，不可越过中心线。", plw("zakret-prawo"))
S("left-bend", "W", "向左急弯路", "前方道路向左急转弯", "提前减速，不可驶入对向车道。", mirror(plw("zakret-prawo")))
S("winding", "W", "连续弯路", "前方有连续的弯道", "减速慢行，全程保持在自己的车道。", plw("zakrety-lewo"))
S("crossroad", "W", "十字交叉", "前方有十字交叉路口", "减速，注意两侧车辆与行人。", white(lambda: KR.plus_x()))
S("t-junction", "W", "T 形交叉", "前方道路成 T 形相交", "减速，准备左转或右转并注意横向来车。", tee)
S("roundabout-w", "W", "环形交叉", "前方有环形交叉路口", "减速，准备让已在环岛内的车辆先行。", plw("rondo-a"))
S("signals-w", "W", "注意信号灯", "前方路口设有交通信号灯", "减速，准备按信号灯停车。", plw("sygnaly-a"))
S("rail-gate", "W", "有人看守铁路道口", "前方有设栏杆、有人看守的铁路道口", "减速；栏杆放下或警报响时必须停车。", plw("przejazd-zapory"))
S("rail-nogate", "W", "无人看守铁路道口", "前方有没有栏杆、无人看守的铁路道口", "减速，停车看清左右没有火车再通过。", plw("przejazd-bez"))
S("two-way", "W", "双向交通", "前方由单向行驶变为双向行驶", "靠右行驶，注意对向来车。", white(lambda: KR.two_way()))
S("down-hill", "W", "下陡坡", "前方有陡下坡", "提前换低速挡，利用发动机制动控制车速。", plw("zjazd"))
S("up-hill", "W", "上陡坡", "前方有陡上坡", "提前换挡，与前车保持较长的距离。", plw("podjazd"))
S("bumpy", "W", "路面不平", "前方路面高低不平", "减速慢行，握稳转向盘。", plw("nierowna"))
S("slippery", "W", "易滑", "前方路面容易打滑", "减速，避免紧急制动、急转弯与猛加油。", plw("sliska"))
S("narrow", "W", "两侧变窄", "前方道路两侧变窄", "减速，注意对向来车，必要时礼让。", plw("zwezenie"))
S("works", "W", "施工", "前方道路正在施工", "减速慢行，注意施工人员与机械。", plw("roboty"))
S("pedestrians-w", "W", "注意行人", "前方常有行人横过道路", "减速，准备停车让行人先行。", plw("piesi-a"))
S("children", "W", "注意儿童", "前方是学校、幼儿园等儿童经常出入的地方", "减速慢行，随时准备停车。", plw("dzieci"))
S("cyclists-w", "W", "注意非机动车", "前方经常有非机动车横过或出入", "注意非机动车，超越时保持足够的横向间距。", plw("rowerzysci"))
S("animals", "W", "注意牲畜", "前方可能有牲畜出没或横过道路", "减速，不要鸣喇叭惊吓牲畜。", plw("zwierzeta"))
S("tunnel-w", "W", "隧道", "前方有隧道", "进入隧道前开启前照灯并减速。", white(lambda: KR.tunnel()))
S("rockfall", "W", "注意落石", "前方路段可能有落石", "注意上方和路面的落石，不要在此停车。", rockfall)
S("wind", "W", "注意横风", "前方路段经常有强烈的横风", "握稳转向盘，减速行驶。", wind)
S("slow", "W", "慢行", "前方路段应当减速慢行", "降低车速，做好随时停车的准备。", slow)
S("danger", "W", "注意危险", "前方有其他危险情况", "减速，注意辅助标志说明的危险。", plw("inne"))

# ---------------------------------------------------------------- P: 禁令标志（白底红圈；停车让行为八角形，减速让行为倒三角形）
S("stop", "P", "停车让行", "车辆必须在停止线以外停车瞭望，确认安全后才能通行", "完全停车，看清路口情况后再起步。", stop)
S("give-way", "P", "减速让行", "车辆应当减速或停车，让干路车辆先行", "减速，必要时停车，让干路车辆先行。", give_way)
S("no-entry", "P", "禁止驶入", "禁止一切车辆从这个方向驶入", "不能驶入，改走其他道路。", uk("no-entry"))
S("no-vehicles", "P", "禁止通行", "禁止一切车辆和行人通行", "不能驶入这个路段。", de("verbot-fahrzeuge"))
S("no-cars", "P", "禁止小型客车驶入", "禁止小型客车驶入", "不能开小型客车驶入这个路段。", no_car)
S("no-left", "P", "禁止向左转弯", "禁止车辆向左转弯", "不能在这里左转。", uk("no-left-turn"))
S("no-right", "P", "禁止向右转弯", "禁止车辆向右转弯", "不能在这里右转。", uk("no-right-turn"))
S("no-u-turn", "P", "禁止掉头", "禁止车辆掉头", "不能在这里掉头。", uk("no-u-turn"))
S("no-overtaking", "P", "禁止超车", "禁止车辆超越同向行驶的前车", "跟在前车后方，直到禁止超车的路段结束。", de("ueberholverbot"))
S("no-horn", "P", "禁止鸣喇叭", "禁止车辆鸣喇叭", "这个路段不能鸣喇叭。", no_horn)
for v in (40, 50, 60, 70):
    S("max-%d" % v, "P", "限制速度 %d 公里/小时" % v, "车辆的最高时速不得超过 %d 公里" % v,
      "时速不超过 %d 公里；路况不好时要更慢。" % v, speed(v))
S("no-stopping", "P", "禁止停车", "禁止临时停车，也禁止长时停车", "不能停车，连短暂上下人员也不可以。", uk("no-stopping"))
S("no-parking", "P", "禁止长时停车", "禁止长时停车，但可以临时停车", "不能长时停车；可以短暂停车上下人员。", uk("no-waiting"))
S("no-pedestrians", "P", "禁止行人通行", "禁止行人通行", "行人改走其他路线。", uk("no-pedestrians"))

# ---------------------------------------------------------------- I: 指示标志（蓝底白图案）
S("straight-only", "I", "直行", "车辆只准直行", "直行，不能左转或右转。", pl("nakaz-prosto"))
S("right-only", "I", "向右转弯", "车辆只准向右转弯", "在这里右转。", pl("nakaz-prawo"))
S("left-only", "I", "向左转弯", "车辆只准向左转弯", "在这里左转。", mirror(pl("nakaz-prawo")))
S("keep-right", "I", "靠右侧道路行驶", "车辆只准靠右侧道路行驶", "从分隔带或障碍物的右侧通过。", keep_right)
S("roundabout-p", "I", "环岛行驶", "车辆只准按箭头方向环岛行驶", "按箭头方向绕行，并让已在环岛内的车辆先行。", pl("ruch-okrezny"))
S("pedestrian-only", "I", "步行", "这里只准行人通行", "不能开车驶入。", pl("droga-pieszych"))
S("min-60", "I", "最低限速 60 公里/小时", "在路况允许时，车辆的时速不得低于 60 公里", "路况允许时，车速保持在每小时 60 公里以上。", min_speed(60))
S("one-way", "I", "单行路", "车辆只准按箭头方向单向行驶", "只能按箭头方向行驶。", pl("jednokierunkowa"))
S("crosswalk-g", "I", "人行横道", "这里是人行横道", "遇到行人通过时，必须停车让行。", pl("przejscie"))
S("lane-dir", "I", "车道行驶方向", "指示每条车道可以行驶的方向", "按照要去的方向提前进入相应的车道。", lane_dir)
S("u-turn-ok", "I", "允许掉头", "这里允许车辆掉头", "确认前后安全后再掉头。", u_ok)

# ---------------------------------------------------------------- G: 指路标志（一般道路蓝底白字，高速公路绿底白字）
S("parking", "G", "停车场", "附近有停车场", "需要停车时，按指示进入停车场。", pl("parking"))
S("dead-end", "G", "此路不通", "前方道路不能通行", "没有必要时不要驶入。", pl("bez-przejazdu"))
S("freeway", "G", "高速公路起点", "从这里开始是高速公路，按照高速公路的规定行驶", "按限速行驶，不能掉头、倒车或随意停车。", lambda: freeway())
S("freeway-end", "G", "高速公路终点", "高速公路到这里结束", "减速，准备进入一般道路。", lambda: freeway(True))
S("hospital", "G", "医院", "附近有医院", "放慢车速，不要鸣喇叭。", hospital)
S("fuel", "G", "加油站", "附近有加油站", "需要加油时按指示前往。", fuel)
S("bus-stop", "G", "公交车站", "这里是公共汽车站", "公交车站及其 30 米以内，除公交车外不能停车。", bus_stop)
S("place", "G", "地点方向", "指示前往地点的方向和距离", "按指示的方向行驶。", place)

GROUP_NAMES = {"W": "警告标志", "P": "禁令标志", "I": "指示标志", "G": "指路标志"}


import re as _re


def sign(key):
    g = SIGNS[key]["draw"]()
    if SIGNS[key]["group"] == "W":
        # 中国的警告标志：黄底、黑边、黑图案
        g = _re.sub(r"^(<polygon[^>]*?fill=')#c8102e(')", r"\1#111\2", g, count=1)
        g = _re.sub(r"^(<polygon[^>]*?/>)(<polygon[^>]*?fill=')#fff(')", r"\1\2#ffd200\3", g, count=1)
    return g


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='交通标志'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='A 到 D 四个交通标志' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- 信号灯 ----------
LIGHTS = [
    ("red", ["on", None, None], "红灯", "直行和左转的车辆在停止线以外停车；右转的车辆在不妨碍被放行的车辆和行人时可以通行。"),
    ("yellow", [None, "on", None], "黄灯", "已越过停止线的车辆可以继续通行；没有越过停止线的车辆应当停在停止线以外。"),
    ("green", [None, None, "on"], "绿灯", "准许车辆通行；转弯的车辆不得妨碍被放行的直行车辆和行人。"),
    ("flash-yellow", [None, "flash", None], "闪光警告信号灯（黄灯持续闪烁）", "注意瞭望，确认安全后通过。"),
]


def light_svg(states):
    st = ["on" if s == "flash" else s for s in states]
    fl = "flash" in states
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='机动车信号灯'>%s</svg></div>" % light(st, fl)


# ---------- 中央的标线（黄色；蓝色车在右侧车道往上行驶）----------
YL = "#f2c200"
CENTRE = {
    "dashed": ("黄色虚线（中心线）", "B", True),
    "solid": ("黄色单实线（中心线）", "S", False),
    "double": ("双黄实线（中心线）", "SS", False),
    "dash-solid": ("黄色虚实线，靠我方是虚线", "BS", True),
    "solid-dash": ("黄色虚实线，靠我方是实线", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, YL, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, YL)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='由上往下看的道路与中央标线'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
