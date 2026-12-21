# -*- coding: utf-8 -*-
"""คำถามที่มีรูปสำหรับข้อสอบใบขับขี่ (drv.py th): ป้ายจราจร สัญญาณไฟ และเส้นจราจร"""
from sci_common import item
import th_drv_signs as S
from us_dmv import near

KINDS = ["ป้ายบังคับ", "ป้ายเตือน", "ป้ายแนะนำ"]
LET = "ABCD"


def cap(t):
    return t.strip()


def dot(t):
    return t.strip().rstrip(".")


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "“%s”" % S.SIGNS[k]["name"]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["ป้ายนี้มีความหมายว่าอย่างไร", "ป้ายนี้บอกผู้ขับขี่ว่าอะไร", "ป้ายในรูปหมายถึงข้อใด"])
        return item(S.one(k) + q, a, w, "ป้ายนี้คือ%s หมายถึง %s" % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["เมื่อพบป้ายนี้ ผู้ขับขี่ต้องทำอย่างไร", "ข้อใดคือการปฏิบัติที่ถูกต้องเมื่อพบป้ายนี้", "ตามป้ายนี้ ผู้ขับขี่ควรทำอย่างไร"])
        return item(S.one(k) + q, a, w, "%s หมายถึง %s ดังนั้นต้อง%s" % (nm(k), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["ป้ายนี้ชื่อว่าอะไร", "ป้ายในรูปคือป้ายใด"]), a, w,
                    "ป้ายนี้คือ%s หมายถึง %s" % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a] + ["ป้ายชั่วคราว"]
        return item(S.one(k) + "ป้ายนี้อยู่ในกลุ่มใด", a, w,
                    "%s เป็น%s ป้ายบังคับส่วนใหญ่เป็นวงกลมขอบแดงหรือวงกลมสีน้ำเงิน ป้ายเตือนเป็นสี่เหลี่ยมขนมเปียกปูนสีเหลือง "
                    "ส่วนป้ายแนะนำเป็นสี่เหลี่ยมสีน้ำเงินหรือสีเขียว" % (nm(k), a))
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
        it = item("ป้ายใดมีความหมายว่า “%s”%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "คำตอบคือ %s: %s ส่วนป้ายอื่น %s" % (LET[i], nm(k), " ".join("%s คือ%s" % (LET[j], nm(x)) for j, x in enumerate(order) if x != k)))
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
        it = item("ป้ายใดเป็น%s%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "คำตอบคือ %s: %s เป็น%s ส่วน %s" % (LET[i], nm(k), kk, " ".join("%s เป็น%s" % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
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
        ans = "1: %s / 2: %s" % (ma, mb)
        w = ["1: %s / 2: %s" % (mb, ma), "1: %s / 2: %s" % (ma, o1), "1: %s / 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='ป้ายจราจร 2 ป้าย' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("ป้ายหมายเลข 1 และหมายเลข 2 คือป้ายใดตามลำดับ" + svg, ans, w,
                  "ป้ายหมายเลข 1 คือ%s หมายถึง %s ป้ายหมายเลข 2 คือ%s หมายถึง %s" % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("วงกลมขอบแดง พื้นขาว", "ป้ายบังคับประเภทห้าม เช่น ห้ามเลี้ยว ห้ามแซง จำกัดความเร็ว"),
          ("สี่เหลี่ยมขนมเปียกปูน พื้นเหลือง สัญลักษณ์สีดำ", "ป้ายเตือน บอกให้รู้ล่วงหน้าว่าข้างหน้ามีอันตราย"),
          ("วงกลมพื้นสีน้ำเงิน สัญลักษณ์สีขาว", "ป้ายบังคับให้ปฏิบัติ เช่น ให้ชิดซ้าย ให้ไปตรงไป"),
          ("สี่เหลี่ยมพื้นสีน้ำเงินหรือสีเขียว", "ป้ายแนะนำ บอกทาง บอกสถานที่ และให้ข้อมูล"),
          ("แปดเหลี่ยมพื้นสีแดง มีคำว่า หยุด", "ป้ายหยุด ต้องหยุดรถให้สนิทก่อนไปต่อ"),
          ("สามเหลี่ยมกลับหัว ขอบแดง มีคำว่า ให้ทาง", "ป้ายให้ทาง ต้องให้รถในทางที่จะเข้าไปไปก่อน"),
          ("สี่เหลี่ยมขนมเปียกปูน พื้นสีส้ม", "ป้ายเตือนในงานก่อสร้างหรือซ่อมทาง")]
MARKS = [("เส้นทึบสีเหลืองกลางถนน", "ห้ามขับรถทับหรือข้ามเส้นเพื่อแซง"),
         ("เส้นประสีเหลืองกลางถนน", "ข้ามเส้นเพื่อแซงได้เมื่อเห็นว่าปลอดภัย"),
         ("เส้นทึบคู่สีเหลืองกลางถนน", "แบ่งทิศทางการเดินรถ ห้ามขับรถทับหรือข้ามโดยเด็ดขาด"),
         ("เส้นทึบสีขาวขวางช่องเดินรถที่ทางแยก", "เส้นหยุด รถต้องหยุดหลังเส้นนี้เมื่อมีสัญญาณให้หยุด"),
         ("แถบสีขาวขนานกันขวางถนน (ทางม้าลาย)", "ทางข้ามสำหรับคนเดินเท้า"),
         ("เส้นประสีขาวระหว่างช่องเดินรถ", "แบ่งช่องเดินรถที่ไปทางเดียวกัน เปลี่ยนช่องได้เมื่อปลอดภัย"),
         ("ขอบทางทาสีแดงสลับขาว", "ห้ามหยุดรถและห้ามจอดรถทุกชนิด"),
         ("ขอบทางทาสีเหลืองสลับขาว", "ห้ามจอดรถ แต่หยุดรับส่งคนหรือสิ่งของได้ชั่วครู่")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        if R.random() < 0.5:
            w = [x[1] for x in SHAPES if x[0] != s]
            R.shuffle(w)
            return item("ป้ายที่เป็น%s คือป้ายประเภทใด" % s, m, w[:3], "ป้ายที่เป็น%s คือ%s" % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("ป้ายที่มีความหมายดังนี้มีรูปร่างอย่างไร: %s" % m, s, w[:3], "%s มีรูปร่างเป็น%s" % (m, s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("%s หมายความว่าอย่างไร" % s, m, w[:3], "%s: %s" % (s, m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("เครื่องหมายจราจรใดมีความหมายว่า “%s”" % m, s, w[:3], "%s: %s" % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [x[3] for x in S.LIGHTS if x[0] != key and x[3] != act] + ["เร่งความเร็วเพื่อผ่านไปก่อนไฟเปลี่ยน",
                                                                              "กดแตรยาว ๆ แล้วขับผ่านไป"], act)
        return item(S.light_svg(st) + "สัญญาณไฟจราจรเป็นอย่างในรูป ผู้ขับขี่ต้องทำอย่างไร", act, w,
                    "ในรูปเป็น%s ผู้ขับขี่ต้อง%s" % (nmz, act))
    w = [x[2] for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "สัญญาณไฟในรูปคือไฟอะไร", nmz, w[:3], "ในรูปเป็น%s ผู้ขับขี่ต้อง%s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "ได้ ถ้าช่องทางฝั่งตรงข้ามว่างและปลอดภัย" if ok else "ไม่ได้"
    w = [x for x in ["ไม่ได้", "ได้ ถ้าช่องทางฝั่งตรงข้ามว่างและปลอดภัย", "ได้ ถ้ากดแตรยาว ๆ ก่อน", "ได้ ถ้าเปิดไฟฉุกเฉิน"] if x != a]
    return item(S.centre_svg(k) + "รถสีน้ำเงินขับตามรถบรรทุกที่วิ่งช้า กลางถนนเป็น%s "
                "รถสีน้ำเงินข้ามเส้นนี้เพื่อแซงได้หรือไม่" % S.CENTRE[k][0], a, w,
                "เส้นประข้ามได้เมื่อปลอดภัย ส่วนเส้นทึบห้ามขับรถทับหรือข้าม ถ้าเป็นเส้นคู่ ให้ดูเส้นที่อยู่ด้านช่องทางของเรา")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "รถสีน้ำเงินขับขึ้นไปในช่องทางซ้าย เส้นกลางถนนในรูปคือเส้นใด", a, w[:3],
                "เส้นในรูปคือ%s %s" % (a, "ข้ามได้เมื่อปลอดภัย" if S.may_cross(k) else "ห้ามขับรถทับหรือข้ามเส้นนี้"))


SEQ = ["ไฟเขียว", "ไฟเหลือง", "ไฟแดง"]


def sequence(R, lv):
    i = R.randrange(3)
    a = SEQ[(i + 1) % 3]
    w = [x for x in SEQ if x != a] + ["ไฟเหลืองกะพริบ"]
    return item("สัญญาณไฟจราจรสามสีกำลังเป็น%s ไฟดวงต่อไปที่จะติดตามปกติคือสีใด" % SEQ[i], a, w,
                "ลำดับปกติคือ ไฟเขียว แล้วไฟเหลือง แล้วไฟแดง แล้วกลับเป็นไฟเขียว")
