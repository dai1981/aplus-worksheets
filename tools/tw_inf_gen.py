# -*- coding: utf-8 -*-
"""台灣 / 資訊科技：出題函式（仿 pl_inf_gen，繁體中文、台灣用語）。
fn(R) -> item 或 None。Python 程式會實際執行以求得答案。"""
import math
from sci_common import item
from tw_common import num
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "這個程式會輸出什麼？"


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


def mil(n):
    return num(int(n))


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def _f(x, d):
    if isinstance(x, int) or float(x).is_integer():
        return ("−" if x < 0 else "") + mil(abs(int(round(x))))
    s = ("%." + str(d) + "f") % x
    return s.rstrip("0").rstrip(".")


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    a = _f(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        if (w < 0 and not neg) or w == 0:
            continue
        s = _f(w, d)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("%", "°", "") else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = _blank(lines, a, "tw")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ 數字系統
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("二進位數 <b>%s</b>₂ 等於十進位的多少？" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "把是 1 的位數的位值加起來：%s = %d。" % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("十進位數 <b>%d</b> 用二進位怎麼表示？" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "連續除以 2，把餘數由下往上讀：%d = %s₂。" % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("十六進位數 <b>%s</b>₁₆ 等於十進位的多少？" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d。" % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("十進位數 <b>%d</b> 用十六進位怎麼表示？" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d，所以是 %s₁₆。" % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("二進位數 <b>%s</b>₂ 用十六進位怎麼表示？" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "每 4 個位元一組：%s %s → %s。" % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("用 <b>%d 個位元</b>最大可以表示哪一個正整數？" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "共有 2^%d = %s 種組合，可以表示 0 到 %s。" % (w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("用二進位計算：<b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d，二進位是 %s（注意進位）。" % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("在 ASCII 碼中，字母「A」的編碼是 65。字母「%s」的編碼是多少？" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "字母的編碼是連續的：65 + %d = %d。" % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("在 ASCII 碼中，字母「a」的編碼是 97。字母「%s」的編碼是多少？" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d。" % (ord(c) - 97, ord(c)))
    w = R.choice(["資訊", "台灣", "程式", "cat", "Python", "AI", "電腦", "台北101", "hello", "我愛你", "NT$100", "ok好"])
    n = len(w.encode("utf-8"))
    return nq("文字 <b>%s</b> 用 UTF-8 編碼會占幾個位元組？" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "英文字母、數字和符號各占 1 個位元組，中文字各占 3 個位元組。合計：%d。" % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("一張 <b>%s × %s</b> 像素的影像共有多少個像素？" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s。" % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("一張 <b>%s × %s</b> 像素的 RGB 影像（每個像素 3 個位元組），不壓縮時大約是多少 MB（1 MB = 10⁶ 位元組）？" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s 位元組。" % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("每個像素用 <b>%d 個位元</b>表示顏色，最多可以表示幾種顏色？" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "組合數是 2^%d = %s。" % (bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("KB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("<b>%d %s</b> 是多少位元組（以 1 KB = 1000 位元組計算）？" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s 位元組。" % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("<b>%d 個位元組</b>是多少個位元？" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 位元組 = 8 位元：%d × 8 = %d。" % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("容量 <b>%d GB</b> 的隨身碟，每個檔案 %d MB，最多可以存幾個檔案（1 GB = 1000 MB）？" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB，%s ÷ %d = %s。" % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("<b>%d KiB</b> 是多少位元組（1 KiB = 1024 位元組）？" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1024 = %s。" % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("WB") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("一列白色（W）和黑色（B）的像素是 <b>%s</b>。用 RLE（先寫個數，再寫顏色）壓縮後是什麼？" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "數一數同一個顏色連續出現幾次：%s。" % enc)
    return sq("RLE 編碼 <b>%s</b> 代表哪一列像素？" % enc, s, [s[::-1] if s[::-1] != s else s + "W", s[1:] + s[0] if s[1:] + s[0] != s else s + "B", "".join("B" if c == "W" else "W" for c in s)],
              "每個顏色重複的次數，就是它前面的數字。")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("用 8 位元的 2 的補數表示 <b>−%d</b>，是哪一個？" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "%d = %s，把每個位元反轉（%s）再加 1：%s。" % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("8 位元的 2 的補數 <b>%s</b> 代表哪一個整數？" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "最高位元是 1，所以是負數：%d − 256 = %d。" % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("用 <b>%d 位元</b>的 2 的補數，最小可以表示哪一個整數？" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "%d 位元的範圍是 −%s 到 %s。" % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("用 <b>%d 位元</b>的 2 的補數，最大可以表示哪一個整數？" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "%d 位元的範圍是 −%s 到 %s。" % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ 邏輯
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "逐一判斷每個比較：<b>and</b> 兩個都成立才是 True，<b>or</b> 至少一個成立就是 True，<b>not</b> 會把真假反過來。")


GATE = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def gate(R):
    g = R.choice(sorted(GATE))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = GATE[g](x, y)
        return sq("<b>%s</b> 閘的輸入為 A = %d、B = %d 時，輸出是什麼？" % (g, x, y), str(v), [str(1 - v), "2", "無法判斷"], "%s 的真值表中，(%d, %d) 的輸出是 %d。" % (g, x, y, v))
    c = sum(GATE[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("兩個輸入的 <b>%s</b> 閘，真值表中有幾列的輸出是 1？" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "檢查 4 種輸入組合：輸出為 1 的有 %d 種。" % c)


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "一行一行執行指定敘述。")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// 是取商的整數部分，% 是取餘數。")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n 依序變成 %d、%d、%d。" % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** 是次方，/ 的結果一定是浮點數（float）。")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'你好'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'台中'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "在 Python 中，%s 的型態是 %s。" % (v, t), q="變數 x 的資料型態是什麼？")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) 會產生 %d 到 %d（不含最後的數）：s = %d。" % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "把 %d 一直整除以 %d 到變成 0，計算做了幾次。" % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "巢狀迴圈：%d × %d = %d。" % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "數一數大於 %d 的元素。" % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('負數')", "elif n < 10:", "  print('小')", "elif n < 20:", "  print('中')", "else:", "  print('大')"],
                 ["負數", "小", "中", "大"], "Python 依序檢查條件，只執行第一個成立的區塊。")


def grade_if(R):
    x = R.randint(10, 100)
    return pyout(["score = %d" % x, "if score >= 90:", "  print('優')", "elif score >= 80:", "  print('甲')", "elif score >= 60:", "  print('及格')", "else:", "  print('不及格')"],
                 ["優", "甲", "及格", "不及格"], "把分數（%d）依序和 90、80、60 比較。" % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "索引從 0 開始：t[%d] 是第 %d 個元素。" % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] 是最後一個元素，t[0] 是第一個。")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append 會在最後加入一個元素，所以長度加 1。")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "這個串列生成式只取偶數，再把每個數乘以 2。")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "切片 t[%d:%d] 不包含索引 %d。" % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "這是找最大值的演算法：m 記住目前為止最大的值。")


NAMES = ["小明", "小美", "家豪", "怡君", "冠宇", "雅婷", "柏翰", "心怡"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NAMES, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "用鍵（key）取出對應的值。")
    if k == 1:
        return pyout([D, "d['子軒'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "加入一個新的鍵，就多一組資料，所以現在有 4 組。")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "迴圈會走過每一個鍵，d[c] 是那個鍵的值。")
    if k == 3:
        u = R.randint(12, 15)
        return pyout(["s = {'name': '%s', 'age': %d, 'score': %d}" % (nn[0], u, vv[1]), "print(s['score'] + s['age'])"],
                     [u, vv[1], vv[1] + u + 1, "%s%d" % (nn[0], vv[1])], "一筆紀錄有多個有名稱的欄位；這裡把分數和年齡相加。")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["子軒"])], ["True", "False", "None", "KeyError"], "in 會檢查字典中有沒有這個鍵。")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d，接著 f(%d) = %d。" % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def total(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(total(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d。" % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(a, b):", "  return a * b", "print(area(%d, %d) + area(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "同一個函式計算兩個長方形的面積：%d + %d = %d。" % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d，g(%d) = %d。" % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["computer", "algorithm", "python", "keyboard", "variable", "program", "internet", "taiwan"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len 會傳回字元的個數。")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "切片 s[1:4] 包含索引 1、2、3。")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "數一數「%s」出現幾次：%d 次。" % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "切片 [::-1] 會把字串反過來。")


# ------------------------------------------------------------ 除錯
def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('總和:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('總和:', s"}[bad]
        why = {1: "for 那一行的最後少了冒號", 2: "迴圈裡的那一行必須縮排", 3: "少了右括號"}[bad]
    elif k == 1:
        L2 = ["age = input('年齡：')", "year = 2026 - age", "print(year)"]
        bad, why = 1, "input 傳回的是字串，要先用 int(age) 轉成整數"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "這個串列只有索引 0、1、2，t[3] 不存在"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('相等')"]
        bad, why = 1, "比較要用 ==，不是 ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 沒有縮排，在迴圈外面，所以迴圈永遠不會結束"
    opts = ["第 %d 行" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("程式沒有錯誤")
    return sq(code(L2) + "這個程式有一個錯誤。錯誤在第幾行？", "第 %d 行" % (bad + 1), [o for o in opts if o != "第 %d 行" % (bad + 1)],
              "錯誤在第 %d 行：%s。" % (bad + 1, why))


# ------------------------------------------------------------ 經典演算法
def insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("用插入排序法排序 %s。插入索引 1 到 %d 的元素之後，串列變成什麼？" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "做了 %d 步之後，前 %d 個元素已經排好。" % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("用選擇排序法排序 %s。做完 %d 輪之後，串列變成什麼？" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "每一輪在還沒排序的部分找出最小值，和那部分的第一個元素交換。")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("用氣泡排序法（由小到大）排序 %s。第一輪結束後，串列變成什麼？" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "相鄰兩個比較，順序錯就交換；第一輪結束時，最大的值會到最後面。")
    return nq("用氣泡排序法（由小到大）排序 %s。第一輪會交換幾次？" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "數一數交換的相鄰組數：%d 次。" % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("用循序搜尋從頭開始在 %s 中找 <b>%d</b>，找到之前要比較幾次？" % (lst(xs), x), i + 1,
                  [i, 8, i + 2, 8 - i], "", "一個一個比較：%d 在第 %d 個位置。" % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("在長度 <b>%s</b> 的已排序串列中做二分搜尋，最多要比較幾次？" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "每比較一次就把範圍減半：大約 log₂(n) + 1 = %d 次。" % c)
    t = sorted(R.sample(range(1, 99), 9))
    x = R.choice(t)
    g, d, s = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        s.append(t[m])
        if t[m] == x:
            break
        if t[m] < x:
            g = m + 1
        else:
            d = m - 1
    return nq("用二分搜尋在 %s 中找 <b>%d</b>（中間 = (左 + 右) // 2）。%d 會和幾個值比較？" % (lst(t), x, x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "比較的值依序是：%s。" % "、".join(map(str, s)))


def complexity(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("一個 O(n²) 的演算法在 n = %s 時要 1 秒。n = %s 時大約要幾秒？" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "秒",
                  "n 變成 %d 倍，時間變成 %d² = %d 倍。" % (f, f, f * f))
    if k == 1:
        return nq("一個 O(n) 的演算法在 n = %s 時要 2 秒。n = %s 時大約要幾秒？" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "秒",
                  "線性時間和 n 成正比：%d × 2 = %d。" % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>\u00a0\u00a0for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("在已排序串列中做二分搜尋", "O(log n)"), ("選擇排序", "O(n²)"), ("合併排序", "O(n log n)"), ("在串列中找最大值", "O(n)")]
    c, a = R.choice(xs)
    return sq("<b>%s</b> 的時間複雜度是什麼？" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "看運算次數隨 n 怎麼增加：%s。" % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def recursion(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f 計算階乘：%d! = %d。" % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p 計算次方：%d^%d = %d。" % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s 把 %d 的每一位數字加起來。" % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "函式 f 總共會被呼叫幾次（包含第一次呼叫）？",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "n ≥ 2 時每次呼叫都會再呼叫 f 兩次：f(%d) 共呼叫 %d 次。" % (n, _calls(n)))


def stack_queue(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("pop" if k == 0 else "dequeue")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("push(%d)" if k == 0 else "enqueue(%d)") % x)
    if not st or not out:
        return None
    name = "對一個空的堆疊" if k == 0 else "對一個空的佇列"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("%s依序做了：%s。下一次取出的會是哪一個元素？" % (name, "、".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "堆疊是後進先出（LIFO），佇列是先進先出（FIFO）。")
    return sq("%s依序做了：%s。最後一次取出的是哪一個元素？" % (name, "、".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "依序執行每個操作（%s）。" % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ 圖與樹
def _graph(R):
    s = list("ABCDEF")[:R.randint(5, 6)]
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 3)):
        p = tuple(sorted(R.sample(s, 2)))
        e.add(p)
    return s, sorted(e)


def graph(R):
    s, e = _graph(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = "、".join("%s–%s" % p for p in e)
    k = R.randrange(5)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("無向圖的邊有：%s。頂點 <b>%s</b> 的分支度是多少？" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s 和 %s 相連。" % (x, "、".join(adj[x])))
    if k == 1:
        return nq("無向圖的邊有：%s。這個圖共有幾條邊？" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "數一數清單裡的邊：%d 條。" % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("無向圖的邊有：%s。所有頂點的分支度總和是多少？" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "每條邊在兩端各算一次：2 × %d = %d。" % (len(e), tot))
    dist = {"A": 0}
    q = ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    if k == 3:
        x = R.choice(s[1:])
        return nq("圖的邊有：%s。從 A 到 <b>%s</b> 的最短路徑經過幾條邊？" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "從 A 出發，一層一層往鄰居走；走 %d 步到達 %s。" % (dist[x], x))
    seen, q = ["A"], ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in seen:
                seen.append(y)
                q.append(y)
    dfs = []

    def go(x):
        dfs.append(x)
        for y in adj[x]:
            if y not in dfs:
                go(y)
    go("A")
    return sq("圖的邊有：%s。從 A 開始做廣度優先搜尋（BFS，鄰居依字母順序），拜訪頂點的順序是什麼？" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "BFS 先拜訪 A 的所有鄰居，再拜訪鄰居的鄰居（使用佇列）。")


def tree(R):
    vals = R.sample(range(1, 60), R.randint(6, 8))
    t = None

    def ins(t, v):
        if t is None:
            return [v, None, None]
        if v < t[0]:
            t[1] = ins(t[1], v)
        else:
            t[2] = ins(t[2], v)
        return t
    for v in vals:
        t = ins(t, v)

    def h(t):
        return 0 if t is None else 1 + max(h(t[1]), h(t[2]))

    def pre(t):
        return [] if t is None else [t[0]] + pre(t[1]) + pre(t[2])

    def ino(t):
        return [] if t is None else ino(t[1]) + [t[0]] + ino(t[2])

    def leaf(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else leaf(t[1]) + leaf(t[2]))
    q = "把 %s 依序插入一棵空的二元搜尋樹（BST）。" % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "這棵樹的高度是多少（只有根的樹高度為 1）？", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "高度是從根到最遠的葉子路徑上的節點數：%d。" % h(t))
    if k == 1:
        f = leaf(t)
        return nq(q + "這棵樹有幾個葉節點（沒有子節點的節點）？", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "數一數沒有左子節點也沒有右子節點的節點：%d 個。" % f)
    if k == 2:
        return sq(q + "中序走訪（左子樹 → 根 → 右子樹）的結果是什麼？", " ".join(map(str, ino(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "二元搜尋樹的中序走訪會由小到大輸出。")
    return sq(q + "前序走訪（根 → 左子樹 → 右子樹）的結果是什麼？", " ".join(map(str, pre(t))), [" ".join(map(str, ino(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "前序走訪：先根，再左子樹，最後右子樹。")


# ------------------------------------------------------------ 自動機
def automaton(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("一個自動機有「偶數」（初始狀態）和「奇數」兩個狀態。讀到 1 就換狀態，讀到 0 就不變。讀完 <b>%s</b> 後在哪個狀態？" % s,
                  "偶數" if par else "奇數", ["奇數" if par else "偶數", "讀到第一個 0 就停止", "每讀到 0 就回到初始狀態"], "這個字串有 %d 個 1，所以狀態改變了 %d 次。" % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["刷卡", "推閘門"]) for _ in range(R.randint(4, 7))]
        st = "關閉"
        n = 0
        for e in seq:
            if st == "關閉" and e == "刷卡":
                st = "開啟"
            elif st == "開啟" and e == "推閘門":
                st = "關閉"
                n += 1
        q = ("捷運的閘門一開始是<b>關閉</b>的。刷卡會打開閘門；推開啟的閘門可以讓一個人通過，然後閘門再關閉；其他情況狀態不變。事件依序是：%s。" % "、".join(seq))
        if R.random() < 0.5:
            return sq(q + "最後閘門是什麼狀態？", st, ["開啟" if st == "關閉" else "關閉", "故障", "沒有狀態"], "照著狀態轉移表，一個事件一個事件追蹤。")
        return nq(q + "共有幾個人通過閘門？", n, [n + 1, seq.count("刷卡"), seq.count("推閘門"), n + 2], "", "只有推開啟的閘門時才有人通過：%d 人。" % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("一個自動機只接受以「ab」結尾的字串（由 a 和 b 組成）。字串 <b>%s</b> 會被接受嗎？" % w, "會" if ok else "不會",
              ["不會" if ok else "會", "只有開頭是 a 才會", "要看字串的長度"], ("%s 以「ab」結尾。" if ok else "%s 不是以「ab」結尾。") % w)


# ------------------------------------------------------------ 網路
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("裝置 <b>%s/%d</b> 的網路位址是什麼？" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "/%d 表示保留前 %d 個位元（%d 個位元組），其餘都變成 0。" % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("一個 <b>/%d</b> 的網路最多可以分配給幾台裝置？" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "主機部分有 %d 個位元：2^%d − 2 = %s（扣掉網路位址和廣播位址）。" % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("裝置 <b>%s</b> 和 <b>%s</b> 的子網路遮罩都是 /%d。它們在同一個網路嗎？" % (addr, o, m), "是" if same else "不是", ["不是" if same else "是", "要有路由器才是", "無法判斷"],
              "比較兩個位址的前 %d 個位元組（遮罩涵蓋的部分）。" % (m // 8))


def speed(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("用頻寬 <b>%d Mbps</b> 的網路傳送 <b>%d MB</b> 的檔案，需要幾秒？" % (d, mb), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "秒",
              "%d MB = %s Mb，%s ÷ %d = %d 秒。" % (mb, mil(mb * 8), mil(mb * 8), d, t))


def packet(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("把 <b>%s 位元組</b>的檔案切成封包，每個封包最多裝 <b>%s 位元組</b>的資料。需要幾個封包？" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s ÷ %s，無條件進位：%d 個。" % (mil(f), mil(p), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("一則訊息的封包依序 %s 到達，每個封包都有序號。接收端的電腦會怎麼做？" % "、".join(map(str, order)),
                  "依照序號排好封包，組回訊息", ["丟掉順序不對的封包", "照到達的順序顯示訊息", "要求整則訊息重送"],
                  "有序號，就算封包到達的順序不同，也能正確組回訊息。")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("一則訊息分成 <b>%d 個封包</b>傳送，途中遺失了 %d 個。需要重送幾個封包？" % (n, p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "只要重送遺失的封包：%d 個。" % p)


# ------------------------------------------------------------ 資料與試算表
def sheet(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "儲存格公式 <b>=SUM(A1:A4)</b> 會顯示什麼？", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "A1 到 A4 的總和：%d。" % sum(A))
    if k == 1:
        return nq(tab + "儲存格公式 <b>=MAX(B1:B4)</b> 會顯示什麼？", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "B1 到 B4 的最大值是 %d。" % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "公式 <b>=A%d*B%d</b> 會顯示什麼？" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d。" % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "公式 <b>=COUNTIF(A1:A4,\"&gt;%d\")</b> 會顯示什麼？" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "數一數大於 %d 的儲存格。" % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "公式 <b>=AVERAGE(B1:B4)</b> 會顯示什麼？", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) ÷ 4 = %d。" % (" + ".join(map(str, B_)), s // 4))
    return sq("C1 的公式是 <b>=A1+B$1</b>。複製到 C3 之後，公式會變成什麼？", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "相對參照 A1 會變成 A3；B$1 的 $ 固定了列號 1。")


STUDENTS = [("小明", "701", 85), ("小美", "702", 70), ("家豪", "701", 92), ("怡君", "703", 65), ("冠宇", "702", 78), ("雅婷", "703", 74), ("柏翰", "701", 81), ("心怡", "702", 96)]


def sql_tab(rows):
    return "<b>Student</b><table class='sn-table'><tr><th>name</th><th>class</th><th>score</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(STUDENTS, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([70, 75, 80, 85])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "這個查詢會傳回幾筆資料？<span class='code'>SELECT name FROM Student WHERE score &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "只留下分數在 %d 以上的資料。" % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "這個查詢的結果是什麼？<span class='code'>SELECT MAX(score) FROM Student WHERE class = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 100], "", "%s 班的最高分是 %d。" % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "這個查詢的結果是什麼？<span class='code'>SELECT COUNT(DISTINCT class) FROM Student;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT 讓每個班級只算一次。")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        return sq(sql_tab(rows) + "結果的第一列是誰的名字？<span class='code'>SELECT name FROM Student ORDER BY score;</span>", o[0][0], [o[-1][0], rows[0][0] if rows[0][0] != o[0][0] else rows[1][0], o[1][0]],
                  "ORDER BY 沒有指定時是由小到大（遞增）排序。")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "這個查詢會傳回幾筆資料？<span class='code'>SELECT class, COUNT(*) FROM Student GROUP BY class;</span>", len(g), [6, len(g) + 1, max(g.values()) if max(g.values()) != len(g) else 5, 1], "",
              "GROUP BY 會為每個不同的班級產生一列。")


def stats(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "排序後中間的元素就是中位數：%d。" % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "全距是最大值減最小值：%d − %d。" % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum 把數值加總，// 取平均數的整數部分：%d // %d。" % (tot, len(xs)))


# ------------------------------------------------------------ 資訊安全與加密
def caesar(R):
    w = R.choice(["SECRET", "PYTHON", "ROUTER", "BINARY", "TAIWAN", "SCHOOL", "KEY", "CODE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("用凱撒密碼、金鑰 %d（往後移，26 個英文字母）加密 <b>%s</b>，密文是什麼？" % (k, w), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "每個字母往後移 %d 個位置。" % k)
    return sq("密文 <b>%s</b> 是用凱撒密碼、金鑰 %d 加密的（26 個英文字母）。明文是什麼？" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "每個字母往前移 %d 個位置。" % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("逐位元計算：<b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR 在兩個位元不同時才是 1。")


SYMB = [(36, "小寫字母和數字"), (52, "大寫和小寫字母"), (62, "大寫字母、小寫字母和數字")]


def password(R):
    k = R.randrange(6)
    if k == 3:
        m, nm = R.choice(SYMB)
        n = R.choice([2, 3])
        return nq("密碼長度 %d，每個字元從 %d 種符號（%s）中選。可以組成幾種不同的密碼？" % (n, m, nm), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), m * m * n * 2], "",
                  "每個位置有 %d 種可能，共 %d 個位置：%d^%d = %s。" % (m, n, m, n, mil(m ** n)))
    if k == 4:
        m, nm = R.choice(SYMB + [(10, "數字"), (26, "小寫字母")])
        return nq("密碼的字元從「%s」（共 %d 種）中選。密碼<b>多一個字元</b>，可能的密碼數會變成幾倍？" % (nm, m), m, [2, m + 1, m * 2, m - 1], "",
                  "新的位置有 %d 種可能，所以變成 %d 倍。" % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("一個程式<b>每秒可以試 %s 組密碼</b>。要試完所有 %d 位數的 PIN 碼，最差的情況要幾秒？" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "秒",
                  "共有 10^%d = %s 種可能；%s ÷ %s = %s 秒。" % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("<b>%d 位數</b>的 PIN 碼（每位 0～9）共有幾種？" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "每個位置有 10 種可能：10^%d = %s。" % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("密碼由 <b>%d 個小寫英文字母</b>（26 個）組成。可以組成幾種不同的密碼？" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "每個位置有 26 種可能：26^%d = %s。" % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("一個程式<b>每秒可以試 %s 組密碼</b>。密碼長度 %d，每個字元從 %d 種符號中選。最差的情況要幾秒才能試完？" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "秒", "%d^%d = %s 組；%s ÷ %s = %s 秒。" % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ 平行運算
def parallel(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("一件工作用 1 個處理器要 <b>%d 分鐘</b>，而且可以平均分成互不相關的部分。用 <b>%d 個</b>處理器，理想上要幾分鐘？" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "分鐘", "每個處理器同時做 1/%d 的工作：%d ÷ %d = %d。" % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("一個程式有 <b>%d 秒</b>只能依序執行的工作，和 <b>%d 秒</b>可以分給多個處理器的工作。用 %d 個處理器要幾秒？" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "秒", "依序執行的部分無法加速：%d + %d ÷ %d = %d。" % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("一個檔案存放在 <b>%d 台伺服器</b>上，每一部分都有 %d 份副本。最差的情況下，最多可以同時有幾台伺服器故障而不遺失任何部分？" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "某一部分的 %d 份副本全部同時故障才會遺失，所以 %d 台故障還是安全的。" % (d, d - 1))


# ------------------------------------------------------------ 機器人
DIR = ["北", "東", "南", "西"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["前進", "前進", "右轉", "左轉"])
        cmds.append(c)
        if c == "前進":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "右轉":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "機器人在 (0, 0)，面向<b>北</b>。「前進」移動一格，「右轉」和「左轉」原地轉 90°。指令依序是：%s。" % "、".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "機器人最後停在哪裡？", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "依序執行指令，並記住機器人面向哪個方向。")
    return sq(q + "機器人最後面向哪個方向？", DIR[d], [z for z in DIR if z != DIR[d]], "右轉是順時針轉一個方向，左轉是逆時針。")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["distance = %d" % v, "if distance < %d:" % lim, "  print('停止')", "else:", "  print('前進')"], ["停止", "前進", "轉彎", "錯誤"],
                     "感測器測到 %d 公分，門檻是 %d 公分。" % (v, lim))
    light = R.randint(0, 100)
    return pyout(["light = %d" % light, "if light < 30:", "  print('開燈')", "elif light < 70:", "  print('調暗')", "else:", "  print('關燈')"],
                 ["開燈", "調暗", "關燈", "錯誤"], "程式把光感測器的數值（%d）和門檻 30、70 比較。" % light)


# ------------------------------------------------------------ 人工智慧
def accuracy(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>預測：垃圾郵件</th><th>預測：不是垃圾郵件</th></tr><tr><th>垃圾郵件</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>不是垃圾郵件</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "AI 模型把 %d 封電子郵件分類。分類正確的有幾封？" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "正確 = %d + %d = %d。" % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "這個模型的準確率是多少（四捨五入到整數）？", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "準確率 = 正確數 ÷ 全部 = %d ÷ %d ≈ %d%%。" % (tp + tn, tot, p))


def knn(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["貓", "狗"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    dd = [(p[0] - x) ** 2 + (p[1] - y) ** 2 for p in d]
    if dd[k - 1] == dd[k]:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(sorted(set(vote)), key=vote.count)
    txt = "；".join("(%d, %d) %s" % p for p in pts)
    return sq("訓練資料：%s。用 <b>k = %d</b> 的 k 最近鄰（k-NN，直線距離），點 (%d, %d) 會被分到哪一類？" % (txt, k, x, y),
              a, ["貓" if a == "狗" else "狗", "平手", "都不是"], "最近的點：%s。" % "；".join("(%d, %d) %s" % p for p in d[:k]))


def _xs(v, t):
    return sum(v + i for i in range(t))


def simulate(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["population = %d" % p, "for year in range(%d):" % n, "  population = population * %d" % r, "print(population)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "族群每年變成 %d 倍，共 %d 年：%d × %d^%d。" % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["water = %d" % s, "days = 0", "while water > %d:" % (s - d * n), "  water = water - %d" % d, "  days = days + 1", "print(days)"], [n + 1, n - 1, s // d, d],
                     "水庫每天減少 %d，直到剩下 %d：共 %d 天。" % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, _xs(v, t) + v, v + t, _xs(v, t) - 1],
                 "每一步把速度加到位置上，速度再加 1：%s。" % " + ".join(str(v + i) for i in range(t)))
