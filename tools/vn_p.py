# -*- coding: utf-8 -*-
"""
Việt Nam / Toán: 学年をまたいで使う問題の部品（範囲を引数で渡す）。
maker はどれも引数なしで呼ぶと 1 問（mcq の dict）を返す。作れないときは None か ValueError。
"""
from vn_common import ri, ch, name, two_names, num, doc, cap, mcq, dong, NB

# 物の名前（類別詞, 名詞）
THINGS = [("quả", "cam"), ("cái", "kẹo"), ("quyển", "vở"), ("cái", "bút chì"), ("bông", "hoa"), ("con", "gà"),
          ("viên", "bi"), ("quả", "bóng"), ("con", "cá"), ("cái", "bánh"), ("quả", "táo"), ("cây", "bút màu"),
          ("tờ", "giấy màu"), ("con", "tem"), ("quả", "trứng"), ("cái", "nhãn vở")]
COLORED = {"kẹo", "bút chì", "bi", "bóng", "giấy màu", "nhãn vở", "hoa"}


def thing(colored=False):
    while True:
        c, n = ch(THINGS)
        if not colored or n in COLORED:
            return c, n


def near(v, ds=(1, -1, 2, -2, 10, -10), lo=0):
    return [num(v + d) for d in ds if v + d >= lo and d]


def named(f, n):
    f.__name__ = n
    return f


# ------------------------------------------------------------ 計算
def carries(a, b):
    """a + b で繰り上がりがあるか"""
    while a or b:
        if a % 10 + b % 10 >= 10:
            return True
        a //= 10
        b //= 10
    return False


def borrows(a, b):
    """a − b で繰り下がりがあるか"""
    while b:
        if a % 10 < b % 10:
            return True
        a //= 10
        b //= 10
    return False


def add(lo, hi, total=None, carry=None, tmin=0):
    """a + b = ?（a, b は lo〜hi、和は total 以下。carry=True/False で繰り上がりを指定）"""
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        s = a + b
        if total is not None and s > total or s < tmin:
            return None
        if carry is not None and carries(a, b) != carry:
            return None
        w = [num(s + 1), num(s - 1), num(abs(a - b)), num(s + 10), num(s - 10)]
        if carries(a, b):
            w.insert(0, num(s - 10 if s >= 10 else s + 1))   # 繰り上げを忘れる
        return mcq("Tính: %s + %s = ?" % (num(a), num(b)), num(s), w,
                   "%s + %s = %s." % (num(a), num(b), num(s)))
    return named(mk, "add")


def sub(lo, hi, carry=None, amin=0):
    """a − b = ?（a は lo〜hi）"""
    def mk():
        a = ri(max(lo, amin), hi)
        b = ri(1 if lo else 0, a)
        if b == a and a > 10:
            return None
        if carry is not None and borrows(a, b) != carry:
            return None
        d = a - b
        w = [num(d + 1), num(d - 1) if d else None, num(a + b), num(d + 10)]
        if borrows(a, b):
            # 繰り下げを忘れる：各位で大きい方から小さい方を引く
            x, y, r, p = a, b, 0, 1
            while x or y:
                r += abs(x % 10 - y % 10) * p
                x //= 10
                y //= 10
                p *= 10
            w.insert(0, num(r))
        return mcq("Tính: %s − %s = ?" % (num(a), num(b)), num(d), w,
                   "%s − %s = %s." % (num(a), num(b), num(d)))
    return named(mk, "sub")


def missing_add(hi, lo=0):
    """a + ? = c  /  ? + b = c"""
    def mk():
        c = ri(max(2, lo), hi)
        a = ri(1, c - 1)
        b = c - a
        if ri(0, 1):
            q = "Tìm số thích hợp: %s + ? = %s" % (num(a), num(c))
            ans, e = b, "Vì %s + %s = %s nên số cần tìm là %s." % (num(a), num(b), num(c), num(b))
        else:
            q = "Tìm số thích hợp: ? + %s = %s" % (num(b), num(c))
            ans, e = a, "Vì %s + %s = %s nên số cần tìm là %s." % (num(a), num(b), num(c), num(a))
        return mcq(q, num(ans), [num(a + b + ans), num(ans + 1), num(ans - 1) if ans > 1 else None, num(ans + 2), num(ans + 10)], e)
    return named(mk, "missing_add")


def missing_sub(hi, lo=0):
    """a − ? = c  /  ? − b = c"""
    def mk():
        a = ri(max(2, lo), hi)
        b = ri(1, a - 1)
        c = a - b
        if ri(0, 1):
            q = "Tìm số thích hợp: %s − ? = %s" % (num(a), num(c))
            ans, e = b, "Vì %s − %s = %s nên số cần tìm là %s." % (num(a), num(b), num(c), num(b))
            w = [num(a + c), num(b + 1), num(b - 1) if b > 1 else None, num(b + 2)]
        else:
            q = "Tìm số thích hợp: ? − %s = %s" % (num(b), num(c))
            ans, e = a, "Số bị trừ = hiệu + số trừ: %s + %s = %s." % (num(c), num(b), num(a))
            w = [num(abs(c - b)), num(a + 1), num(a - 1), num(a + 10)]
        return mcq(q, num(ans), w, e)
    return named(mk, "missing_sub")


def compare_expr(hi, ops="+-", nocarry=False):
    """3 + 4 … 8：dấu &gt;, &lt;, = の文"""
    def mk():
        op = ch(ops)
        if op == "+":
            a, b = ri(0, hi), ri(0, hi)
            if a + b > hi or (nocarry and carries(a, b)):
                return None
            v, ex = a + b, "%s + %s" % (num(a), num(b))
        else:
            a = ri(1, hi)
            b = ri(0, a)
            if nocarry and borrows(a, b):
                return None
            v, ex = a - b, "%s − %s" % (num(a), num(b))
        c = v + ch([-2, -1, 0, 0, 1, 2])
        if c < 0 or c > hi:
            return None
        sign = "&gt;" if v > c else "&lt;" if v < c else "="
        q = "Chọn dấu thích hợp: %s … %s" % (ex, num(c))
        opts = ["%s %s %s" % (ex, s, num(c)) for s in ("&gt;", "&lt;", "=")]
        right = "%s %s %s" % (ex, sign, num(c))
        w = [o for o in opts if o != right] + ["%s %s %s" % (num(c), sign, ex) if sign != "=" else "%s &gt; %s" % (num(c), ex)]
        return mcq(q, right, w, "%s = %s, mà %s %s %s." % (ex, num(v), num(v), sign, num(c)))
    return named(mk, "compare_expr")


# ------------------------------------------------------------ 文章題
ADD_T = [
    "{A} có {a} {cl} {n}, {B} có {b} {cl} {n}. Hỏi cả hai bạn có tất cả bao nhiêu {cl} {n}?",
    "Trong hộp có {a} {cl} {n}. Mẹ bỏ thêm vào {b} {cl} {n}. Hỏi trong hộp có tất cả bao nhiêu {cl} {n}?",
    "{A} có {a} {cl} {n}. {A} được bà cho thêm {b} {cl} {n}. Hỏi {A} có tất cả bao nhiêu {cl} {n}?",
]
ADD_FIX = [
    ("Trên cành có {a} con chim, có thêm {b} con chim bay đến. Hỏi trên cành có tất cả bao nhiêu con chim?", "con chim"),
    ("Lớp {A} có {a} bạn nam và {b} bạn nữ. Hỏi lớp đó có tất cả bao nhiêu bạn?", "bạn"),
    ("Vườn nhà {A} có {a} cây cam và {b} cây bưởi. Hỏi vườn nhà {A} có tất cả bao nhiêu cây?", "cây"),
    ("Dưới ao có {a} con vịt, có thêm {b} con vịt xuống ao. Hỏi dưới ao có tất cả bao nhiêu con vịt?", "con vịt"),
    ("Trong bến có {a} xe ô tô, có thêm {b} xe ô tô vào bến. Hỏi trong bến có tất cả bao nhiêu xe ô tô?", "xe ô tô"),
]
SUB_T = [
    "{A} có {a} {cl} {n}. {A} cho {B} {b} {cl} {n}. Hỏi {A} còn lại bao nhiêu {cl} {n}?",
    "Trong hộp có {a} {cl} {n}. {A} lấy ra {b} {cl} {n}. Hỏi trong hộp còn lại bao nhiêu {cl} {n}?",
    "{A} có {a} {cl} {n}, trong đó có {b} {cl} {n} màu đỏ, còn lại là màu xanh. Hỏi có bao nhiêu {cl} {n} màu xanh?",
]
SUB_FIX = [
    ("Trên cành có {a} con chim, {b} con chim bay đi. Hỏi trên cành còn lại bao nhiêu con chim?", "con chim"),
    ("Trong bến có {a} xe ô tô, {b} xe ô tô rời bến. Hỏi trong bến còn lại bao nhiêu xe ô tô?", "xe ô tô"),
    ("Lớp {A} có {a} bạn, trong đó có {b} bạn nữ. Hỏi lớp đó có bao nhiêu bạn nam?", "bạn"),
    ("Dưới ao có {a} con vịt, {b} con vịt lên bờ. Hỏi dưới ao còn lại bao nhiêu con vịt?", "con vịt"),
]


BIG_ADD = [("Thư viện có {a} quyển sách, nhà trường mua thêm {b} quyển sách. Hỏi thư viện có tất cả bao nhiêu quyển sách?", "quyển sách"),
           ("Tháng trước nhà máy sản xuất được {a} sản phẩm, tháng này sản xuất được {b} sản phẩm. Hỏi cả hai tháng nhà máy sản xuất được bao nhiêu sản phẩm?", "sản phẩm"),
           ("Kho thứ nhất chứa {a} kg gạo, kho thứ hai chứa {b} kg gạo. Hỏi cả hai kho chứa bao nhiêu ki-lô-gam gạo?", "kg"),
           ("Năm ngoái xã trồng được {a} cây xanh, năm nay trồng được {b} cây xanh. Hỏi cả hai năm xã trồng được bao nhiêu cây xanh?", "cây"),
           ("Ngày thứ nhất bảo tàng đón {a} lượt khách, ngày thứ hai đón {b} lượt khách. Hỏi cả hai ngày bảo tàng đón bao nhiêu lượt khách?", "lượt khách")]
BIG_SUB = [("Một kho có {a} kg gạo, đã xuất đi {b} kg. Hỏi kho còn lại bao nhiêu ki-lô-gam gạo?", "kg"),
           ("Thư viện có {a} quyển sách, đã cho mượn {b} quyển. Hỏi thư viện còn lại bao nhiêu quyển sách?", "quyển sách"),
           ("Một con đường dài {a} m, đội công nhân đã trải nhựa được {b} m. Hỏi còn bao nhiêu mét đường chưa trải nhựa?", "m"),
           ("Sân vận động có {a} chỗ ngồi, đã có {b} người đến xem. Hỏi còn bao nhiêu chỗ trống?", "chỗ"),
           ("Một trại gà có {a} con gà, đã bán {b} con. Hỏi trại còn lại bao nhiêu con gà?", "con gà")]


def _story(tpl, a, b, cl="", n=""):
    A, B = two_names()
    if "Lớp {A}" in tpl:
        A = ch(["1A", "1B", "2A", "2C", "3A", "3B"])
    return tpl.format(A=A, B=B, a=num(a), b=num(b), cl=cl, n=n)


def word_add(lo, hi, total):
    """足し算の文章題（和は total 以下）"""
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        if a + b > total:
            return None
        if a + b > 1000:
            t, unit = ch(BIG_ADD)
            q = t.format(a=num(a), b=num(b))
        elif ri(0, 2):
            cl, n = thing()
            q = _story(ch(ADD_T), a, b, cl, n)
            unit = "%s %s" % (cl, n)
        else:
            t, unit = ch(ADD_FIX)
            if "Lớp" in t and not (a + b <= 45 and min(a, b) >= 10):
                return None
            q = _story(t, a, b)
        s = a + b
        return mcq(q, "%s %s" % (num(s), unit), ["%s %s" % (num(v), unit) for v in (abs(a - b), s + 1, s - 1, s + 10, a)],
                   "Phép tính: %s + %s = %s (%s)." % (num(a), num(b), num(s), unit))
    return named(mk, "word_add")


def word_sub(lo, hi):
    """引き算の文章題（a は lo〜hi）"""
    def mk():
        a = ri(lo, hi)
        b = ri(1, a - 1)
        if a > 1000:
            t, unit = ch(BIG_SUB)
            q = t.format(a=num(a), b=num(b))
        elif ri(0, 2):
            t = ch(SUB_T)
            cl, n = thing("màu" in t)
            q = _story(t, a, b, cl, n)
            unit = "%s %s" % (cl, n)
        else:
            t, unit = ch(SUB_FIX)
            if "Lớp" in t and not (20 <= a <= 45 and a // 3 <= b <= 2 * a // 3):
                return None
            q = _story(t, a, b)
        d = a - b
        return mcq(q, "%s %s" % (num(d), unit), ["%s %s" % (num(v), unit) for v in (a + b, d + 1, d - 1, d + 10, b) if v > 0],
                   "Phép tính: %s − %s = %s (%s)." % (num(a), num(b), num(d), unit))
    return named(mk, "word_sub")


def which_op(hi):
    """文章題に合う式を選ぶ"""
    def mk():
        a = ri(2, hi - 1)
        b = ri(1, hi - a) if ri(0, 1) else ri(1, a - 1)
        plus = ri(0, 1) and a + b <= hi
        cl, n = thing()
        if plus:
            q = _story(ch(ADD_T), a, b, cl, n)
            right = "%s + %s = %s" % (num(a), num(b), num(a + b))
            w = ["%s − %s = %s" % (num(a), num(b), num(a - b)) if a > b else "%s − %s = %s" % (num(b), num(a), num(b - a)),
                 "%s + %s = %s" % (num(a), num(b + 1), num(a + b + 1)), "%s + %s = %s" % (num(a), num(a), num(a + a))]
        else:
            if b >= a:
                return None
            t = ch(SUB_T)
            cl, n = thing("màu" in t)
            q = _story(t, a, b, cl, n)
            right = "%s − %s = %s" % (num(a), num(b), num(a - b))
            w = ["%s + %s = %s" % (num(a), num(b), num(a + b)), "%s − %s = %s" % (num(a), num(b - 1), num(a - b + 1)) if b > 1 else None,
                 "%s − %s = %s" % (num(a - 1), num(b), num(a - 1 - b)) if a - 1 > b else None, "%s − %s = %s" % (num(a), num(a - b), num(b))]
        return mcq(q + " Chọn phép tính đúng.", right, w, "Phép tính đúng là %s." % right)
    return named(mk, "which_op")


# ------------------------------------------------------------ 乗除（学年をまたいで使う）
def mul(alo, ahi, blo, bhi, swap=True):
    """a × b = ?"""
    def mk():
        a, b = ri(alo, ahi), ri(blo, bhi)
        if swap and ri(0, 1) and a < 10:
            a, b = b, a
        r = a * b
        w = [r + min(a, b), r - min(a, b), a + b, r + 10, r - 10]
        # 繰り上がりを忘れる（各位の積の 1 の位だけ）
        if max(a, b) >= 10 and min(a, b) < 10:
            big, d = max(a, b), min(a, b)
            x, p, t = big, 1, 0
            while x:
                t += (x % 10 * d % 10) * p
                x //= 10
                p *= 10
            w.insert(0, t)
        return mcq("Tính: %s × %s = ?" % (num(a), num(b)), num(r), [num(x) for x in w if x > 0], "%s × %s = %s." % (num(a), num(b), num(r)))
    return named(mk, "mul")


def div(qlo, qhi, dlo, dhi):
    """n : d = ?（割り切れる）"""
    def mk():
        d, q = ri(dlo, dhi), ri(qlo, qhi)
        n = d * q
        w = [q + 1, q - 1, q * 10 if q < 100 else q + 10, n - d, q + 10]
        return mcq("Tính: %s : %s = ?" % (num(n), num(d)), num(q), [num(x) for x in w if x > 0],
                   "Vì %s × %s = %s nên %s : %s = %s." % (num(q), num(d), num(n), num(n), num(d), num(q)))
    return named(mk, "div")


def div_rem(nlo, nhi, dlo, dhi):
    """n : d = q (dư r)"""
    def mk():
        d = ri(dlo, dhi)
        n = ri(nlo, nhi)
        q, r = divmod(n, d)
        if r == 0 or q == 0:
            return None
        right = "%s (dư %d)" % (num(q), r)
        w = ["%s (dư %d)" % (num(q - 1), r + d), "%s (dư %d)" % (num(q + 1), r), "%s (dư %d)" % (num(q), r + 1) if r + 1 < d else "%s (dư %d)" % (num(q), r - 1),
             "%s (dư %d)" % (num(q), d - r) if d - r != r else "%s (dư 0)" % num(q)]
        return mcq("Tính: %s : %d = ?" % (num(n), d), right, w,
                   "%s × %d = %s, %s − %s = %d. Số dư %d bé hơn số chia %d." % (num(q), d, num(q * d), num(n), num(q * d), r, r, d))
    return named(mk, "div_rem")


def find_factor(lo, hi, dlo=2, dhi=9):
    """? × b = c / c : ? = q / ? : d = q"""
    def mk():
        d, q = ri(dlo, dhi), ri(lo, hi)
        n = d * q
        k = ri(0, 2)
        if k == 0:
            return mcq("Tìm số thích hợp: ? × %d = %s" % (d, num(n)), num(q), [num(n - d), num(q + 1), num(n + d), num(q * 10) if q < 10 else num(q - 1)],
                       "Thừa số chưa biết = tích : thừa số đã biết: %s : %d = %s." % (num(n), d, num(q)))
        if k == 1:
            return mcq("Tìm số thích hợp: ? : %d = %s" % (d, num(q)), num(n), [num(q + d), num(abs(q - d)) if q != d else num(n + 1), num(n + d), num(n - d)],
                       "Số bị chia = thương × số chia: %s × %d = %s." % (num(q), d, num(n)))
        if q == d:
            return None
        return mcq("Tìm số thích hợp: %s : ? = %s" % (num(n), num(q)), num(d), [num(d + 1), num(n - q), num(n * q) if n * q < 1000 else num(d + 2), num(d - 1) if d > 2 else num(d + 3)],
                   "Số chia = số bị chia : thương: %s : %s = %d." % (num(n), num(q), d))
    return named(mk, "find_factor")


MUL_T = [("Mỗi hộp có {a} cái bánh. Hỏi {b} hộp như thế có bao nhiêu cái bánh?", "cái bánh", 60),
         ("Mỗi bao gạo nặng {a} kg. Hỏi {b} bao gạo như thế nặng bao nhiêu ki-lô-gam?", "kg", 100),
         ("Mỗi xe chở {a} học sinh. Hỏi {b} xe như thế chở được bao nhiêu học sinh?", "học sinh", 50),
         ("Mỗi quyển vở giá {a} đồng. Hỏi mua {b} quyển vở như thế hết bao nhiêu tiền?", "đồng", 0),
         ("Mỗi can đựng {a} l nước mắm. Hỏi {b} can như thế đựng bao nhiêu lít nước mắm?", "l", 30),
         ("Một hàng có {a} cây. Hỏi {b} hàng như thế có bao nhiêu cây?", "cây", 300),
         ("Mỗi ngày nhà máy làm được {a} sản phẩm. Hỏi {b} ngày làm được bao nhiêu sản phẩm?", "sản phẩm", 99999),
         ("Mỗi chuyến xe chở được {a} kg hàng. Hỏi {b} chuyến như thế chở được bao nhiêu ki-lô-gam hàng?", "kg", 9999),
         ("Mỗi kho chứa {a} kg thóc. Hỏi {b} kho như thế chứa bao nhiêu ki-lô-gam thóc?", "kg", 99999)]
DIV_T = [("Có {n} cái bánh xếp đều vào {d} hộp. Hỏi mỗi hộp có bao nhiêu cái bánh?", "cái bánh", 50),
         ("Có {n} kg gạo chia đều vào {d} bao. Hỏi mỗi bao có bao nhiêu ki-lô-gam gạo?", "kg", 100),
         ("Có {n} học sinh xếp đều thành {d} hàng. Hỏi mỗi hàng có bao nhiêu học sinh?", "học sinh", 60),
         ("Có {n} l dầu rót đều vào {d} can. Hỏi mỗi can có bao nhiêu lít dầu?", "l", 50),
         ("Một sợi dây dài {n} m được cắt thành {d} đoạn bằng nhau. Hỏi mỗi đoạn dài bao nhiêu mét?", "m", 500),
         ("Có {n} quyển sách xếp đều lên {d} giá. Hỏi mỗi giá có bao nhiêu quyển sách?", "quyển sách", 200),
         ("Một kho có {n} kg thóc, chia đều cho {d} xe chở đi. Hỏi mỗi xe chở bao nhiêu ki-lô-gam thóc?", "kg", 9999),
         ("Nhà máy làm được {n} sản phẩm trong {d} ngày, mỗi ngày làm được như nhau. Hỏi mỗi ngày làm được bao nhiêu sản phẩm?", "sản phẩm", 99999)]


def word_mul(alo, ahi, blo, bhi):
    def mk():
        t, unit, cap_ = ch(MUL_T)
        a, b = ri(alo, ahi), ri(blo, bhi)
        if cap_ and a > cap_:
            return None
        if unit == "đồng":
            a = a * 500 if a * 500 <= 20000 else None
            if a is None:
                return None
        if unit == "học sinh" and not 20 <= a <= 50:
            return None
        r = a * b
        return mcq(t.format(a=num(a), b=num(b)), "%s %s" % (num(r), unit), ["%s %s" % (num(x), unit) for x in (a + b, r + a, r - a, r + 10) if x > 0],
                   "%s × %s = %s (%s)." % (num(a), num(b), num(r), unit))
    return named(mk, "word_mul")


def word_div(qlo, qhi, dlo, dhi):
    def mk():
        t, unit, cap_ = ch(DIV_T)
        d, q = ri(dlo, dhi), ri(qlo, qhi)
        if q > cap_:
            return None
        n = d * q
        return mcq(t.format(n=num(n), d=num(d)), "%s %s" % (num(q), unit), ["%s %s" % (num(x), unit) for x in (n - d, q + 1, n * d if n * d < 100000 else q + 10, q - 1) if x > 0],
                   "%s : %s = %s (%s)." % (num(n), num(d), num(q), unit))
    return named(mk, "word_div")


# ------------------------------------------------------------ 数・位取り（大きい数）
HANG = ["đơn vị", "chục", "trăm", "nghìn", "chục nghìn", "trăm nghìn", "triệu", "chục triệu", "trăm triệu"]


def place_value(lo, hi):
    def mk():
        n = ri(lo, hi)
        ds = str(n)
        i = ri(0, len(ds) - 1)
        dgt = int(ds[i])
        pos = len(ds) - 1 - i
        if dgt == 0 or ds.count(ds[i]) > 1:
            return None
        if ri(0, 1):
            return mcq("Trong số %s, chữ số %d thuộc hàng nào?" % (num(n), dgt), "Hàng " + HANG[pos],
                       ["Hàng " + HANG[x] for x in sorted((x for x in range(len(HANG)) if x != pos and x <= len(ds)), key=lambda x: abs(x - pos))[:3]],
                       "Đếm từ phải sang trái: đơn vị, chục, trăm, nghìn… Chữ số %d ở hàng %s." % (dgt, HANG[pos]))
        val = dgt * 10 ** pos
        return mcq("Trong số %s, chữ số %d có giá trị là bao nhiêu?" % (num(n), dgt), num(val),
                   [num(dgt * 10 ** x) for x in (pos - 1, pos + 1, pos + 2) if x >= 0] + [num(dgt)] if pos else [num(dgt * 10), num(dgt * 100), num(n)],
                   "Chữ số %d ở hàng %s nên có giá trị %s." % (dgt, HANG[pos], num(val)))
    return named(mk, "place_value")


def expand(lo, hi):
    """viết số thành tổng"""
    def mk():
        n = ri(lo, hi)
        parts = [int(c) * 10 ** (len(str(n)) - 1 - i) for i, c in enumerate(str(n)) if c != "0"]
        if len(parts) < 3:
            return None
        right = " + ".join(num(p) for p in parts)
        w1 = " + ".join(num(p // 10) if p >= 10 else num(p) for p in parts)
        w2 = " + ".join(num(p * 10) if i == 0 else num(p) for i, p in enumerate(parts))
        w3 = " + ".join(c for c in str(n) if c != "0")
        if ri(0, 1):
            return mcq("Viết số %s thành tổng." % num(n), right, [w1, w2, w3], "%s = %s." % (num(n), right))
        return mcq("Số nào bằng %s?" % right, num(n), [num(sum(p // 10 if p >= 10 else p for p in parts)), num(n * 10), num(n + 10 ** (len(str(n)) - 1)) if str(n)[0] != "9" else num(n - 10 ** (len(str(n)) - 1))],
                   "%s = %s." % (right, num(n)))
    return named(mk, "expand")


def doc_so(lo, hi):
    def mk():
        n = ri(lo, hi)
        s = str(n)
        if s.count("0") == 0 and ri(0, 1):
            return None
        sw = int(s[:-2] + s[-1] + s[-2]) if s[-1] != s[-2] else n + 1
        if ri(0, 1):
            return mcq("Số %s đọc là gì?" % num(n), cap(doc(n)), [cap(doc(x)) for x in (sw, n + 10 ** (len(s) - 2), n - 1, n + 100) if x != n and x > 0],
                       "Đọc theo từng lớp: %s." % doc(n))
        return mcq("Số «%s» viết là số nào?" % doc(n), num(n), [num(x) for x in (sw, n + 10 ** (len(s) - 2), int(s.replace("0", "", 1)) if "0" in s else n * 10, n * 10 if "0" not in s else n - 1) if x != n and x > 0],
                   "%s viết là %s." % (cap(doc(n)), num(n)))
    return named(mk, "doc_so")


def compare_big(lo, hi):
    def mk():
        a = ri(lo, hi)
        b = a + ch([-1, 1]) * ch([1, 10, 100, 1000, 9, 90, 900]) if ri(0, 1) else ri(lo, hi)
        if b == a or b < lo:
            return None
        sg = "&gt;" if a > b else "&lt;"
        right = "%s %s %s" % (num(a), sg, num(b))
        return mcq("Chọn dấu đúng: %s … %s" % (num(a), num(b)), right,
                   ["%s %s %s" % (num(a), "&lt;" if a > b else "&gt;", num(b)), "%s = %s" % (num(a), num(b)), "%s %s %s" % (num(b), sg, num(a))],
                   "So sánh từ hàng cao nhất: %s." % right)
    return named(mk, "compare_big")


def lam_tron(lo, hi, places):
    """làm tròn đến hàng chục / trăm / nghìn …"""
    names = {10: "chục", 100: "trăm", 1000: "nghìn", 10000: "chục nghìn", 100000: "trăm nghìn"}

    def mk():
        p = ch(places)
        n = ri(lo, hi)
        if n % p == 0:
            return None
        r = (n + p // 2) // p * p
        down = n // p * p
        w = [down if r != down else down + p, r + p, r - p if r - p > 0 else r + 2 * p, n // (p // 10) * (p // 10) if p >= 100 else n - n % 10 + 10]
        return mcq("Làm tròn số %s đến hàng %s." % (num(n), names[p]), num(r), [num(x) for x in w if x != r and x >= 0],
                   "Xét chữ số hàng %s: %d %s 5 nên làm tròn %s, được %s." % (
                       {10: "đơn vị", 100: "chục", 1000: "trăm", 10000: "nghìn", 100000: "chục nghìn"}[p], n // (p // 10) % 10,
                       "≥" if n // (p // 10) % 10 >= 5 else "&lt;", "lên" if r > n else "xuống", num(r)))
    return named(mk, "lam_tron")
