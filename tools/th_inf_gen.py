# -*- coding: utf-8 -*-
"""ประเทศไทย / วิทยาการคำนวณ：ฟังก์ชันสร้างโจทย์（ภาษาไทย）。fn(R) -> item หรือ None
บล็อก（ป.4–6）เขียนเป็นข้อความในวงเล็บเหลี่ยม、Python（ม.1–4）รันจริงเพื่อหาคำตอบ"""
import math
from sci_common import item
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "โปรแกรมนี้แสดงผลอะไร"


def it(q, a, wrong, e):
    return item(q, a, list(wrong), e)


def mil(n):
    n = int(n)
    s = "{:,}".format(abs(n))
    return ("−" if n < 0 else "") + s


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
    bf = _blank(lines, a, "th")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ บล็อก（ป.4–6）
DIR = ["ทิศเหนือ", "ทิศตะวันออก", "ทิศใต้", "ทิศตะวันตก"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["เดินหน้า", "เดินหน้า", "เลี้ยวขวา", "เลี้ยวซ้าย"])
        cmds.append(c)
        if c == "เดินหน้า":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "เลี้ยวขวา":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "หุ่นยนต์อยู่ที่ (0, 0) หันหน้าไป<b>ทิศเหนือ</b> คำสั่ง “เดินหน้า” เดิน 1 ช่อง “เลี้ยวขวา” และ “เลี้ยวซ้าย” หมุนอยู่กับที่ 90° คำสั่งตามลำดับคือ %s " % " → ".join(cmds)
    if R.random() < 0.5:
        P = lambda u, v: ("(%d, %d)" % (u, v)).replace("-", "−")
        a = P(x, y)
        return sq(q + "หุ่นยนต์หยุดที่ตำแหน่งใด", a, [P(y, x), P(x + 1, y), P(x, y - 1), P(-x, y)],
                  "ทำทีละคำสั่งตามลำดับ และจำไว้เสมอว่าหุ่นยนต์หันหน้าไปทางใด")
    return sq(q + "สุดท้ายหุ่นยนต์หันหน้าไปทางใด", DIR[d], [z for z in DIR if z != DIR[d]], "เลี้ยวขวาคือหมุนตามเข็มนาฬิกา 1 ทิศ เลี้ยวซ้ายคือหมุนทวนเข็มนาฬิกา 1 ทิศ")


def block_loop(R):
    k = R.randrange(4)
    n, m = R.randint(2, 5), R.randint(2, 4)
    if k == 0:
        L = ["[ตั้งค่า คะแนน เป็น 0]", "[ทำซ้ำ %d ครั้ง]" % n, "  [เปลี่ยนค่า คะแนน ทีละ %d]" % m, "[พูด คะแนน]"]
        return nq(code(L) + "สุดท้ายตัวละครพูดคะแนนเท่าใด", n * m, [n + m, m, n * m + m, n * (m + 1)], "", "บวก %d เข้าไป %d ครั้ง: %d × %d = %d" % (m, n, n, m, n * m))
    if k == 1:
        L = ["[ทำซ้ำ %d ครั้ง]" % n, "  [ทำซ้ำ %d ครั้ง]" % m, "    [ปรบมือ]"]
        return nq(code(L) + "ตัวละครปรบมือทั้งหมดกี่ครั้ง", n * m, [n + m, n, m, n * m + 1], "ครั้ง", "วงในทำ %d ครั้ง วงนอกทำ %d ครั้ง: %d × %d = %d ครั้ง" % (m, n, n, m, n * m))
    if k == 2:
        s = R.choice([3, 4, 5, 6, 8])
        L = ["[ทำซ้ำ %d ครั้ง]" % s, "  [เคลื่อนที่ 50 ก้าว]", "  [หมุนขวา %d องศา]" % (360 // s)]
        names = {3: "สามเหลี่ยมด้านเท่า", 4: "สี่เหลี่ยมจัตุรัส", 5: "ห้าเหลี่ยมด้านเท่า", 6: "หกเหลี่ยมด้านเท่า", 8: "แปดเหลี่ยมด้านเท่า"}
        return sq(code(L) + "เมื่อรันบล็อกนี้ จะได้รูปใด", names[s], [v for kk, v in names.items() if kk != s],
                  "เดินเท่ากัน %d ครั้ง และหมุนครั้งละ %d องศา จึงได้รูป %d ด้าน คือ%s" % (s, 360 // s, s, names[s]))
    a = R.randint(1, 4)
    L = ["[ตั้งค่า x เป็น %d]" % a, "[ทำซ้ำจนกระทั่ง x > 10]", "  [เปลี่ยนค่า x ทีละ %d]" % m]
    xx, c = a, 0
    while not xx > 10:
        xx += m
        c += 1
    return nq(code(L) + "บล็อกในวงทำซ้ำทำงานกี่ครั้ง", c, [c + 1, c - 1 if c > 1 else c + 2, 10 // m, 10], "ครั้ง",
              "x เริ่มที่ %d เพิ่มครั้งละ %d จนเป็น %d จึงหยุด: %d ครั้ง" % (a, m, xx, c))


def block_if(R):
    k = R.randrange(3)
    if k == 0:
        t = R.randint(20, 40)
        lim = R.choice([28, 30, 32])
        L = ["[ตั้งค่า อุณหภูมิ เป็น ค่าจากเซนเซอร์]", "[ถ้า อุณหภูมิ > %d แล้ว]" % lim, "  [เปิดพัดลม]", "[มิฉะนั้น]", "  [ปิดพัดลม]"]
        a = "เปิดพัดลม" if t > lim else "ปิดพัดลม"
        return sq(code(L) + "เมื่อเซนเซอร์วัดได้ <b>%d</b> องศา บล็อกใดทำงาน" % t, a,
                  ["ปิดพัดลม" if a == "เปิดพัดลม" else "เปิดพัดลม", "ทั้งสองบล็อก", "ไม่มีบล็อกใดทำงาน"],
                  "%d %s %d เงื่อนไขจึง%s" % (t, "มากกว่า" if t > lim else "ไม่มากกว่า", lim, "เป็นจริง" if t > lim else "เป็นเท็จ"))
    if k == 1:
        n = R.randint(1, 30)
        L = ["[ถ้า (ตัวเลข mod 2) = 0 แล้ว]", "  [พูด “คู่”]", "[มิฉะนั้น]", "  [พูด “คี่”]"]
        a = "คู่" if n % 2 == 0 else "คี่"
        return sq(code(L) + "เมื่อตัวเลขคือ <b>%d</b> ตัวละครพูดว่าอะไร" % n, a, ["คี่" if a == "คู่" else "คู่", "ไม่พูดอะไร", "คู่ และ คี่"],
                  "%d หารด้วย 2 เหลือเศษ %d" % (n, n % 2))
    v = R.randint(0, 100)
    L = ["[ถ้า แสง < 30 แล้ว]", "  [เปิดไฟสว่างมาก]", "[มิฉะนั้น ถ้า แสง < 70 แล้ว]", "  [เปิดไฟหรี่]", "[มิฉะนั้น]", "  [ปิดไฟ]"]
    a = "เปิดไฟสว่างมาก" if v < 30 else ("เปิดไฟหรี่" if v < 70 else "ปิดไฟ")
    return sq(code(L) + "เมื่อเซนเซอร์แสงวัดได้ <b>%d</b> บล็อกใดทำงาน" % v, a, [x for x in ["เปิดไฟสว่างมาก", "เปิดไฟหรี่", "ปิดไฟ", "ไม่มีบล็อกใดทำงาน"] if x != a],
              "ตรวจเงื่อนไขจากบนลงล่าง และทำเฉพาะบล็อกแรกที่เงื่อนไขเป็นจริง")


TASKS = [(["ต้มน้ำให้เดือด", "เปิดฝาถ้วยบะหมี่", "เทน้ำร้อนลงไป", "รอ 3 นาที"], "การทำบะหมี่กึ่งสำเร็จรูป"),
         (["บีบยาสีฟันใส่แปรง", "แปรงฟัน", "บ้วนปาก", "ล้างแปรงสีฟัน"], "การแปรงฟัน"),
         (["ใส่ดินลงในกระถาง", "หยอดเมล็ด", "กลบดิน", "รดน้ำ"], "การปลูกต้นไม้"),
         (["เปิดคอมพิวเตอร์", "ลงชื่อเข้าใช้", "เปิดโปรแกรม", "บันทึกไฟล์"], "การทำงานด้วยคอมพิวเตอร์"),
         (["หยิบขนมปัง 2 แผ่น", "ทาแยมบนขนมปัง", "ประกบขนมปัง", "ตัดครึ่ง"], "การทำแซนด์วิชแยม"),
         (["มองสัญญาณไฟ", "รอไฟเขียวสำหรับคนข้าม", "มองซ้ายและขวา", "เดินข้ามทางม้าลาย"], "การข้ามถนน"),
         (["ล้างข้าวสาร", "ใส่ข้าวและน้ำในหม้อหุงข้าว", "กดปุ่มหุง", "รอจนข้าวสุก"], "การหุงข้าว"),
         (["เลือกรูปภาพ", "ตกแต่งรูปภาพ", "เขียนคำบรรยาย", "โพสต์ลงเว็บไซต์ของห้อง"], "การโพสต์รูปลงเว็บไซต์ของห้อง")]


def seq_order(R):
    st, name = R.choice(TASKS)
    if R.random() < 0.5:
        i = R.randint(0, 3)
        return sq("ใน%s ขั้นตอนที่ <b>%d</b> คืออะไร" % (name, i + 1), st[i], [s for s in st if s != st[i]], "ลำดับ: %s" % " → ".join(st))
    p = st[:]
    while p == st:
        R.shuffle(p)
    return sq("ข้อใดเรียงขั้นตอน%sได้ถูกต้อง" % name, " → ".join(st), [" → ".join(p), " → ".join(st[::-1]), " → ".join(st[1:] + st[:1])], "ลำดับ: %s" % " → ".join(st))


def block_debug(R):
    n = R.randint(3, 6)
    k = R.randrange(3)
    if k == 0:
        L = ["[ทำซ้ำ %d ครั้ง]" % n, "  [เคลื่อนที่ 50 ก้าว]", "  [หมุนขวา 90 องศา]"]
        a = "เปลี่ยนจำนวนครั้งเป็น 4"
        if n == 4:
            return None
        return sq(code(L) + "ต้องการวาดสี่เหลี่ยมจัตุรัส แต่ได้รูปไม่ถูกต้อง ควรแก้อย่างไร", a, ["เปลี่ยนเป็นหมุนซ้าย 90 องศา", "เปลี่ยนเป็นเคลื่อนที่ 100 ก้าว", "ลบบล็อกหมุนขวาออก"],
                  "สี่เหลี่ยมจัตุรัสมี 4 ด้าน จึงต้องทำซ้ำ 4 ครั้ง")
    if k == 1:
        L = ["[ตั้งค่า คะแนน เป็น 0]", "[ทำซ้ำ %d ครั้ง]" % n, "  [ตั้งค่า คะแนน เป็น 0]", "  [เปลี่ยนค่า คะแนน ทีละ 1]", "[พูด คะแนน]"]
        return sq(code(L) + "ต้องการให้พูดคะแนน %d แต่ตัวละครพูดว่า 1 ข้อผิดพลาดอยู่ที่ใด" % n, "บล็อกตั้งค่าคะแนนเป็น 0 ที่อยู่ในวงทำซ้ำ",
                  ["บล็อกทำซ้ำ %d ครั้ง" % n, "บล็อกพูดคะแนน", "บล็อกตั้งค่าคะแนนก่อนวงทำซ้ำ"], "คะแนนถูกตั้งเป็น 0 ใหม่ทุกครั้งในวงทำซ้ำ จึงเหลือ 1 เสมอ")
    L = ["[ถ้า แสง < 30 แล้ว]", "  [ปิดไฟ]", "[มิฉะนั้น]", "  [เปิดไฟ]"]
    return sq(code(L) + "ต้องการให้ไฟเปิดเมื่อมืด (แสงน้อย) แต่ไฟทำงานกลับกัน ควรแก้อย่างไร", "สลับบล็อกเปิดไฟและปิดไฟ",
              ["เปลี่ยน 30 เป็น 300", "ลบบล็อกมิฉะนั้น", "เพิ่มบล็อกทำซ้ำ 2 ครั้ง"], "เมื่อแสงน้อย (มืด) ต้องเปิดไฟ จึงต้องสลับบล็อกทั้งสอง")


def flow(R):
    a = R.randint(1, 40)
    lim = R.choice([10, 18, 20, 25])
    k = R.randrange(2)
    if k == 0:
        q = "ผังงาน: เริ่ม → รับค่า อายุ → ถ้า อายุ ≥ %d ไปทาง “ใช่” แสดง “ผู้ใหญ่” มิฉะนั้นแสดง “เด็ก” → จบ ถ้ารับค่าอายุ <b>%d</b> จะแสดงอะไร" % (lim, a)
        ans = "ผู้ใหญ่" if a >= lim else "เด็ก"
        return sq(q, ans, ["เด็ก" if ans == "ผู้ใหญ่" else "ผู้ใหญ่", "ทั้งสองคำ", "ไม่แสดงอะไร"], "%d %s %d" % (a, "≥" if a >= lim else "<", lim))
    n = R.randint(2, 6)
    s = sum(range(1, n + 1))
    q = "ผังงาน: เริ่ม → ผลรวม = 0, i = 1 → ถ้า i ≤ %d: ผลรวม = ผลรวม + i, i = i + 1 แล้วกลับไปตรวจเงื่อนไข มิฉะนั้นแสดง ผลรวม → จบ ผลที่แสดงคือเท่าใด" % n
    return nq(q, s, [s - n, s + n + 1, n, n * n], "", "1 + 2 + … + %d = %d" % (n, s))


# ------------------------------------------------------------ การแทนข้อมูล
def bases(R):
    k = R.randrange(4)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("เลขฐานสอง <b>%s</b>₂ มีค่าเท่าใดในเลขฐานสิบ" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "รวมค่าประจำหลักที่เป็น 1: %s = %d" % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("เลขฐานสิบ <b>%d</b> เขียนเป็นเลขฐานสองได้อย่างไร" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "หารด้วย 2 ไปเรื่อย ๆ แล้วอ่านเศษจากล่างขึ้นบน: %d = %s₂" % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("เลขฐานสิบหก <b>%s</b>₁₆ มีค่าเท่าใดในเลขฐานสิบ" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d" % (h, int(h[0], 16), int(h[1], 16), n))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("ใช้ <b>%d บิต</b> แทนจำนวนเต็มบวกได้มากที่สุดเท่าใด" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "มีรูปแบบได้ 2^%d = %s แบบ แทน 0 ถึง %s" % (w, mil(2 ** w), mil(2 ** w - 1)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("ในรหัส ASCII ตัวอักษร “A” มีรหัส 65 ตัวอักษร “%s” มีรหัสเท่าใด" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "รหัสของตัวอักษรเรียงต่อกัน: 65 + %d = %d" % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("ในรหัส ASCII ตัวอักษร “a” มีรหัส 97 ตัวอักษร “%s” มีรหัสเท่าใด" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d" % (ord(c) - 97, ord(c)))
    w = R.choice(["cat", "Python", "hello", "Bangkok", "AI", "CODE", "data", "robot", "ok", "Thai2026"])
    n = len(w)
    return nq("ข้อความ <b>%s</b> เก็บด้วยรหัส ASCII (1 ตัวอักษรใช้ 1 ไบต์) ใช้พื้นที่กี่บิต" % w, n * 8, [n, n * 4, n * 16, n * 8 + 8], "บิต",
              "%d ตัวอักษร × 8 บิต = %d บิต" % (n, n * 8))


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("ภาพขนาด <b>%s × %s</b> พิกเซล มีทั้งหมดกี่พิกเซล" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s" % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("ภาพสี RGB ขนาด <b>%s × %s</b> พิกเซล (1 พิกเซลใช้ 3 ไบต์) ถ้าไม่บีบอัดมีขนาดประมาณกี่ MB (1 MB = 10⁶ ไบต์)" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s ไบต์" % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("ถ้า 1 พิกเซลใช้ <b>%d บิต</b> เก็บสี จะแสดงสีได้มากที่สุดกี่สี" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "จำนวนรูปแบบคือ 2^%d = %s" % (bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("KB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("<b>%d %s</b> เท่ากับกี่ไบต์ (คิด 1 KB = 1,000 ไบต์)" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s ไบต์" % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("<b>%d ไบต์</b> เท่ากับกี่บิต" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 ไบต์ = 8 บิต: %d × 8 = %d" % (n, n * 8))
    g = R.choice([16, 32, 64, 128, 256, 500])
    f = R.choice([2, 4, 5, 8])
    return nq("แฟลชไดรฟ์ความจุ <b>%d GB</b> เก็บไฟล์ขนาด %d MB ได้มากที่สุดกี่ไฟล์ (1 GB = 1,000 MB)" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
              "%d GB = %s MB และ %s ÷ %d = %s" % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))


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
        return sq("พิกเซลสีขาว (W) และสีดำ (B) เรียงกันเป็น <b>%s</b> ถ้าบีบอัดแบบ RLE (เขียนจำนวนก่อน แล้วตามด้วยสี) จะได้อะไร" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "นับว่าแต่ละสีอยู่ติดกันกี่ช่อง: %s" % enc)
    return sq("รหัส RLE <b>%s</b> แทนพิกเซลแถวใด" % enc, s, [s[::-1] if s[::-1] != s else s + "W", s[1:] + s[0] if s[1:] + s[0] != s else s + "B", "".join("B" if c == "W" else "W" for c in s)],
              "ตัวเลขหน้าสีบอกว่าสีนั้นซ้ำกันกี่ครั้ง")


# ------------------------------------------------------------ ตรรกะ
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "ตรวจทีละการเปรียบเทียบ: and เป็นจริงเมื่อจริงทั้งคู่ or เป็นจริงเมื่อมีอย่างน้อยหนึ่งข้อจริง not กลับค่าความจริง")


GATE = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y}


def gate(R):
    g = R.choice(sorted(GATE))
    x, y = R.randint(0, 1), R.randint(0, 1)
    v = GATE[g](x, y)
    return sq("เกต <b>%s</b> ได้รับข้อมูลเข้า A = %d และ B = %d ผลลัพธ์คืออะไร" % (g, x, y), str(v), [str(1 - v), "2", "บอกไม่ได้"], "ตามตารางค่าความจริงของ %s ข้อมูล (%d, %d) ให้ผล %d" % (g, x, y, v))


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "ทำคำสั่งกำหนดค่าทีละบรรทัดจากบนลงล่าง")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// ให้ผลหารที่เป็นจำนวนเต็ม % ให้เศษจากการหาร")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n เปลี่ยนเป็น %d → %d → %d" % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** คือการยกกำลัง และ / ให้ผลเป็น float เสมอ")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'สวัสดี'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2569", "int"), ("1.75", "float"), ("'เชียงใหม่'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "ใน Python ค่า %s มีชนิดข้อมูลเป็น %s" % (v, t), q="ตัวแปร x มีชนิดข้อมูลใด")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) ให้ค่า %d ถึง %d (ไม่รวมตัวสุดท้าย): s = %d" % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "หาร %d ด้วย %d ไปเรื่อย ๆ จนเป็น 0 แล้วนับจำนวนรอบ" % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "วงซ้อน: %d × %d = %d" % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "นับสมาชิกที่มากกว่า %d" % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('ลบ')", "elif n < 10:", "  print('น้อย')", "elif n < 20:", "  print('กลาง')", "else:", "  print('มาก')"],
                 ["ลบ", "น้อย", "กลาง", "มาก"], "Python ตรวจเงื่อนไขตามลำดับ และทำเฉพาะส่วนแรกที่เป็นจริง")


def grade_if(R):
    x = R.randint(30, 100)
    return pyout(["score = %d" % x, "if score >= 80:", "  print('4')", "elif score >= 70:", "  print('3')", "elif score >= 60:", "  print('2')", "elif score >= 50:", "  print('1')", "else:", "  print('0')"],
                 ["4", "3", "2", "1", "0"], "นำคะแนน (%d) ไปเทียบกับ 80, 70, 60 และ 50 ตามลำดับ" % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "ดัชนีเริ่มที่ 0: t[%d] คือสมาชิกตัวที่ %d" % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] คือสมาชิกตัวสุดท้าย t[0] คือตัวแรก")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append เพิ่มสมาชิก 1 ตัวต่อท้าย ความยาวจึงเพิ่มขึ้น 1")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "เลือกเฉพาะเลขคู่ แล้วคูณแต่ละตัวด้วย 2")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "t[%d:%d] ไม่รวมดัชนี %d" % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "อัลกอริทึมหาค่ามากที่สุด: m จำค่าที่มากที่สุดที่พบจนถึงตอนนั้น")


NAMES = ["Somchai", "Malee", "Nattapong", "Siriporn", "Kittipat", "Ploy", "Arthit", "Pim"]


def registro(R):
    k = R.randrange(4)
    nn = R.sample(NAMES, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "ใช้คีย์ (key) เพื่อดึงค่าที่คู่กัน")
    if k == 1:
        return pyout([D, "d['Ton'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "เพิ่มคีย์ใหม่ 1 คีย์ จึงมีข้อมูล 4 คู่")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "วงวนผ่านทุกคีย์ และ d[c] คือค่าของคีย์นั้น")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Ton"])], ["True", "False", "None", "KeyError"], "in ตรวจว่ามีคีย์นี้ในดิกชันนารีหรือไม่")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d แล้ว f(%d) = %d" % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def total(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(total(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d" % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def area(a, b):", "  return a * b", "print(area(%d, %d) + area(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2],
                     "ใช้ฟังก์ชันเดียวกันหาพื้นที่สี่เหลี่ยมสองรูป: %d + %d = %d" % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d และ g(%d) = %d" % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["computer", "algorithm", "python", "keyboard", "variable", "program", "internet", "thailand"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len ให้จำนวนตัวอักษร")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "s[1:4] รวมดัชนี 1, 2 และ 3")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "นับว่า “%s” ปรากฏกี่ครั้ง: %d ครั้ง" % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "s[::-1] กลับลำดับตัวอักษรในสตริง")


def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('ผลรวม', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('ผลรวม', s"}[bad]
        why = {1: "บรรทัด for ขาดเครื่องหมายทวิภาค (:) ที่ท้ายบรรทัด", 2: "คำสั่งในวงวนต้องย่อหน้า", 3: "ขาดวงเล็บปิด"}[bad]
    elif k == 1:
        L2 = ["age = input('อายุ: ')", "year = 2569 - age", "print(year)"]
        bad, why = 1, "input ให้ค่าเป็นสตริง ต้องแปลงด้วย int(age) ก่อน"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "ลิสต์นี้มีดัชนีแค่ 0, 1 และ 2 ไม่มี t[3]"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('เท่ากัน')"]
        bad, why = 1, "การเปรียบเทียบต้องใช้ == ไม่ใช่ ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 ไม่ได้ย่อหน้า จึงอยู่นอกวงวน วงวนจึงไม่มีวันจบ"
    opts = ["บรรทัดที่ %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("ไม่มีข้อผิดพลาด")
    a = "บรรทัดที่ %d" % (bad + 1)
    return sq(code(L2) + "โปรแกรมนี้มีข้อผิดพลาด 1 แห่ง อยู่ที่บรรทัดใด", a, [o for o in opts if o != a], "ข้อผิดพลาดอยู่ที่บรรทัดที่ %d: %s" % (bad + 1, why))


# ------------------------------------------------------------ อัลกอริทึม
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
    return sq("เรียง %s ด้วยการเรียงลำดับแบบแทรก หลังจากแทรกสมาชิกดัชนี 1 ถึง %d แล้ว ลิสต์เป็นอย่างไร" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "หลังทำ %d รอบ สมาชิก %d ตัวแรกเรียงแล้ว" % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("เรียง %s ด้วยการเรียงลำดับแบบเลือก หลังทำ %d รอบ ลิสต์เป็นอย่างไร" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "แต่ละรอบหาค่าน้อยที่สุดในส่วนที่ยังไม่เรียง แล้วสลับกับตัวแรกของส่วนนั้น")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("เรียง %s จากน้อยไปมากด้วยการเรียงลำดับแบบฟอง (bubble sort) หลังรอบแรก ลิสต์เป็นอย่างไร" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "เปรียบเทียบตัวที่อยู่ติดกัน ถ้าลำดับผิดให้สลับ เมื่อจบรอบแรกค่ามากที่สุดจะอยู่ท้ายสุด")
    return nq("เรียง %s จากน้อยไปมากด้วยการเรียงลำดับแบบฟอง รอบแรกมีการสลับกี่ครั้ง" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "ครั้ง", "นับคู่ที่อยู่ติดกันที่ต้องสลับ: %d ครั้ง" % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("ค้นหา <b>%d</b> ใน %s แบบลำดับ (เริ่มจากตัวแรก) ต้องเปรียบเทียบกี่ครั้งจึงพบ" % (x, lst(xs)), i + 1, [i, 8, i + 2, 8 - i], "ครั้ง", "เทียบทีละตัว: %d อยู่ตำแหน่งที่ %d" % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("ค้นหาแบบทวิภาค (binary search) ในลิสต์ที่เรียงแล้วยาว <b>%s</b> ตัว ต้องเปรียบเทียบมากที่สุดกี่ครั้ง" % mil(n), c, [n // 2, n, c * 2, c + 3], "ครั้ง",
                  "ทุกครั้งที่เปรียบเทียบ ขอบเขตลดลงครึ่งหนึ่ง: ประมาณ log₂(n) + 1 = %d ครั้ง" % c)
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
    return nq("ค้นหา <b>%d</b> ใน %s แบบทวิภาค (ตัวกลาง = (ซ้าย + ขวา) // 2) ต้องเปรียบเทียบกับค่ากี่ค่า" % (x, lst(t)), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "ค่า", "ค่าที่เปรียบเทียบตามลำดับ: %s" % ", ".join(map(str, s)))


# ------------------------------------------------------------ เครือข่าย
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(2)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        h = 2 ** (32 - m) - 2
        return nq("เครือข่าย <b>/%d</b> กำหนดที่อยู่ให้อุปกรณ์ได้มากที่สุดกี่เครื่อง" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "เครื่อง",
                  "ส่วนของโฮสต์มี %d บิต: 2^%d − 2 = %s (ไม่นับที่อยู่เครือข่ายและที่อยู่บรอดแคสต์)" % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("อุปกรณ์ <b>%s</b> และ <b>%s</b> ใช้ซับเน็ตมาสก์ /%d ทั้งคู่ อยู่ในเครือข่ายเดียวกันหรือไม่" % (addr, o, m), "อยู่" if same else "ไม่อยู่", ["ไม่อยู่" if same else "อยู่", "อยู่ถ้ามีเราเตอร์", "บอกไม่ได้"],
              "เปรียบเทียบ %d ไบต์แรกของที่อยู่ทั้งสอง (ส่วนที่มาสก์ครอบคลุม)" % (m // 8))


def speed(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("ส่งไฟล์ขนาด <b>%d MB</b> ผ่านเครือข่ายความเร็ว <b>%d Mbps</b> ใช้เวลากี่วินาที" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "วินาที",
              "%d MB = %s Mb และ %s ÷ %d = %d วินาที" % (mb, mil(mb * 8), mil(mb * 8), d, t))


def packet(R):
    k = R.randrange(2)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("แบ่งไฟล์ขนาด <b>%s ไบต์</b> เป็นแพ็กเก็ต แต่ละแพ็กเก็ตบรรจุข้อมูลได้ไม่เกิน <b>%s ไบต์</b> ต้องใช้กี่แพ็กเก็ต" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "แพ็กเก็ต", "%s ÷ %s แล้วปัดขึ้น: %d แพ็กเก็ต" % (mil(f), mil(p), n))
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("ส่งข้อความโดยแบ่งเป็น <b>%d แพ็กเก็ต</b> ระหว่างทางหายไป %d แพ็กเก็ต ต้องส่งใหม่กี่แพ็กเก็ต" % (n, p), p, [n, n - p, p + 1, 1 if p != 1 else 2], "แพ็กเก็ต",
              "ส่งใหม่เฉพาะแพ็กเก็ตที่หาย: %d แพ็กเก็ต" % p)


# ------------------------------------------------------------ ข้อมูลและสเปรดชีต
def sheet(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "สูตร <b>=SUM(A1:A4)</b> แสดงค่าใด", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "ผลรวมของ A1 ถึง A4: %d" % sum(A))
    if k == 1:
        return nq(tab + "สูตร <b>=MAX(B1:B4)</b> แสดงค่าใด", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "ค่ามากที่สุดของ B1 ถึง B4 คือ %d" % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "สูตร <b>=A%d*B%d</b> แสดงค่าใด" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d" % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "สูตร <b>=COUNTIF(A1:A4,\"&gt;%d\")</b> แสดงค่าใด" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "นับเซลล์ที่มีค่ามากกว่า %d" % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "สูตร <b>=AVERAGE(B1:B4)</b> แสดงค่าใด", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) ÷ 4 = %d" % (" + ".join(map(str, B_)), s // 4))
    return sq("เซลล์ C1 มีสูตร <b>=A1+B$1</b> ถ้าคัดลอกไปที่ C3 สูตรจะเป็นอย่างไร", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "การอ้างอิงแบบสัมพัทธ์ A1 เปลี่ยนเป็น A3 ส่วน B$1 มี $ ตรึงแถวที่ 1 ไว้")


def stats(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "หลังเรียงข้อมูล ค่าตรงกลางคือมัธยฐาน: %d" % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "พิสัย = ค่ามากที่สุด − ค่าน้อยที่สุด: %d − %d" % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum รวมค่าทั้งหมด และ // ให้ส่วนจำนวนเต็มของค่าเฉลี่ย: %d // %d" % (tot, len(xs)))


def chart(R):
    names = ["มะม่วง", "ทุเรียน", "มังคุด", "เงาะ", "ลำไย", "ส้ม"]
    ks = R.sample(names, 4)
    vs = R.sample(range(3, 25), 4)
    tab = "<table class='sn-table'><tr><th>ผลไม้ที่ชอบ</th><th>จำนวนนักเรียน</th></tr>" + "".join("<tr><td>%s</td><td>%d</td></tr>" % (a, c) for a, c in zip(ks, vs)) + "</table>"
    k = R.randrange(3)
    if k == 0:
        i = vs.index(max(vs))
        return sq(tab + "ผลไม้ใดมีนักเรียนชอบมากที่สุด", ks[i], [x for x in ks if x != ks[i]], "%s มี %d คน มากที่สุด" % (ks[i], vs[i]))
    if k == 1:
        return nq(tab + "มีนักเรียนตอบแบบสำรวจทั้งหมดกี่คน", sum(vs), [sum(vs) - vs[0], max(vs) * 4, sum(vs) + 1, len(vs)], "คน", "%s = %d" % (" + ".join(map(str, vs)), sum(vs)))
    i, j = R.sample(range(4), 2)
    if vs[i] == vs[j]:
        return None
    return nq(tab + "นักเรียนที่ชอบ%sมากกว่า%sกี่คน" % (ks[i], ks[j]) if vs[i] > vs[j] else tab + "นักเรียนที่ชอบ%sมากกว่า%sกี่คน" % (ks[j], ks[i]), abs(vs[i] - vs[j]),
              [vs[i] + vs[j], max(vs[i], vs[j]), abs(vs[i] - vs[j]) + 1, min(vs[i], vs[j])], "คน", "%d − %d = %d" % (max(vs[i], vs[j]), min(vs[i], vs[j]), abs(vs[i] - vs[j])))


# ------------------------------------------------------------ ความปลอดภัย
def caesar(R):
    w = R.choice(["SECRET", "PYTHON", "ROUTER", "BINARY", "BANGKOK", "SCHOOL", "KEY", "CODE"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("เข้ารหัส <b>%s</b> ด้วยรหัสซีซาร์ คีย์ %d (เลื่อนไปข้างหน้า ใช้อักษรภาษาอังกฤษ 26 ตัว) ได้ข้อความใด" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "เลื่อนอักษรแต่ละตัวไปข้างหน้า %d ตำแหน่ง" % k)
    return sq("ข้อความ <b>%s</b> เข้ารหัสด้วยรหัสซีซาร์ คีย์ %d (อักษรภาษาอังกฤษ 26 ตัว) ข้อความเดิมคืออะไร" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "เลื่อนอักษรแต่ละตัวถอยหลัง %d ตำแหน่ง" % k)


def password(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("รหัส PIN <b>%d หลัก</b> (แต่ละหลักเป็น 0–9) มีได้ทั้งหมดกี่แบบ" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "แบบ", "แต่ละหลักมี 10 แบบ: 10^%d = %s" % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("รหัสผ่านประกอบด้วยอักษรภาษาอังกฤษตัวพิมพ์เล็ก <b>%d ตัว</b> (มี 26 ตัว) ตั้งได้ทั้งหมดกี่แบบ" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), 26 * 26 * n + 1], "แบบ",
                  "แต่ละตำแหน่งมี 26 แบบ: 26^%d = %s" % (n, mil(26 ** n)))
    if k == 2:
        m, nm = R.choice([(10, "ตัวเลข"), (26, "อักษรตัวพิมพ์เล็ก"), (36, "อักษรตัวพิมพ์เล็กและตัวเลข"), (62, "อักษรตัวพิมพ์ใหญ่ ตัวพิมพ์เล็ก และตัวเลข")])
        return nq("ตัวอักษรของรหัสผ่านเลือกจาก%s (%d แบบ) ถ้ารหัสผ่าน<b>ยาวขึ้น 1 ตัว</b> จำนวนรหัสผ่านที่เป็นไปได้จะเพิ่มเป็นกี่เท่า" % (nm, m), m, [2, m + 1, m * 2, m - 1], "เท่า",
                  "ตำแหน่งที่เพิ่มมามี %d แบบ จึงเพิ่มเป็น %d เท่า" % (m, m))
    n = R.randint(3, 6)
    r = R.choice([10, 100, 1000])
    if 10 ** n <= r:
        return None
    t = 10 ** n // r
    return nq("โปรแกรมหนึ่ง<b>ลองรหัสได้วินาทีละ %s รหัส</b> ถ้าลองรหัส PIN %d หลักทุกแบบ กรณีที่แย่ที่สุดใช้เวลากี่วินาที" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "วินาที",
              "มีทั้งหมด 10^%d = %s แบบ และ %s ÷ %s = %s วินาที" % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))


# ------------------------------------------------------------ เซนเซอร์ ปัญญาประดิษฐ์ และการจำลอง
def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["distance = %d" % v, "if distance < %d:" % lim, "  print('หยุด')", "else:", "  print('เดินหน้า')"], ["หยุด", "เดินหน้า", "เลี้ยว", "Error"],
                     "เซนเซอร์วัดได้ %d เซนติเมตร และค่าที่กำหนดคือ %d เซนติเมตร" % (v, lim))
    light = R.randint(0, 100)
    return pyout(["light = %d" % light, "if light < 30:", "  print('เปิดไฟ')", "elif light < 70:", "  print('หรี่ไฟ')", "else:", "  print('ปิดไฟ')"],
                 ["เปิดไฟ", "หรี่ไฟ", "ปิดไฟ", "Error"], "โปรแกรมเทียบค่าแสง (%d) กับ 30 และ 70" % light)


def accuracy(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    tab = ("<table class='sn-table'><tr><th></th><th>ทำนาย: สแปม</th><th>ทำนาย: ไม่ใช่สแปม</th></tr><tr><th>สแปมจริง</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>ไม่ใช่สแปมจริง</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if R.random() < 0.5:
        return nq(tab + "โมเดล AI จัดกลุ่มอีเมล %d ฉบับ จัดถูกกี่ฉบับ" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "ฉบับ", "ถูก = %d + %d = %d" % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "ความแม่นยำ (accuracy) ของโมเดลนี้เป็นเท่าใด (ปัดเป็นจำนวนเต็ม)", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "ความแม่นยำ = จำนวนที่ถูก ÷ ทั้งหมด = %d ÷ %d ≈ %d%%" % (tp + tn, tot, p))


def knn(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["แมว", "สุนัข"]))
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
    txt = "; ".join("(%d, %d) %s" % p for p in pts)
    return sq("ข้อมูลฝึกสอน: %s ใช้วิธีเพื่อนบ้านใกล้ที่สุด <b>k = %d</b> (k-NN ระยะทางเป็นเส้นตรง) จุด (%d, %d) จะถูกจัดเป็นกลุ่มใด" % (txt, k, x, y),
              a, ["แมว" if a == "สุนัข" else "สุนัข", "เสมอกัน", "ไม่เป็นทั้งสองกลุ่ม"], "จุดที่ใกล้ที่สุด: %s" % "; ".join("(%d, %d) %s" % p for p in d[:k]))


def simulate(R):
    k = R.randrange(2)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["population = %d" % p, "for year in range(%d):" % n, "  population = population * %d" % r, "print(population)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "ประชากรเพิ่มเป็น %d เท่าทุกปี เป็นเวลา %d ปี: %d × %d^%d" % (r, n, p, r, n))
    s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
    return pynum(["water = %d" % s, "days = 0", "while water > %d:" % (s - d * n), "  water = water - %d" % d, "  days = days + 1", "print(days)"], [n + 1, n - 1, s // d, d],
                 "น้ำในเขื่อนลดลงวันละ %d จนเหลือ %d: ทั้งหมด %d วัน" % (d, s - d * n, n))
