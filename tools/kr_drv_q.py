# -*- coding: utf-8 -*-
"""운전면허 학과시험(drv.py kr)의 그림 문제: 안전표지, 신호등, 중앙선."""
from sci_common import item
import kr_drv_signs as S
from us_dmv import near, dot

KINDS = ["주의표지", "규제표지", "지시표지", "노면표시"]
NUM = "①②③④"


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "‘%s’ 표지(%s번)" % (S.SIGNS[k]["name"], S.SIGNS[k]["nr"])


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["이 표지의 뜻으로 옳은 것은?", "이 안전표지가 알려 주는 내용은?", "이 표지는 무엇을 뜻하는가?"])
        return item(S.one(k) + q, dot(a), [dot(x) for x in w], "이 표지는 %s이다. 뜻: %s." % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["이 표지를 보았을 때 가장 알맞은 운전 방법은?", "이 표지가 있는 곳에서 운전자가 해야 할 일은?", "이 표지를 본 운전자의 행동으로 옳은 것은?"])
        return item(S.one(k) + q, a, w, "%s: %s. 따라서 %s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["이 표지의 이름은?", "이 안전표지의 명칭으로 옳은 것은?"]), a, w,
                    "이 표지는 %s이다. 뜻: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "이 표지는 안전표지 가운데 어느 종류에 속하는가?", a, w,
                    "%s: %s. 주의표지는 100번대, 규제표지는 200번대, 지시표지는 300번대 번호를 쓴다." % (nm(k), a))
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
        it = item("다음 중 ‘%s’는 뜻의 표지는?%s" % (S.SIGNS[k]["meaning"].rstrip("다") + "다", S.board(order)), NUM[i],
                  [x for x in NUM if x != NUM[i]],
                  "정답 %s: %s. 나머지: %s." % (NUM[i], nm(k), ", ".join("%s %s" % (NUM[j], nm(x)) for j, x in enumerate(order) if x != k)))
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
        it = item("다음 중 %s에 속하는 것은?%s" % (kk, S.board(order)), NUM[i], [x for x in NUM if x != NUM[i]],
                  "정답 %s: %s, %s. %s" % (NUM[i], nm(k), kk, " ".join("%s: %s." % (NUM[j], kind(x)) for j, x in enumerate(order) if x != k)))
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
        ans = "1: %s, 2: %s" % (ma, mb)
        w = ["1: %s, 2: %s" % (mb, ma), "1: %s, 2: %s" % (ma, o1), "1: %s, 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='안전표지 두 개' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("표지 1과 표지 2의 이름을 바르게 짝지은 것은?" + svg, ans, w,
                  "표지 1: %s, %s. 표지 2: %s, %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("노란 바탕에 빨간 테두리를 두른 삼각형", "도로의 위험을 미리 알리는 주의표지"),
          ("흰 바탕에 빨간 테두리를 두른 원", "통행을 금지하거나 제한하는 규제표지"),
          ("파란 바탕의 원", "통행 방법을 지시하는 지시표지"),
          ("빨간 바탕에 ‘정지’라고 쓴 역삼각형", "일시정지를 명령하는 규제표지"),
          ("흰 바탕에 빨간 테두리를 두르고 ‘양보’라고 쓴 역삼각형", "교차하는 도로의 차에 양보하라는 규제표지"),
          ("본표지 아래에 붙은 작은 직사각형 판", "본표지의 뜻을 보충하는 보조표지")]
COLORS = [("황색", "반대 방향의 교통을 나누는 중앙선 같은 표시"),
          ("백색", "같은 방향의 교통을 나누는 차선이나 정지선 같은 표시"),
          ("청색", "버스전용차로처럼 지정된 방향의 교통을 나누는 표시"),
          ("적색", "어린이 보호구역이나 소방시설 주변 정차·주차금지 같은 표시")]


def shape(R, lv):
    if R.random() < 0.55:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        if R.random() < 0.5:
            return item("모양이 ‘%s’인 안전표지는 무엇인가?" % s, m, w[:3], "%s 모양은 %s다." % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("%s는 보통 어떤 모양인가?" % m, s, w[:3], "%s는 %s 모양이다." % (m, s))
    c, m = R.choice(COLORS)
    if R.random() < 0.5:
        w = [x[1] for x in COLORS if x[0] != c]
        return item("노면표시에서 %s 선이나 표시는 주로 무엇을 나타내는가?" % c, m, w, "노면표시의 %s은 %s를 나타낸다." % (c, m))
    w = [x[0] for x in COLORS if x[0] != c]
    return item("노면표시 가운데 ‘%s’에 쓰는 색은?" % m, c, w, "%s에는 %s을 쓴다." % (m, c))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key] + ["속도를 높여 신호가 바뀌기 전에 빨리 지나간다."], act)
        return item(S.light_svg(st) + "신호등이 그림과 같을 때 차의 운전 방법으로 옳은 것은?", act, w,
                    "그림: %s. %s" % (nmz, act))
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "그림의 신호등은 어떤 신호를 보여 주는가?", nmz, w[:3], "그림: %s. %s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "앞지르기를 위해 넘을 수 있다(반대편 교통을 확인한 뒤)" if ok else "넘을 수 없다"
    w = ["넘을 수 없다", "앞지르기를 위해 넘을 수 있다(반대편 교통을 확인한 뒤)",
         "경운기 운전자가 손짓하면 언제든 넘을 수 있다", "비상점멸등을 켜면 언제든 넘을 수 있다"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "파란 차가 느린 경운기 뒤를 따라가고 있다. 도로 가운데에 %s이 있다. "
                "앞지르기를 위해 이 선을 넘어도 되는가?" % S.CENTRE[k][0], a, w,
                "황색 점선 중앙선은 반대편 교통을 확인하고 앞지르기할 때 넘을 수 있다. 황색 실선은 넘을 수 없다. "
                "실선과 점선이 나란히 있으면 내 쪽에 있는 선을 따른다.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "파란 차가 위쪽으로 달리고 있다. 도로 가운데의 선은 무엇인가?", a, w[:3],
                "그림의 선은 %s이다. %s" % (a, "앞지르기할 때 넘을 수 있다." if S.may_cross(k) else "넘을 수 없다."))
