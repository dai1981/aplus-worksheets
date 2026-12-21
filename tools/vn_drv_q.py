# -*- coding: utf-8 -*-
"""Câu hỏi có hình cho bài luyện thi lý thuyết lái xe (drv.py vn): biển báo, đèn tín hiệu, vạch kẻ đường."""
from sci_common import item
import vn_drv_signs as S
from us_dmv import near

KINDS = ["biển báo cấm", "biển báo nguy hiểm và cảnh báo", "biển hiệu lệnh", "biển chỉ dẫn"]
LET = "ABCD"


def cap(t):
    t = t.strip()
    return t[:1].upper() + t[1:] if t else t


def dot(t):
    t = cap(t)
    return t if t[-1:] in ".?!" else t + "."


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "biển “%s”" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Biển này có ý nghĩa gì?", "Biển này báo cho người lái xe biết điều gì?", "Ý nghĩa của biển báo trong hình là gì?"])
        return item(S.one(k) + q, cap(a), [cap(x) for x in w], "Đây là %s: %s." % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Gặp biển này, người lái xe phải làm gì?", "Cách xử lý đúng khi gặp biển này là gì?",
                      "Theo biển này, người lái xe nên làm gì?"])
        return item(S.one(k) + q, a, w, "%s: %s. Vì vậy: %s" % (cap(nm(k)), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Biển này tên là gì?", "Biển báo trong hình là biển nào?"]), a, w,
                    "Đây là %s: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "Biển này thuộc nhóm biển nào?", cap(a), [cap(x) for x in w],
                    "%s thuộc nhóm %s. Biển báo cấm thường là hình tròn viền đỏ; biển báo nguy hiểm là hình tam giác viền đỏ, nền vàng; "
                    "biển hiệu lệnh là hình tròn nền xanh; biển chỉ dẫn là hình vuông hoặc chữ nhật nền xanh." % (cap(nm(k)), a))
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
        it = item("Biển nào có ý nghĩa: %s?%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i],
                  [x for x in LET if x != LET[i]],
                  "Đáp án %s: %s. Các biển khác: %s." % (LET[i], nm(k), "; ".join("%s là %s" % (LET[j], nm(x)) for j, x in enumerate(order) if x != k)))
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
        it = item("Biển nào thuộc nhóm “%s”?%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "Đáp án %s: %s thuộc nhóm %s. %s" % (LET[i], nm(k), kk, " ".join("%s: %s." % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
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
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='hai biển báo' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Tên của biển số 1 và biển số 2 lần lượt là gì?" + svg, ans, w,
                  "Biển số 1: %s, nghĩa là %s. Biển số 2: %s, nghĩa là %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("hình tròn, viền đỏ, nền trắng", "biển báo cấm, cho biết điều cấm hoặc hạn chế"),
          ("hình tam giác đều, viền đỏ, nền vàng", "biển báo nguy hiểm và cảnh báo, báo trước nguy hiểm phía trước"),
          ("hình tròn, nền xanh lam, hình vẽ màu trắng", "biển hiệu lệnh, bắt buộc người lái xe phải làm theo"),
          ("hình vuông hoặc chữ nhật nền xanh lam", "biển chỉ dẫn, cung cấp thông tin để định hướng"),
          ("hình bát giác màu đỏ có chữ STOP", "biển Dừng lại, bắt buộc dừng trước vạch dừng"),
          ("hình tam giác ngược, viền đỏ, nền vàng", "biển báo phía trước giao nhau với đường ưu tiên")]
MARKS = [("vạch liền ở giữa đường", "không được đè lên hoặc vượt qua vạch"),
         ("vạch đứt ở giữa đường", "được cắt qua khi bảo đảm an toàn, ví dụ để vượt xe"),
         ("vạch liền kép màu vàng", "phân chia hai chiều xe chạy, tuyệt đối không được vượt qua"),
         ("vạch liền màu trắng kẻ ngang làn đường ở nơi giao nhau", "vạch dừng, xe phải dừng trước vạch này khi có tín hiệu dừng"),
         ("các vạch trắng song song kẻ ngang đường (vạch vằn ngựa)", "vạch dành cho người đi bộ qua đường"),
         ("vạch kẻ màu vàng ở giữa đường", "phân chia hai chiều xe chạy ngược nhau"),
         ("vạch kẻ màu trắng giữa các làn", "phân chia các làn xe chạy cùng chiều")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [x[1] for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("Biển có dạng %s là loại biển gì?" % s, cap(m), [cap(x) for x in w[:3]], "Biển có dạng %s là %s." % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Loại biển sau đây có hình dạng như thế nào: %s?" % m, cap(s), [cap(x) for x in w[:3]], "%s: có dạng %s." % (cap(m), s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("Ý nghĩa của vạch kẻ đường sau là gì: %s?" % s, cap(m), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("Vạch kẻ đường nào có ý nghĩa: %s?" % m, cap(s), [cap(x) for x in w[:3]], "%s: %s." % (cap(s), m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [cap(x[3]) for x in S.LIGHTS if x[0] != key and x[3] != act] + ["Tăng tốc để qua trước khi đèn chuyển màu.",
                                                                                     "Bấm còi liên tục rồi đi tiếp."], cap(act))
        return item(S.light_svg(st) + "Đèn tín hiệu đang sáng như trong hình. Người lái xe phải làm gì?", cap(act), w,
                    "Trong hình là %s: người lái xe phải %s" % (nmz, act))
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key] + ["Đèn đỏ nhấp nháy"]
    w = [x for x in w if x != cap(nmz)]
    R.shuffle(w)
    return item(S.light_svg(st) + "Đèn tín hiệu trong hình là đèn gì?", cap(nmz), w[:3], "Trong hình là %s: người lái xe phải %s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Được, nếu làn bên kia không có xe và bảo đảm an toàn" if ok else "Không được"
    w = ["Không được", "Được, nếu làn bên kia không có xe và bảo đảm an toàn",
         "Được, nếu bấm còi thật dài", "Được, nếu bật đèn cảnh báo nguy hiểm"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Xe màu xanh đang đi sau một xe tải chạy chậm. Giữa đường có %s. "
                "Xe màu xanh có được vượt qua vạch này để vượt xe không?" % S.CENTRE[k][0], a, w,
                "Vạch đứt được cắt qua khi bảo đảm an toàn; vạch liền thì không được đè lên hay vượt qua. "
                "Với vạch kép, người lái xe làm theo vạch ở phía làn của mình.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Xe màu xanh đi trên làn bên phải, hướng lên. Vạch giữa đường là vạch nào?", cap(a), [cap(x) for x in w[:3]],
                "Vạch trong hình là %s. %s" % (a, "Được cắt qua khi bảo đảm an toàn." if S.may_cross(k) else "Không được đè lên hay vượt qua vạch này."))


SEQ = ["đèn xanh", "đèn vàng", "đèn đỏ"]


def sequence(R, lv):
    i = R.randrange(3)
    a = cap(SEQ[(i + 1) % 3])
    w = [cap(x) for x in SEQ if cap(x) != a] + ["Đèn vàng nhấp nháy"]
    return item("Đèn tín hiệu ba màu đang là %s. Đèn tiếp theo thường sáng màu gì?" % SEQ[i], a, w,
                "Thứ tự thường gặp là: đèn xanh, rồi đèn vàng, rồi đèn đỏ, rồi lại đèn xanh.")
