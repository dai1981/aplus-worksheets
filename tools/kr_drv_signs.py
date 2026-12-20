# -*- coding: utf-8 -*-
"""
운전면허 학과시험용 안전표지 (drv.py kr). 100 x 100 칸에 그린다.
도로교통법 시행규칙 [별표 6]의 분류: 주의표지(A, 노란 바탕 빨간 테두리 삼각형), 규제표지(B, 흰 바탕 빨간 테두리 원 / 역삼각형),
지시표지(C, 파란 바탕). 우측통행: 회전교차로는 반시계 방향.
  SIGNS[key]: group, nr, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import pl_drv_signs as PL
from us_dmv_signs import T, poly, rect, circ, path, arrow, car, person, n

RED, BLU, BLK, WHT, YEL = "#c8102e", "#0055a5", "#111", "#fff", "#ffc20e"
GRY = "#555"

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def pl(k):
    return PL.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def mirror(f):
    return lambda: "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % f()


def ytri(inner=""):
    return poly([(50, 4), (97, 89), (3, 89)], RED, WHT, 1) + poly([(50, 20), (84, 81), (16, 81)], YEL) + inner


def ring(inner=""):
    return circ(50, 50, 48, RED) + circ(50, 50, 38, WHT) + inner


def bcirc(inner=""):
    return circ(50, 50, 48, BLU, WHT, 1.5) + inner


def bsq(inner=""):
    return rect(6, 6, 88, 88, BLU, WHT, 2, 6) + inner


def inv(fill=WHT, inner=""):
    if fill == RED:
        return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + inner
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 75)], WHT) + inner


# ---------------------------------------------------------------- 그림
def plus_x():
    return ytri(path("M50 36V76M32 58H68", BLK, 8))


def t_x():
    return ytri(path("M50 76V50M32 50H68", BLK, 8))


def two_way():
    return ytri(arrow("M42 76V46", (42, 38), 270, 6, 12) + arrow("M58 40V70", (58, 78), 90, 6, 12))


def hump():
    return ytri(path("M22 72H36Q50 52 64 72H78", BLK, 6))


def tunnel():
    return ytri(path("M28 78V58Q50 30 72 58V78", BLK, 6) + path("M40 78V62Q50 48 60 62V78", BLK, 3))


def text_ring(a, b=None, size=15):
    if b:
        return lambda: ring(T(50, 46, a, size) + T(50, 66, b, size))
    return lambda: ring(T(50, 57, a, size))


def no_entry():
    return ring(rect(16, 43, 68, 14, RED, r=1) + T(50, 36, "진입", 13) + T(50, 76, "금지", 13))


def no_straight():
    return ring(arrow("M50 78V36", (50, 24), 270, 9, 18) + path("M22 22L78 78", RED, 7))


def no_park():
    return ring(T(50, 66, "P", 46) + path("M24 24L76 76", RED, 7))


def no_stop():
    return ring(path("M26 26L74 74M74 26L26 74", RED, 7))


def speed(v):
    return lambda: ring(T(50, 63, str(v), 34 if v < 100 else 28))


def min_speed(v):
    return lambda: bcirc(T(50, 60, str(v), 32, WHT) + path("M28 70H72", WHT, 5))


def gap(v):
    return lambda: ring(car(36, 56, 0.8, BLK, WHT) + T(50, 46, "%dm" % v, 22))


def height(v):
    return lambda: ring(poly([(42, 18), (58, 18), (50, 28)], BLK) + poly([(42, 82), (58, 82), (50, 72)], BLK) + T(50, 58, v, 22))


def width(v):
    return lambda: ring(poly([(18, 42), (18, 58), (28, 50)], BLK) + poly([(82, 42), (82, 58), (72, 50)], BLK) + T(50, 58, v, 20))


def weight(v):
    return lambda: ring(T(50, 60, v, 26))


def slow():
    return inv(WHT, T(50, 38, "천천히", 13) + T(50, 54, "SLOW", 10))


def stop():
    return inv(RED, T(50, 40, "정지", 20, WHT) + T(50, 58, "STOP", 11, WHT))


def give_way():
    return inv(WHT, T(50, 44, "양 보", 17))


def u_turn():
    return bcirc(path("M62 80V44Q62 28 48 28Q34 28 34 44V58", WHT, 8) + poly([(24, 56), (44, 56), (34, 72)], WHT))


def car_only():
    return bcirc(car(28, 38, 1.2, WHT, BLU))


def unprot():
    g = bsq(path("M60 80V50Q60 38 48 38H34", WHT, 8) + poly([(36, 26), (36, 50), (22, 38)], WHT))
    return g + rect(18, 64, 34, 18, WHT, r=2) + T(35, 77, "비보호", 10, BLU)


def kids():
    return bsq(person(40, 36, 1.0, WHT) + person(64, 46, 0.75, WHT) + T(50, 24, "어린이", 12, WHT))


def elders():
    return bsq(person(46, 38, 1.05, WHT) + path("M58 56L62 84", WHT, 3) + T(50, 24, "노인", 13, WHT))


def bus_lane():
    g = bsq(rect(24, 30, 52, 32, WHT, r=5) + rect(30, 36, 40, 10, BLU, r=2) + circ(36, 64, 5, WHT) + circ(64, 64, 5, WHT))
    return g + T(50, 86, "전용", 12, WHT)


# ---------------------------------------------------------------- 주의표지 (A)
S("plus", "A", "101", "+자형교차로", "앞에 +자형 교차로가 있다", "속도를 줄이고 좌우에서 오는 차를 살핀다.", plus_x)
S("t-x", "A", "102", "T자형교차로", "앞에 T자형 교차로가 있다", "속도를 줄이고 좌회전·우회전에 대비한다.", t_x)
S("roundabout-a", "A", "109", "회전형교차로", "앞에 회전교차로가 있다", "속도를 줄이고 회전 중인 차에 양보할 준비를 한다.", pl("rondo-a"))
S("rail", "A", "110", "철길건널목", "앞에 철길 건널목이 있다", "건널목 앞에서 일시정지하고 안전을 확인한다.", pl("przejazd-bez"))
S("curve-r", "A", "111", "우로굽은도로", "앞에 오른쪽으로 굽은 도로가 있다", "커브 전에 속도를 충분히 줄인다.", pl("zakret-prawo"))
S("curve-lr", "A", "114", "좌우로굽은도로", "왼쪽으로 먼저 굽고 이어서 오른쪽으로 굽는 도로가 있다", "커브가 이어지므로 미리 속도를 줄인다.", pl("zakrety-lewo"))
S("two-way", "A", "115", "2방향통행", "앞에 양방향으로 통행하는 도로가 있다", "마주 오는 차에 주의하며 오른쪽으로 통행한다.", two_way)
S("up", "A", "116", "오르막경사", "앞에 가파른 오르막이 있다", "앞이 잘 보이지 않으므로 고갯마루 부근에서 서행한다.", pl("podjazd"))
S("down", "A", "117", "내리막경사", "앞에 가파른 내리막이 있다", "미리 저단 기어로 바꾸고 엔진 브레이크를 함께 쓴다.", pl("zjazd"))
S("narrow", "A", "118", "도로폭이좁아짐", "앞에서 도로의 폭이 좁아진다", "속도를 줄이고 마주 오는 차에 주의한다.", pl("zwezenie"))
S("signal-a", "A", "125", "신호기", "앞에 신호기가 있다", "신호가 바뀔 수 있으므로 정지할 준비를 한다.", pl("sygnaly-a"))
S("slippery", "A", "126", "미끄러운도로", "앞의 도로가 미끄럽다", "급제동·급핸들·급가속을 피하고 천천히 달린다.", pl("sliska"))
S("uneven", "A", "128", "노면고르지못함", "앞의 노면이 고르지 못하다", "속도를 줄이고 핸들을 꽉 잡는다.", pl("nierowna"))
S("hump", "A", "129", "과속방지턱", "앞에 과속방지턱이 있다", "과속방지턱 앞에서 속도를 충분히 줄인다.", hump)
S("crosswalk-a", "A", "132", "횡단보도", "앞에 횡단보도가 있다", "속도를 줄이고 건너려는 보행자가 있으면 일시정지한다.", pl("piesi-a"))
S("children-a", "A", "133", "어린이보호", "어린이가 많이 다니는 곳이다", "서행하고 갑자기 뛰어드는 어린이에 대비한다.", pl("dzieci"))
S("bicycle", "A", "134", "자전거", "자전거가 많이 다니는 곳이다", "자전거와 충분한 간격을 두고 지나간다.", pl("rowerzysci"))
S("works", "A", "135", "도로공사중", "앞에서 도로 공사를 하고 있다", "속도를 줄이고 작업자와 공사 차량에 주의한다.", pl("roboty"))
S("tunnel", "A", "138", "터널", "앞에 터널이 있다", "터널 전에 전조등을 켜고 속도를 줄인다.", tunnel)
S("wildlife", "A", "139", "야생동물보호", "야생동물이 도로로 나올 수 있다", "속도를 줄이고 길가를 살핀다.", pl("zwierzeta"))
S("danger", "A", "140", "위험", "따로 표지가 없는 위험이 있다", "속도를 줄이고 보조표지의 내용을 확인한다.", pl("inne"))

# ---------------------------------------------------------------- 규제표지 (B)
S("closed", "B", "201", "통행금지", "보행자와 모든 차의 통행을 금지한다", "이 도로로 들어가지 않는다.", text_ring("통행", "금지", 17))
S("no-car", "B", "202", "자동차통행금지", "자동차의 통행을 금지한다", "자동차로 들어가지 않고 다른 길로 간다.", lambda: ring(car(32, 40, 1.0, BLK, WHT) + path("M22 22L78 78", RED, 7)))
S("no-bike", "B", "210", "자전거통행금지", "자전거의 통행을 금지한다", "자전거는 이 도로를 달리지 않는다.", uk("no-cycling"))
S("no-entry", "B", "211", "진입금지", "차가 이 방향으로 들어가는 것을 금지한다", "들어가지 않고 다른 길을 택한다.", no_entry)
S("no-straight", "B", "212", "직진금지", "직진을 금지한다", "직진하지 않고 좌회전이나 우회전을 한다.", no_straight)
S("no-right", "B", "213", "우회전금지", "우회전을 금지한다", "우회전하지 않는다.", uk("no-right-turn"))
S("no-left", "B", "214", "좌회전금지", "좌회전을 금지한다", "좌회전하지 않는다.", uk("no-left-turn"))
S("no-u", "B", "216", "유턴금지", "유턴을 금지한다", "이곳에서는 유턴하지 않는다.", uk("no-u-turn"))
S("no-pass", "B", "217", "앞지르기금지", "앞지르기를 금지한다", "앞차를 앞지르지 않고 따라간다.", de("ueberholverbot"))
S("no-stop", "B", "218", "정차·주차금지", "정차와 주차를 모두 금지한다", "잠깐 사람을 내려 주는 것도 하지 않는다.", no_stop)
S("no-park", "B", "219", "주차금지", "주차를 금지한다", "주차하지 않는다. 5분 이내의 정차는 할 수 있다.", no_park)
S("weight", "B", "220", "차중량제한", "표시된 무게(5.5t)를 넘는 차의 통행을 금지한다", "차의 총중량이 5.5t을 넘으면 들어가지 않는다.", weight("5.5t"))
S("height", "B", "221", "차높이제한", "표시된 높이(3.5m)를 넘는 차의 통행을 금지한다", "차의 높이가 3.5m를 넘으면 들어가지 않는다.", height("3.5m"))
S("width", "B", "222", "차폭제한", "표시된 폭(2.2m)을 넘는 차의 통행을 금지한다", "차의 폭이 2.2m를 넘으면 들어가지 않는다.", width("2.2"))
S("gap", "B", "223", "차간거리확보", "앞차와 표시된 거리(50m) 이상을 유지하게 한다", "앞차와 50m 이상 거리를 둔다.", gap(50))
for v in (30, 50, 60, 80, 100):
    S("max-%d" % v, "B", "224", "최고속도제한 %d" % v, "시속 %dkm를 넘어 달리지 못하게 한다" % v, "시속 %dkm 이하로 달린다." % v, speed(v))
S("min-50", "B", "225", "최저속도제한", "시속 50km보다 느리게 달리지 못하게 한다", "교통이 원활하면 시속 50km 이상으로 달린다.", min_speed(50))
S("slow", "B", "226", "서행", "차가 즉시 정지할 수 있는 느린 속도로 달리게 한다", "곧바로 멈출 수 있을 만큼 속도를 줄인다.", slow)
S("stop", "B", "227", "일시정지", "차가 일시정지하게 한다", "정지선 앞에서 바퀴를 완전히 멈춘 뒤 안전을 확인한다.", stop)
S("yield", "B", "228", "양보", "교차하는 도로의 차에 진로를 양보하게 한다", "속도를 줄이고 다른 도로의 차가 먼저 가게 한다.", give_way)
S("no-walk", "B", "230", "보행자보행금지", "보행자의 통행을 금지한다", "보행자는 이 길로 다니지 않는다.", uk("no-pedestrians"))

# ---------------------------------------------------------------- 지시표지 (C)
S("car-only", "C", "301", "자동차전용도로", "자동차만 다닐 수 있는 도로다", "보행자나 자전거는 들어가지 않는다. 최고속도는 보통 시속 90km다.", car_only)
S("bike-road", "C", "302", "자전거전용도로", "자전거만 다닐 수 있는 도로다", "자동차로 달리지 않는다.", pl("droga-rowerow"))
S("roundabout", "C", "304", "회전교차로", "회전교차로이므로 반시계 방향으로 돌아야 한다", "서행하며 진입하고 이미 회전 중인 차에 양보한다.", pl("ruch-okrezny"))
S("ahead", "C", "305", "직진", "직진만 할 수 있다", "직진한다.", pl("nakaz-prosto"))
S("right", "C", "306", "우회전", "우회전만 할 수 있다", "우회전한다.", pl("nakaz-prawo"))
S("left", "C", "307", "좌회전", "좌회전만 할 수 있다", "좌회전한다.", mirror(pl("nakaz-prawo")))
S("u-turn", "C", "311", "유턴", "유턴을 할 수 있다", "표지가 있는 곳에서 안전을 확인하고 유턴한다.", u_turn)
S("keep-right", "C", "313", "우측면통행", "차가 표지의 오른쪽으로 지나가게 한다", "표지의 오른쪽으로 통행한다.", pl("nakaz-omijania"))
S("parking", "C", "319", "주차장", "주차장이 있다", "이곳에 주차할 수 있다.", pl("parking"))
S("crosswalk", "C", "322", "횡단보도", "이곳이 횡단보도다", "보행자가 건너고 있거나 건너려고 하면 일시정지한다.", pl("przejscie"))
S("elders", "C", "323", "노인보호", "노인 보호구역이다", "서행하고 천천히 건너는 노인에 주의한다.", elders)
S("kids", "C", "324", "어린이보호", "어린이 보호구역이다", "시속 30km 이하로 달리고 어린이에 주의한다.", kids)
S("one-way", "C", "326", "일방통행", "화살표 방향으로만 통행할 수 있다", "화살표 방향으로만 달린다.", pl("jednokierunkowa"))
S("unprotected", "C", "328", "비보호좌회전", "녹색 신호에서 다른 교통을 방해하지 않으면 좌회전할 수 있다", "녹색 신호일 때 마주 오는 차가 없으면 좌회전한다.", unprot)
S("bus", "C", "329", "버스전용차로", "버스전용차로다", "지정된 시간에는 버스 외의 차는 이 차로를 달리지 않는다.", bus_lane)
S("ped-road", "C", "321", "보행자전용도로", "보행자만 다닐 수 있는 도로다", "차는 들어가지 않는다.", pl("droga-pieszych"))

GROUP_NAMES = {"A": "주의표지", "B": "규제표지", "C": "지시표지"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='안전표지'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "①②③④"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='안전표지 네 개 ①~④' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- 가로형 신호등 (적색·황색·녹색 화살표·녹색) ----------
LIGHTS = [
    ("red", ["on", None, None, None], "적색 신호", "정지선 직전에서 정지한다."),
    ("yellow", [None, "on", None, None], "황색 신호", "정지선 직전에서 정지하고, 이미 교차로에 들어갔으면 빨리 빠져나간다."),
    ("green", [None, None, None, "on"], "녹색 신호", "직진하거나 우회전할 수 있다."),
    ("red-left", ["on", None, "on", None], "적색 신호와 녹색 화살표(좌회전)", "화살표 방향인 좌회전만 할 수 있다."),
    ("green-left", [None, None, "on", "on"], "녹색 신호와 녹색 화살표(좌회전)", "직진과 좌회전을 할 수 있다."),
    ("yellow-flash", [None, "flash", None, None], "황색 점멸", "다른 교통이나 안전표지에 주의하면서 진행한다."),
    ("red-flash", ["flash", None, None, None], "적색 점멸", "정지선 직전에서 일시정지한 뒤 다른 교통에 주의하며 진행한다."),
]


def light_svg(states):
    cols = [RED, "#ffb000", "#1aa64a", "#1aa64a"]
    g = rect(4, 30, 152, 40, "#222", r=6)
    for i, st in enumerate(states):
        cx = 24 + i * 37
        if not st:
            g += circ(cx, 50, 13, "#3a3a3a")
        elif i == 2:
            g += circ(cx, 50, 13, "#1a1a1a") + arrow("M%d 50H%d" % (cx + 8, cx - 2), (cx - 9, 50), 180, 4, 9, cols[i])
        else:
            g += circ(cx, 50, 13, cols[i])
        if st == "flash":
            for dx, dy in ((-17, -17), (17, -17), (-17, 17), (17, 17)):
                g += path("M%d %dL%d %d" % (cx + dx * 0.8, 50 + dy * 0.8, cx + dx * 1.15, 50 + dy * 1.15), cols[i], 2.2, cap="round")
    return "<div class='qfig'><svg viewBox='0 0 160 100' width='200' role='img' aria-label='가로형 신호등'>%s</svg></div>" % g


# ---------- 중앙선과 차선 (파란 차가 위쪽으로 달린다) ----------
CENTRE = {
    "y-solid": ("황색 실선 중앙선", "S", False),
    "y-double": ("황색 복선(두 줄 실선) 중앙선", "SS", False),
    "y-dash": ("황색 점선 중앙선", "B", True),
    "y-mix-b": ("실선과 점선이 나란한 중앙선(내 쪽이 점선)", "BS", True),
    "y-mix-s": ("실선과 점선이 나란한 중앙선(내 쪽이 실선)", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, "#f2c500", 3)
        else:
            g += "<path d='M%d 0V160' stroke='#f2c500' stroke-width='3' stroke-dasharray='14 14'/>" % x
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#7a5230", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='위에서 본 도로'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
