# -*- coding: utf-8 -*-
"""
汽車駕照筆試練習（drv.py tw）用的交通標誌、號誌與標線，畫在 100 x 100 的框內。
依《道路交通標誌標線號誌設置規則》分組：
  W = 警告標誌（正三角形，紅邊、白底、黑色圖案）
  P = 禁制標誌（含遵行、禁止、限制標誌：圓形紅邊白底、藍底圓形、八角形「停」、倒三角形「讓」）
  G = 指示標誌（方形或長方形，藍底或綠底）
臺灣車輛靠右行駛，圓環內依逆時針方向繞行。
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
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 75)], WHT) + T(50, 50, "讓", 28, BLK)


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
    g += T(50, 22, "國道", 14, WHT)
    if end:
        g += path("M14 86L86 14", RED, 7)
    return g


def place():
    return rect(4, 22, 92, 56, GRN, WHT, 2, 5) + T(42, 47, "臺中", 18, WHT) + T(42, 69, "25 公里", 13, WHT) + arrow("M72 60V36", (72, 28), 270, 5, 12, WHT)


def lane_dir():
    return bsq(arrow("M30 82V40", (30, 28), 270, 7, 14, WHT) + arrow("M50 82V40", (50, 28), 270, 7, 14, WHT)
               + path("M70 82V54Q70 40 80 40", WHT, 6) + poly([(78, 30), (78, 50), (92, 40)], WHT))


def rockfall():
    return wtri(poly([(30, 78), (44, 40), (52, 78)], BLK) + circ(62, 50, 5, BLK) + circ(68, 64, 4, BLK) + circ(60, 72, 4, BLK))


def wind():
    return wtri(path("M30 50H58Q66 50 66 44Q66 38 60 38", BLK, 5) + path("M28 62H66Q74 62 74 68Q74 74 68 74", BLK, 5))


def tee():
    return wtri(path("M50 80V50", BLK, 9) + path("M24 48H76", BLK, 9))


# ---------------------------------------------------------------- W: 警告標誌
S("right-bend", "W", "右彎", "前方道路向右彎曲", "提前減速，靠右行駛，不可跨越分向線。", plw("zakret-prawo"))
S("left-bend", "W", "左彎", "前方道路向左彎曲", "提前減速，不可駛入對向車道。", mirror(plw("zakret-prawo")))
S("winding", "W", "連續彎路", "前方有連續的彎道", "減速慢行，全程保持在自己的車道。", plw("zakrety-lewo"))
S("crossroad", "W", "叉路（十字路口）", "前方有交岔路口", "減速，注意兩側車輛與行人。", white(lambda: KR.plus_x()))
S("t-junction", "W", "T 字路口", "前方道路成 T 字形相交", "減速，準備左轉或右轉並注意橫向來車。", tee)
S("roundabout-w", "W", "圓環", "前方有圓環", "減速，準備讓已進入圓環的車輛先行。", plw("rondo-a"))
S("signals-w", "W", "注意號誌", "前方路口設有行車管制號誌", "減速，準備依號誌停車。", plw("sygnaly-a"))
S("rail-gate", "W", "有柵門鐵路平交道", "前方有設柵門的鐵路平交道", "減速；柵門放下或警鈴響時必須停車。", plw("przejazd-zapory"))
S("rail-nogate", "W", "無柵門鐵路平交道", "前方有未設柵門的鐵路平交道", "減速，停車看清左右沒有火車再通過。", plw("przejazd-bez"))
S("two-way", "W", "雙向道", "前方由單向道變成雙向行駛", "靠右行駛，注意對向來車。", white(lambda: KR.two_way()))
S("down-hill", "W", "下坡", "前方有陡下坡", "提前換低速檔，利用引擎煞車控制車速。", plw("zjazd"))
S("up-hill", "W", "上坡", "前方有陡上坡", "提前換檔，與前車保持較長距離。", plw("podjazd"))
S("bumpy", "W", "路面顛簸", "前方路面高低不平", "減速慢行，握穩方向盤。", plw("nierowna"))
S("slippery", "W", "路滑", "前方路面容易打滑", "減速，避免急煞車、急轉彎與猛加油。", plw("sliska"))
S("narrow", "W", "路窄", "前方道路兩側變窄", "減速，注意對向來車，必要時禮讓。", plw("zwezenie"))
S("works", "W", "道路施工", "前方道路正在施工", "減速慢行，注意工作人員與施工機具。", plw("roboty"))
S("pedestrians-w", "W", "注意行人", "前方常有行人穿越道路", "減速，準備停車讓行人先行。", plw("piesi-a"))
S("children", "W", "當心兒童", "前方是學校、幼兒園等兒童常出入的地方", "減速慢行，隨時準備停車。", plw("dzieci"))
S("cyclists-w", "W", "注意自行車", "前方常有自行車出入或穿越", "注意自行車，超越時保持足夠間隔。", plw("rowerzysci"))
S("animals", "W", "注意動物", "前方可能有動物出沒或穿越道路", "減速，不可按喇叭驚嚇動物。", plw("zwierzeta"))
S("tunnel-w", "W", "隧道", "前方有隧道", "進入隧道前開啟頭燈並減速。", white(lambda: KR.tunnel()))
S("rockfall", "W", "注意落石", "前方路段可能有落石", "注意上方與路面的落石，不要在此停車。", rockfall)
S("wind", "W", "注意強風", "前方路段常有強烈側風", "握穩方向盤，減速行駛。", wind)
S("slow", "W", "慢行", "前方路段應減速慢行", "降低車速，作隨時停車的準備。", slow)
S("danger", "W", "注意危險", "前方有其他危險狀況", "減速，注意輔助標誌說明的危險。", plw("inne"))

# ---------------------------------------------------------------- P: 禁制標誌（遵行、禁止、限制）
S("stop", "P", "停車再開", "車輛必須在停止線前完全停車，確認安全後才可通過", "完全停車，看清楚路口狀況後再起步。", stop)
S("give-way", "P", "讓路", "車輛應減速慢行，讓幹道車輛或行人先行", "減速，必要時停車，讓幹道車輛先行。", give_way)
S("no-entry", "P", "禁止進入", "禁止車輛由標誌設置的方向進入", "不可駛入，改走其他道路。", uk("no-entry"))
S("no-vehicles", "P", "禁止通行", "禁止一切車輛（緊急任務車輛除外）通行", "不可駛入此路段。", de("verbot-fahrzeuge"))
S("no-cars", "P", "禁止汽車進入", "禁止汽車進入", "不可開汽車進入此路段。", no_car)
S("no-left", "P", "禁止左轉", "禁止車輛左轉", "不可在此左轉。", uk("no-left-turn"))
S("no-right", "P", "禁止右轉", "禁止車輛右轉", "不可在此右轉。", uk("no-right-turn"))
S("no-u-turn", "P", "禁止迴車", "禁止車輛迴車", "不可在此迴車。", uk("no-u-turn"))
S("no-overtaking", "P", "禁止超車", "禁止車輛超越同向前車", "跟在前車後方，直到禁止超車路段結束。", de("ueberholverbot"))
S("no-horn", "P", "禁止按鳴喇叭", "禁止按鳴喇叭", "此路段不可按喇叭。", no_horn)
for v in (40, 50, 60, 70):
    S("max-%d" % v, "P", "最高速限 %d 公里" % v, "行車時速不得超過 %d 公里" % v,
      "時速不超過 %d 公里；路況不好時要更慢。" % v, speed(v))
S("min-60", "P", "最低速限 60 公里", "路況許可時，行車時速不得低於 60 公里", "路況許可時，車速保持在時速 60 公里以上。", min_speed(60))
S("no-stopping", "P", "禁止臨時停車", "禁止臨時停車，也禁止停車", "不可停下來，連短暫上下客也不可以。", uk("no-stopping"))
S("no-parking", "P", "禁止停車", "禁止停車，但可以臨時停車", "不可停車；可短暫臨時停車上下客。", uk("no-waiting"))
S("no-pedestrians", "P", "禁止行人通行", "禁止行人通行", "行人改走其他路線。", uk("no-pedestrians"))
S("straight-only", "P", "遵行方向：直行", "車輛只准直行", "直行，不可左轉或右轉。", pl("nakaz-prosto"))
S("right-only", "P", "遵行方向：右轉", "車輛只准右轉", "在此右轉。", pl("nakaz-prawo"))
S("left-only", "P", "遵行方向：左轉", "車輛只准左轉", "在此左轉。", mirror(pl("nakaz-prawo")))
S("keep-right", "P", "靠右行駛", "車輛應靠右側通過障礙物或分隔島", "從分隔島或障礙物的右側通過。", keep_right)
S("roundabout-p", "P", "圓環遵行方向", "車輛應依箭頭方向繞行圓環", "依箭頭方向繞行，並讓已在圓環內的車輛先行。", pl("ruch-okrezny"))
S("pedestrian-only", "P", "行人專用", "只准行人通行", "不可開車駛入。", pl("droga-pieszych"))

# ---------------------------------------------------------------- G: 指示標誌
S("one-way", "G", "單行道", "車輛只准依箭頭方向單向行駛", "只能依箭頭方向行駛。", pl("jednokierunkowa"))
S("crosswalk-g", "G", "行人穿越道", "此處是行人穿越道", "遇有行人穿越時，必須暫停讓行人先行。", pl("przejscie"))
S("parking", "G", "停車場", "附近有停車場或可以停車的地方", "需要停車時，依指示進入停車場。", pl("parking"))
S("dead-end", "G", "此路不通", "前方道路沒有出口", "非必要不要駛入。", pl("bez-przejazdu"))
S("freeway", "G", "高速公路起點", "由此進入高速公路，適用高速公路的行車規定", "依速限行駛，不可迴車、倒車或任意停車。", lambda: freeway())
S("freeway-end", "G", "高速公路終點", "高速公路到此結束", "減速，準備進入一般道路。", lambda: freeway(True))
S("hospital", "G", "醫院", "附近有醫院", "放慢車速，不要按喇叭。", hospital)
S("fuel", "G", "加油站", "附近有加油站", "需要加油時依指示前往。", fuel)
S("bus-stop", "G", "公車停靠站", "這裡是公車停靠站", "不可在公車停靠站附近臨時停車或停車。", bus_stop)
S("u-turn-ok", "G", "迴車道", "此處設有迴車道，可以迴車", "確認前後安全後再迴車。", u_ok)
S("lane-dir", "G", "車道指示", "指示每一車道可以行駛的方向", "依要去的方向提早選好車道。", lane_dir)
S("place", "G", "地名方向指示", "指示前往地點的方向與距離", "依指示的方向行駛。", place)

GROUP_NAMES = {"W": "警告標誌", "P": "禁制標誌", "G": "指示標誌"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='交通標誌'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='A 到 D 四個交通標誌' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- 號誌 ----------
LIGHTS = [
    ("red", ["on", None, None], "圓形紅燈", "車輛必須在停止線前停車，不可右轉（除非有允許紅燈右轉的標誌）。"),
    ("yellow", [None, "on", None], "圓形黃燈", "表示紅燈即將出現；未進入路口的車輛應停在停止線前，已進入的車輛應迅速通過。"),
    ("green", [None, None, "on"], "圓形綠燈", "車輛可以通行；轉彎時要讓直行車與行人先行。"),
    ("flash-yellow", [None, "flash", None], "閃光黃燈", "車輛應減速接近，注意安全，小心通過。"),
    ("flash-red", ["flash", None, None], "閃光紅燈", "車輛應停車再開，確認安全後才可通過。"),
]


def light_svg(states):
    st = ["on" if s == "flash" else s for s in states]
    fl = "flash" in states
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='行車管制號誌'>%s</svg></div>" % light(st, fl)


# ---------- 中央的標線（黃色；藍色車在右側車道往上行駛）----------
YL = "#f2c200"
CENTRE = {
    "dashed": ("黃色虛線（行車分向線）", "B", True),
    "solid": ("黃色單實線（分向限制線）", "S", False),
    "double": ("雙黃實線（分向限制線）", "SS", False),
    "dash-solid": ("黃色虛實線，靠我方是虛線", "BS", True),
    "solid-dash": ("黃色虛實線，靠我方是實線", "SB", False),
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
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='由上往下看的道路與中央標線'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
