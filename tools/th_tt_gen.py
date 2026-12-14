# -*- coding: utf-8 -*-
"""ภาษาไทย: ฟังก์ชันสร้างโจทย์（maker(R, …) → item）。พยัญชนะ อักษรสามหมู่ วรรณยุกต์ ประโยคที่มีเครื่องหมาย [คำ|ป้าย] ลำดับพจนานุกรม"""
import itertools
from th_sci import it
import vn_tv_gen as V

CONS = [("ก", "ไก่"), ("ข", "ไข่"), ("ฃ", "ขวด"), ("ค", "ควาย"), ("ฅ", "คน"), ("ฆ", "ระฆัง"), ("ง", "งู"), ("จ", "จาน"), ("ฉ", "ฉิ่ง"), ("ช", "ช้าง"),
        ("ซ", "โซ่"), ("ฌ", "เฌอ"), ("ญ", "หญิง"), ("ฎ", "ชฎา"), ("ฏ", "ปฏัก"), ("ฐ", "ฐาน"), ("ฑ", "มณโฑ"), ("ฒ", "ผู้เฒ่า"), ("ณ", "เณร"), ("ด", "เด็ก"),
        ("ต", "เต่า"), ("ถ", "ถุง"), ("ท", "ทหาร"), ("ธ", "ธง"), ("น", "หนู"), ("บ", "ใบไม้"), ("ป", "ปลา"), ("ผ", "ผึ้ง"), ("ฝ", "ฝา"), ("พ", "พาน"),
        ("ฟ", "ฟัน"), ("ภ", "สำเภา"), ("ม", "ม้า"), ("ย", "ยักษ์"), ("ร", "เรือ"), ("ล", "ลิง"), ("ว", "แหวน"), ("ศ", "ศาลา"), ("ษ", "ฤๅษี"), ("ส", "เสือ"),
        ("ห", "หีบ"), ("ฬ", "จุฬา"), ("อ", "อ่าง"), ("ฮ", "นกฮูก")]
ORDER = [c for c, _ in CONS]
MID = set("กจฎฏดตบปอ")
HIGH = set("ขฃฉฐถผฝศษสห")


def klass(c):
    return "อักษรกลาง" if c in MID else "อักษรสูง" if c in HIGH else "อักษรต่ำ"


def b(w):
    return "<b>%s</b>" % w


def cons_name(R):
    c, n = R.choice(CONS)
    ws = R.sample([x for _, x in CONS if x != n], 3)
    return it("พยัญชนะ %s มีชื่อเรียกว่าอะไร" % b(c), "%s %s" % (c, n), ["%s %s" % (c, w) for w in ws], "%s เรียกว่า %s %s" % (c, c, n))


def cons_next(R, before=False):
    i = R.randrange(1, len(ORDER) - 1)
    a = ORDER[i - 1] if before else ORDER[i + 1]
    ws = V.pick4(R, a, [ORDER[j] for j in (i - 2, i + 2, i, i + 3, i - 3) if 0 <= j < len(ORDER)])
    if not ws:
        return None
    return it("ตามลำดับพยัญชนะไทย ตัวใดอยู่%sตัว %s" % ("หน้า" if before else "ถัดจาก", b(ORDER[i])), a, ws,
              "ลำดับคือ %s %s %s" % (ORDER[i - 1], ORDER[i], ORDER[i + 1]))


LEAD = "เแโใไ"


def first_cons(w):
    for ch in w:
        if ch in ORDER:
            return ch
    return None


def first_q(R, words):
    w = R.choice(words)
    c = first_cons(w)
    ws = V.pick4(R, c, R.sample([x for x in ORDER if x != c and x not in "ฃฅ"], 5))
    return it("คำว่า %s ขึ้นต้นด้วยพยัญชนะตัวใด" % b(w), c, ws, "“%s” ขึ้นต้นด้วยพยัญชนะ %s" % (w, c))


def cls_q(R, cons=None):
    c, n = R.choice(CONS) if cons is None else R.choice(cons)
    a = klass(c)
    return it("พยัญชนะ %s (%s %s) เป็นอักษรหมู่ใด" % (b(c), c, n), a, [x for x in ("อักษรสูง", "อักษรกลาง", "อักษรต่ำ", "อักษรนำ") if x != a], "%s เป็น%s" % (c, a))


MARKS = {"่": "ไม้เอก", "้": "ไม้โท", "๊": "ไม้ตรี", "๋": "ไม้จัตวา"}


def tone_mark(w):
    for ch in w:
        if ch in MARKS:
            return MARKS[ch]
    return "ไม่มีรูปวรรณยุกต์"


def mark_q(R, words):
    w = R.choice(words)
    a = tone_mark(w)
    return it("คำว่า %s มีรูปวรรณยุกต์ใด" % b(w), a, R.sample([x for x in list(MARKS.values()) + ["ไม่มีรูปวรรณยุกต์"] if x != a], 3), "“%s” %s" % (w, a if a.startswith("ไม่") else "มี" + a))


def dict_first(R, words, last=False):
    ws = R.sample(words, 4)
    keys = [ORDER.index(first_cons(w)) for w in ws]
    if len(set(keys)) < 4:
        return None
    srt = [w for _, w in sorted(zip(keys, ws))]
    a = srt[-1] if last else srt[0]
    return it("ถ้าเรียงตามลำดับในพจนานุกรม คำใดอยู่%s" % ("หลังสุด" if last else "ก่อน"), a, [w for w in ws if w != a],
              "เรียงตามพยัญชนะต้น: %s" % " ".join(srt))


def dict_seq(R, words):
    ws = R.sample(words, 3)
    keys = [ORDER.index(first_cons(w)) for w in ws]
    if len(set(keys)) < 3:
        return None
    srt = [w for _, w in sorted(zip(keys, ws))]
    perms = [" – ".join(p) for p in itertools.permutations(srt) if list(p) != srt]
    a = " – ".join(srt)
    return it("ข้อใดเรียงคำตามลำดับพจนานุกรมได้ถูกต้อง", a, R.sample(perms, 3), "เรียงตามพยัญชนะต้น: %s" % a)


def mark_find(R, rows, ask):
    return V.mark_find(R, rows, ask, "หาคำที่เป็น%sในประโยคต่อไปนี้<br>%s", "“%s” เป็น%s")


def mark_name(R, rows, labels, extra=(), stem="คำที่ขีดเส้นใต้ในประโยคต่อไปนี้เป็นคำชนิดใด<br>%s"):
    return V.mark_name(R, rows, labels, stem, extra, "“%s” เป็น%s")


gap = V.gap
