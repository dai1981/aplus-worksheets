# -*- coding: utf-8 -*-
"""
ประเทศไทย / คณิตศาสตร์: 学年をまたいで使う問題の部品（範囲を引数で渡す）。
maker はどれも引数なしで呼ぶと 1 問（mcq の dict）を返す。作れないときは None か ValueError。
"""
from th_common import ri, ch, name, two_names, num, say, mcq, baht, named, NB

# 物（名詞, 類別詞）
THINGS = [("ส้ม", "ผล"), ("ลูกอม", "เม็ด"), ("สมุด", "เล่ม"), ("ดินสอ", "แท่ง"), ("ดอกไม้", "ดอก"), ("ไก่", "ตัว"),
          ("ลูกแก้ว", "ลูก"), ("ลูกบอล", "ลูก"), ("ปลา", "ตัว"), ("ขนม", "ชิ้น"), ("มะม่วง", "ผล"), ("สีเทียน", "แท่ง"),
          ("กระดาษสี", "แผ่น"), ("แสตมป์", "ดวง"), ("ไข่", "ฟอง"), ("สติกเกอร์", "แผ่น"), ("หนังสือนิทาน", "เล่ม"), ("ยางลบ", "ก้อน")]


def thing():
    return ch(THINGS)


def near(v, ds=(1, -1, 2, -2, 10, -10), lo=0):
    return [num(v + d) for d in ds if v + d >= lo and d]


# ------------------------------------------------------------ 計算
def carries(a, b):
    while a or b:
        if a % 10 + b % 10 >= 10:
            return True
        a //= 10
        b //= 10
    return False


def borrows(a, b):
    while b:
        if a % 10 < b % 10:
            return True
        a //= 10
        b //= 10
    return False


def add(lo, hi, total=None, carry=None, tmin=0):
    """a + b = ?"""
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        s = a + b
        if total is not None and s > total or s < tmin:
            return None
        if carry is not None and carries(a, b) != carry:
            return None
        w = [s + 1, s - 1, abs(a - b), s + 10, s - 10]
        if carries(a, b):
            x, y, r, p = a, b, 0, 1       # 繰り上げを忘れる
            while x or y:
                r += (x % 10 + y % 10) % 10 * p
                x //= 10
                y //= 10
                p *= 10
            w.insert(0, r)
        return mcq("หาผลบวก: %s + %s = ?" % (num(a), num(b)), num(s), [num(x) for x in w if x >= 0],
                   "%s + %s = %s" % (num(a), num(b), num(s)))
    return named(mk, "add")


def sub(lo, hi, carry=None, amin=0):
    """a − b = ?"""
    def mk():
        a = ri(max(lo, amin), hi)
        b = ri(1 if lo else 0, a)
        if b == a and a > 10:
            return None
        if carry is not None and borrows(a, b) != carry:
            return None
        d = a - b
        w = [d + 1, d - 1, a + b, d + 10]
        if borrows(a, b):
            x, y, r, p = a, b, 0, 1       # 大きい方から小さい方を引く
            while x or y:
                r += abs(x % 10 - y % 10) * p
                x //= 10
                y //= 10
                p *= 10
            w.insert(0, r)
        return mcq("หาผลลบ: %s − %s = ?" % (num(a), num(b)), num(d), [num(x) for x in w if x >= 0],
                   "%s − %s = %s" % (num(a), num(b), num(d)))
    return named(mk, "sub")


def missing_add(hi, lo=0):
    def mk():
        c = ri(max(2, lo), hi)
        a = ri(1, c - 1)
        b = c - a
        if ri(0, 1):
            q, ans = "หาจำนวนที่แทน ? : %s + ? = %s" % (num(a), num(c)), b
            e = "%s − %s = %s ดังนั้น ? = %s" % (num(c), num(a), num(b), num(b))
        else:
            q, ans = "หาจำนวนที่แทน ? : ? + %s = %s" % (num(b), num(c)), a
            e = "%s − %s = %s ดังนั้น ? = %s" % (num(c), num(b), num(a), num(a))
        return mcq(q, num(ans), [num(c + ans), num(ans + 1), num(ans - 1) if ans > 1 else None, num(ans + 10)], e)
    return named(mk, "missing_add")


def missing_sub(hi, lo=0):
    def mk():
        a = ri(max(2, lo), hi)
        b = ri(1, a - 1)
        c = a - b
        if ri(0, 1):
            q, ans = "หาจำนวนที่แทน ? : %s − ? = %s" % (num(a), num(c)), b
            e = "%s − %s = %s ดังนั้น ? = %s" % (num(a), num(c), num(b), num(b))
            w = [num(a + c), num(b + 1), num(b - 1) if b > 1 else None, num(b + 10)]
        else:
            q, ans = "หาจำนวนที่แทน ? : ? − %s = %s" % (num(b), num(c)), a
            e = "ตัวตั้ง = ผลลบ + ตัวลบ: %s + %s = %s" % (num(c), num(b), num(a))
            w = [num(abs(c - b)), num(a + 1), num(a - 1), num(a + 10)]
        return mcq(q, num(ans), w, e)
    return named(mk, "missing_sub")


def mul(alo, ahi, blo, bhi, swap=True):
    def mk():
        a, b = ri(alo, ahi), ri(blo, bhi)
        if swap and ri(0, 1) and a < 10:
            a, b = b, a
        r = a * b
        w = [r + min(a, b), r - min(a, b), a + b, r + 10, r - 10]
        if max(a, b) >= 10 and min(a, b) < 10:
            big, d = max(a, b), min(a, b)
            x, p, t = big, 1, 0
            while x:
                t += (x % 10 * d % 10) * p      # 繰り上げを忘れる
                x //= 10
                p *= 10
            w.insert(0, t)
        return mcq("หาผลคูณ: %s × %s = ?" % (num(a), num(b)), num(r), [num(x) for x in w if x > 0], "%s × %s = %s" % (num(a), num(b), num(r)))
    return named(mk, "mul")


def div(qlo, qhi, dlo, dhi):
    def mk():
        d, q = ri(dlo, dhi), ri(qlo, qhi)
        n = d * q
        w = [q + 1, q - 1, q * 10 if q < 100 else q + 10, n - d, q + 10]
        return mcq("หาผลหาร: %s ÷ %s = ?" % (num(n), num(d)), num(q), [num(x) for x in w if x > 0],
                   "เพราะ %s × %s = %s ดังนั้น %s ÷ %s = %s" % (num(q), num(d), num(n), num(n), num(d), num(q)))
    return named(mk, "div")


def div_rem(nlo, nhi, dlo, dhi):
    def mk():
        d = ri(dlo, dhi)
        n = ri(nlo, nhi)
        q, r = divmod(n, d)
        if r == 0 or q == 0:
            return None
        right = "%s เศษ %d" % (num(q), r)
        w = ["%s เศษ %d" % (num(q - 1), r + d), "%s เศษ %d" % (num(q + 1), r), "%s เศษ %d" % (num(q), r + 1) if r + 1 < d else "%s เศษ %d" % (num(q), r - 1),
             "%s เศษ %d" % (num(q), d - r) if d - r != r else "%s เศษ 0" % num(q)]
        return mcq("หาผลหารและเศษ: %s ÷ %d = ?" % (num(n), d), right, w,
                   "%s × %d = %s และ %s − %s = %d เศษ %d น้อยกว่าตัวหาร %d" % (num(q), d, num(q * d), num(n), num(q * d), r, r, d))
    return named(mk, "div_rem")


def find_factor(lo, hi, dlo=2, dhi=9):
    def mk():
        d, q = ri(dlo, dhi), ri(lo, hi)
        n = d * q
        k = ri(0, 2)
        if k == 0:
            return mcq("หาจำนวนที่แทน ? : ? × %d = %s" % (d, num(n)), num(q), [num(n - d), num(q + 1), num(n + d), num(q * 10) if q < 10 else num(q - 1)],
                       "%s ÷ %d = %s" % (num(n), d, num(q)))
        if k == 1:
            return mcq("หาจำนวนที่แทน ? : ? ÷ %d = %s" % (d, num(q)), num(n), [num(q + d), num(abs(q - d)) if q != d else num(n + 1), num(n + d), num(n - d)],
                       "ตัวตั้ง = ผลหาร × ตัวหาร: %s × %d = %s" % (num(q), d, num(n)))
        if q == d:
            return None
        return mcq("หาจำนวนที่แทน ? : %s ÷ ? = %s" % (num(n), num(q)), num(d), [num(d + 1), num(n - q), num(n * q) if n * q < 1000 else num(d + 2), num(d - 1) if d > 2 else num(d + 3)],
                   "ตัวหาร = ตัวตั้ง ÷ ผลหาร: %s ÷ %s = %d" % (num(n), num(q), d))
    return named(mk, "find_factor")


# ------------------------------------------------------------ 文章題
ADD_T = ["{A}มี{n} {a} {cl} {B}มี{n} {b} {cl} ทั้งสองคนมี{n}รวมกันกี่{cl}",
         "ในกล่องมี{n} {a} {cl} แม่ใส่เพิ่มอีก {b} {cl} ในกล่องมี{n}ทั้งหมดกี่{cl}",
         "{A}มี{n} {a} {cl} คุณยายให้เพิ่มอีก {b} {cl} {A}มี{n}ทั้งหมดกี่{cl}"]
SUB_T = ["{A}มี{n} {a} {cl} ให้{B}ไป {b} {cl} {A}เหลือ{n}กี่{cl}",
         "ในกล่องมี{n} {a} {cl} {A}หยิบออกไป {b} {cl} ในกล่องเหลือ{n}กี่{cl}",
         "{A}มี{n} {a} {cl} {B}มี{n} {b} {cl} {A}มี{n}มากกว่า{B}กี่{cl}"]
BIG_ADD = [("ห้องสมุดมีหนังสือ {a} เล่ม โรงเรียนซื้อเพิ่มอีก {b} เล่ม ห้องสมุดมีหนังสือทั้งหมดกี่เล่ม", "เล่ม"),
           ("โรงงานผลิตเสื้อได้ {a} ตัวในเดือนแรก และ {b} ตัวในเดือนที่สอง สองเดือนผลิตเสื้อได้กี่ตัว", "ตัว"),
           ("โกดังแรกมีข้าวสาร {a} กิโลกรัม โกดังที่สองมี {b} กิโลกรัม สองโกดังมีข้าวสารรวมกันกี่กิโลกรัม", "กิโลกรัม"),
           ("ปีที่แล้วตำบลนี้ปลูกต้นไม้ {a} ต้น ปีนี้ปลูก {b} ต้น สองปีปลูกต้นไม้รวมกันกี่ต้น", "ต้น"),
           ("วันเสาร์มีคนเข้าชมพิพิธภัณฑ์ {a} คน วันอาทิตย์มี {b} คน สองวันมีคนเข้าชมรวมกันกี่คน", "คน")]
BIG_SUB = [("โกดังมีข้าวสาร {a} กิโลกรัม ส่งออกไป {b} กิโลกรัม เหลือข้าวสารกี่กิโลกรัม", "กิโลกรัม"),
           ("ห้องสมุดมีหนังสือ {a} เล่ม ให้ยืมไป {b} เล่ม เหลือหนังสือในห้องสมุดกี่เล่ม", "เล่ม"),
           ("ถนนยาว {a} เมตร ลาดยางแล้ว {b} เมตร เหลือถนนที่ยังไม่ได้ลาดยางกี่เมตร", "เมตร"),
           ("สนามกีฬามีที่นั่ง {a} ที่ มีคนมานั่งแล้ว {b} คน เหลือที่นั่งว่างกี่ที่", "ที่"),
           ("ฟาร์มมีไก่ {a} ตัว ขายไป {b} ตัว ฟาร์มเหลือไก่กี่ตัว", "ตัว")]


def _story(tpl, a, b, cl="", n=""):
    A, B = two_names()
    return tpl.format(A=A, B=B, a=num(a), b=num(b), cl=cl, n=n)


def word_add(lo, hi, total):
    def mk():
        a, b = ri(lo, hi), ri(lo, hi)
        if a + b > total:
            return None
        if a + b > 1000:
            t, unit = ch(BIG_ADD)
            q = t.format(a=num(a), b=num(b))
        else:
            n, cl = thing()
            q = _story(ch(ADD_T), a, b, cl, n)
            unit = cl
        s = a + b
        return mcq(q, "%s %s" % (num(s), unit), ["%s %s" % (num(v), unit) for v in (abs(a - b), s + 1, s - 1, s + 10, a) if v > 0],
                   "%s + %s = %s (%s)" % (num(a), num(b), num(s), unit))
    return named(mk, "word_add")


def word_sub(lo, hi):
    def mk():
        a = ri(lo, hi)
        b = ri(1, a - 1)
        if a > 1000:
            t, unit = ch(BIG_SUB)
            q = t.format(a=num(a), b=num(b))
        else:
            n, cl = thing()
            q = _story(ch(SUB_T), a, b, cl, n)
            unit = cl
        d = a - b
        return mcq(q, "%s %s" % (num(d), unit), ["%s %s" % (num(v), unit) for v in (a + b, d + 1, d - 1, d + 10, b) if v > 0 and v != d],
                   "%s − %s = %s (%s)" % (num(a), num(b), num(d), unit))
    return named(mk, "word_sub")


MUL_T = [("กล่องหนึ่งมีขนม {a} ชิ้น {b} กล่องมีขนมกี่ชิ้น", "ชิ้น", 60),
         ("ข้าวสารกระสอบละ {a} กิโลกรัม {b} กระสอบหนักกี่กิโลกรัม", "กิโลกรัม", 100),
         ("รถตู้คันหนึ่งนั่งได้ {a} คน รถตู้ {b} คันนั่งได้กี่คน", "คน", 15),
         ("สมุดราคาเล่มละ {a} บาท ซื้อ {b} เล่มต้องจ่ายเงินกี่บาท", "บาท", 60),
         ("แถวหนึ่งปลูกต้นไม้ {a} ต้น {b} แถวมีต้นไม้กี่ต้น", "ต้น", 300),
         ("โรงงานผลิตของเล่นได้วันละ {a} ชิ้น {b} วันผลิตได้กี่ชิ้น", "ชิ้น", 99999),
         ("รถบรรทุกขนส้มได้เที่ยวละ {a} กิโลกรัม {b} เที่ยวขนได้กี่กิโลกรัม", "กิโลกรัม", 9999),
         ("ตั๋วรถไฟราคาใบละ {a} บาท ซื้อ {b} ใบต้องจ่ายเงินกี่บาท", "บาท", 2000)]
DIV_T = [("มีขนม {n} ชิ้น แบ่งใส่กล่อง {d} กล่องเท่า ๆ กัน ได้กล่องละกี่ชิ้น", "ชิ้น", 50),
         ("มีข้าวสาร {n} กิโลกรัม แบ่งใส่ถุง {d} ถุงเท่า ๆ กัน ได้ถุงละกี่กิโลกรัม", "กิโลกรัม", 100),
         ("นักเรียน {n} คน เข้าแถว {d} แถวเท่า ๆ กัน ได้แถวละกี่คน", "คน", 60),
         ("เชือกยาว {n} เมตร ตัดเป็น {d} เส้นยาวเท่า ๆ กัน ได้เส้นละกี่เมตร", "เมตร", 500),
         ("หนังสือ {n} เล่ม จัดใส่ชั้น {d} ชั้นเท่า ๆ กัน ได้ชั้นละกี่เล่ม", "เล่ม", 200),
         ("มีเงิน {n} บาท แบ่งให้ลูก {d} คนเท่า ๆ กัน ได้คนละกี่บาท", "บาท", 9999),
         ("โรงงานผลิตของเล่นได้ {n} ชิ้นใน {d} วัน วันละเท่า ๆ กัน ผลิตได้วันละกี่ชิ้น", "ชิ้น", 99999)]


def word_mul(alo, ahi, blo, bhi):
    def mk():
        t, unit, cap_ = ch(MUL_T)
        a, b = ri(alo, ahi), ri(blo, bhi)
        if a > cap_ or (unit == "คน" and a < 8):
            return None
        r = a * b
        return mcq(t.format(a=num(a), b=num(b)), "%s %s" % (num(r), unit), ["%s %s" % (num(x), unit) for x in (a + b, r + a, r - a, r + 10) if x > 0],
                   "%s × %s = %s (%s)" % (num(a), num(b), num(r), unit))
    return named(mk, "word_mul")


def word_div(qlo, qhi, dlo, dhi):
    def mk():
        t, unit, cap_ = ch(DIV_T)
        d, q = ri(dlo, dhi), ri(qlo, qhi)
        if q > cap_:
            return None
        n = d * q
        return mcq(t.format(n=num(n), d=num(d)), "%s %s" % (num(q), unit), ["%s %s" % (num(x), unit) for x in (n - d, q + 1, q + 10, q - 1) if x > 0],
                   "%s ÷ %s = %s (%s)" % (num(n), num(d), num(q), unit))
    return named(mk, "word_div")


# ------------------------------------------------------------ 数・位取り
HANG = ["หลักหน่วย", "หลักสิบ", "หลักร้อย", "หลักพัน", "หลักหมื่น", "หลักแสน", "หลักล้าน", "หลักสิบล้าน", "หลักร้อยล้าน"]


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
            return mcq("ในจำนวน %s เลขโดด %d อยู่ในหลักใด" % (num(n), dgt), HANG[pos],
                       [HANG[x] for x in sorted((x for x in range(len(HANG)) if x != pos and x <= len(ds)), key=lambda x: abs(x - pos))[:3]],
                       "นับจากขวาไปซ้าย: หลักหน่วย หลักสิบ หลักร้อย … เลขโดด %d อยู่ใน%s" % (dgt, HANG[pos]))
        val = dgt * 10 ** pos
        return mcq("ในจำนวน %s เลขโดด %d มีค่าเท่าใด" % (num(n), dgt), num(val),
                   ([num(dgt * 10 ** x) for x in (pos - 1, pos + 1, pos + 2) if x >= 0] + [num(dgt)]) if pos else [num(dgt * 10), num(dgt * 100), num(n)],
                   "เลขโดด %d อยู่ใน%s จึงมีค่า %s" % (dgt, HANG[pos], num(val)))
    return named(mk, "place_value")


def expand(lo, hi):
    """รูปกระจาย"""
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
            return mcq("เขียน %s ในรูปกระจาย" % num(n), right, [w1, w2, w3], "%s = %s" % (num(n), right))
        return mcq("%s เท่ากับจำนวนใด" % right, num(n), [num(sum(p // 10 if p >= 10 else p for p in parts)), num(n * 10), num(n + 10 ** (len(str(n)) - 1)) if str(n)[0] != "9" else num(n - 10 ** (len(str(n)) - 1))],
                   "%s = %s" % (right, num(n)))
    return named(mk, "expand")


def read_num(lo, hi):
    """อ่านจำนวน・เขียนตัวเลข"""
    def mk():
        n = ri(lo, hi)
        s = str(n)
        if s.count("0") == 0 and ri(0, 1):
            return None
        sw = int(s[:-2] + s[-1] + s[-2]) if s[-1] != s[-2] else n + 1
        cands = [x for x in (sw, n + 10 ** (len(s) - 2), n - 1, n + 100) if x != n and x > 0]
        if ri(0, 1):
            return mcq("จำนวน %s อ่านว่าอย่างไร" % num(n), say(n), [say(x) for x in cands], "%s อ่านว่า %s" % (num(n), say(n)))
        return mcq("«%s» เขียนเป็นตัวเลขได้อย่างไร" % say(n), num(n), [num(x) for x in cands], "%s เขียนเป็น %s" % (say(n), num(n)))
    return named(mk, "read_num")


def compare(lo, hi):
    def mk():
        a = ri(lo, hi)
        b = a + ch([-1, 1]) * ch([1, 10, 100, 1000, 9, 90, 900]) if ri(0, 1) else ri(lo, hi)
        if b == a or b < lo:
            return None
        sg = "&gt;" if a > b else "&lt;"
        op = "&lt;" if a > b else "&gt;"
        right = "%s %s %s" % (num(a), sg, num(b))
        return mcq("เติมเครื่องหมาย &gt; &lt; หรือ = ลงใน ☐ : %s ☐ %s" % (num(a), num(b)), right,
                   ["%s %s %s" % (num(a), op, num(b)), "%s = %s" % (num(a), num(b)), "%s %s %s" % (num(b), sg, num(a))],
                   "เปรียบเทียบเลขโดดทีละหลักจากซ้ายไปขวา: %s" % right)
    return named(mk, "compare")


ROUND_NAME = {10: "เต็มสิบ", 100: "เต็มร้อย", 1000: "เต็มพัน", 10000: "เต็มหมื่น", 100000: "เต็มแสน", 1000000: "เต็มล้าน"}
ROUND_LOOK = {10: "หลักหน่วย", 100: "หลักสิบ", 1000: "หลักร้อย", 10000: "หลักพัน", 100000: "หลักหมื่น", 1000000: "หลักแสน"}


def rounding(lo, hi, places):
    """ค่าประมาณเป็นจำนวนเต็มสิบ เต็มร้อย …"""
    def mk():
        p = ch(places)
        n = ri(lo, hi)
        if n % p == 0:
            return None
        r = (n + p // 2) // p * p
        down = n // p * p
        dgt = n // (p // 10) % 10
        w = [down if r != down else down + p, r + p, r - p if r - p > 0 else r + 2 * p, n // (p // 10) * (p // 10) if p >= 100 else n - n % 10 + 10]
        return mcq("ค่าประมาณเป็นจำนวน%sของ %s คือข้อใด" % (ROUND_NAME[p], num(n)), num(r), [num(x) for x in w if x != r and x >= 0],
                   "ดูเลขโดดใน%s คือ %d ซึ่ง%s 5 จึงปัด%s ได้ %s" % (ROUND_LOOK[p], dgt, "มากกว่าหรือเท่ากับ" if dgt >= 5 else "น้อยกว่า",
                                                              "ขึ้น" if r > n else "ทิ้ง", num(r)))
    return named(mk, "rounding")
