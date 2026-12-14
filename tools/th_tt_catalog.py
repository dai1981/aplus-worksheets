# -*- coding: utf-8 -*-
"""catalog.json に ประเทศไทย / ภาษาไทย の教科と学年を足す（content/th/phasa-thai にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "th", "slug": "phasa-thai", "name": "ภาษาไทย",
        "intro": "ตั้งแต่ ป.1 ถึง ม.3: บทเรียนสั้น ๆ แบบฝึก 100 ข้อที่ตรวจคำตอบได้ทันที และใบงานสำหรับพิมพ์\nแบบฝึกหัดภาษาไทยพร้อมเฉลย: พยัญชนะ สระ วรรณยุกต์ มาตราตัวสะกด อักษรสามหมู่ คำควบกล้ำ อักษรนำ ชนิดของคำ คำราชาศัพท์ สำนวน ประโยค คำยืม คำสมาส คำสนธิ กลอน กาพย์ โคลง ภาพพจน์ ระดับภาษา และวรรณคดีไทย แต่ละเรื่องมีบทเรียนสั้น ๆ แบบฝึก 100 ข้อ และใบงานขนาด A4 ตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้ภาษาไทย",
        "sort": 0}
INTRO = {
    "prathom-1": "ภาษาไทย ป.1: พยัญชนะ 44 ตัว สระ รูปวรรณยุกต์ มาตราตัวสะกด และคำตรงข้าม",
    "prathom-2": "ภาษาไทย ป.2: อักษรสามหมู่ ตัวสะกดไม่ตรงมาตรา คำควบกล้ำ คำซ้ำ คำซ้อน และเครื่องหมายวรรคตอน",
    "prathom-3": "ภาษาไทย ป.3: อักษรนำ การผันวรรณยุกต์ คำนาม คำกริยา คำประสม และการเรียงคำตามพจนานุกรม",
    "prathom-4": "ภาษาไทย ป.4: ชนิดของคำ คำราชาศัพท์ สำนวน สุภาษิต ภาคประธาน ภาคแสดง และการอ่านจับใจความ",
    "prathom-5": "ภาษาไทย ป.5: คำสันธาน คำอุทาน คำที่ใช้กับพระสงฆ์ คำยืม กลอนสุภาพ และชนิดของประโยค",
    "prathom-6": "ภาษาไทย ป.6: คำซ้ำ คำซ้อน คำประสม คำพ้อง กาพย์ยานี 11 สำนวนไทย และภาษาพูด ภาษาเขียน",
    "matthayom-1": "ภาษาไทย ม.1: คำยืมบาลี สันสกฤต เขมร กาพย์ฉบัง สุรางคนางค์ คำราชาศัพท์ ประโยคตามเจตนา และภาพพจน์",
    "matthayom-2": "ภาษาไทย ม.2: คำสมาส คำสนธิ โคลงสี่สุภาพ คำที่มักเขียนผิด ข้อเท็จจริงและข้อคิดเห็น",
    "matthayom-3": "ภาษาไทย ม.3: คำทับศัพท์ ระดับภาษา เรียงความ ย่อความ การอ่านคำยาก และวรรณคดีไทย",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "th" and s["slug"] == "phasa-thai" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "th" and s["slug"] == "phasa-thai") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "th" and g["subject"] == "phasa-thai"}
base = os.path.join(HERE, "..", "content", "th", "phasa-thai")
for i, slug in enumerate(INTRO):
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        n = i + 1
        c["grades"].append({"country": "th", "subject": "phasa-thai", "slug": slug, "name": ("ป.%d" % n) if n <= 6 else ("ม.%d" % (n - 6)), "intro": INTRO[slug], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
