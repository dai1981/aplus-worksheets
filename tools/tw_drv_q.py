# -*- coding: utf-8 -*-
"""汽車駕照筆試練習（drv.py tw）的圖片題：標誌、號誌、標線。"""
from sci_common import item
import tw_drv_signs as S
from us_dmv import near

KINDS = ["警告標誌", "禁制標誌", "指示標誌", "輔助標誌"]
LET = "ABCD"


def dot(t):
    t = t.strip()
    return t if t[-1:] in "。？！" else t + "。"


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "「%s」標誌" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["這個標誌是什麼意思？", "這個標誌告訴駕駛人什麼？", "圖中的標誌表示什麼？"])
        return item(S.one(k) + q, a, w, "這是%s：%s。" % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["看到這個標誌，駕駛人應該怎麼做？", "遇到這個標誌，正確的做法是什麼？", "依照這個標誌，駕駛人應該如何行駛？"])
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
        return item(S.one(k) + R.choice(["這個標誌叫什麼？", "圖中是哪一個標誌？"]), a, w,
                    "這是%s，表示%s。" % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "這個標誌屬於哪一類？", a, w,
                    "%s屬於%s。警告標誌是紅邊白底的正三角形；禁制標誌多為圓形，另有八角形的「停」與倒三角形的「讓」；"
                    "指示標誌是藍底或綠底的方形或長方形。" % (nm(k), a))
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
        it = item("哪一個標誌的意思是「%s」？%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i],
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
        it = item("哪一個是「%s」？%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "答案是 %s：%s屬於%s。%s" % (LET[i], nm(k), kk, "".join("%s：%s。" % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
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
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='兩個交通標誌' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("標誌 1 和標誌 2 的名稱依序是什麼？" + svg, ans, w,
                  "標誌 1 是%s，表示%s。標誌 2 是%s，表示%s。" % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("紅邊白底的正三角形", "警告標誌，提醒前方有危險或需要注意的狀況"),
          ("紅邊白底的圓形", "禁制標誌中的禁止或限制標誌"),
          ("藍底白色圖案的圓形", "禁制標誌中的遵行標誌，駕駛人必須照著做"),
          ("藍底或綠底的方形、長方形", "指示標誌，提供方向、地點或設施的資訊"),
          ("紅底白字「停」的八角形", "停車再開標誌，必須在停止線前完全停車"),
          ("紅邊白底的倒三角形，寫著「讓」", "讓路標誌，應減速讓幹道車輛先行")]
MARKS = [("黃色虛線（行車分向線）", "劃分對向車道，安全時可以跨越超車"),
         ("雙黃實線（分向限制線）", "劃分對向車道，禁止跨越、超車與迴車"),
         ("白色虛線（車道線）", "劃分同向車道，可以安全地變換車道"),
         ("白色實線（禁止變換車道線）", "禁止跨越變換車道"),
         ("路口前橫劃的白色實線（停止線）", "車輛停等號誌或停讓時，應停在此線之前"),
         ("紅色實線（禁止臨時停車線）", "禁止臨時停車，也禁止停車"),
         ("黃色實線（禁止停車線）", "禁止停車，但可以臨時停車"),
         ("黃色網狀線", "禁止在線內停留，前方壅塞時不可駛入")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [x[1] for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("%s的標誌是哪一種？" % s, m, w[:3], "%s是%s。" % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("下列哪一種外形是「%s」？" % m, s, w[:3], "%s：外形是%s。" % (m, s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("%s是什麼意思？" % s, m, w[:3], "%s：%s。" % (s, m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("哪一種標線的意思是「%s」？" % m, s, w[:3], "%s：%s。" % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key and x[3] != act] + ["加速搶在號誌變換前通過路口。",
                                                                              "連續按喇叭提醒行人後繼續前進。"], act)
        return item(S.light_svg(st) + "號誌亮起如圖。駕駛人應該怎麼做？", act, w,
                    "圖中是%s：%s" % (nmz, act))
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "圖中亮的是哪一種號誌？", nmz, w[:3], "圖中是%s：%s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "可以，在對向沒有來車且安全時" if ok else "不可以"
    w = ["不可以", "可以，在對向沒有來車且安全時", "可以，只要按喇叭兩響", "可以，只要開啟警示燈"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "藍色車跟在一輛慢速貨車後面，道路中央是%s。藍色車可以跨越這條線超車嗎？" % S.CENTRE[k][0], a, w,
                "虛線在安全時可以跨越；實線不可跨越。虛實線要看靠自己這一側是虛線還是實線。")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "藍色車在右側車道往上行駛。道路中央是哪一種標線？", a, w[:3],
                "圖中是%s。%s" % (a, "安全時可以跨越。" if S.may_cross(k) else "不可以跨越。"))


SEQ = ["綠燈", "黃燈", "紅燈"]


def sequence(R, lv):
    i = R.randrange(3)
    a = SEQ[(i + 1) % 3]
    w = [x for x in SEQ if x != a] + ["閃光黃燈"]
    return item("三色號誌現在是%s，接下來通常會變成什麼燈？" % SEQ[i], a, w,
                "一般的順序是：綠燈 → 黃燈 → 紅燈 → 綠燈。")
