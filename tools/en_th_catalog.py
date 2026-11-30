# -*- coding: utf-8 -*-
"""catalog.json に ประเทศไทย / ภาษาอังกฤษ の教科と学年を足す（content/th/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "th", "slug": "english", "name": "ภาษาอังกฤษ",
        "intro": "แต่ละเรื่องมีบทเรียนสั้น ๆ แบบฝึก 100 ข้อที่ตรวจคำตอบได้ทันที และใบงานสำหรับพิมพ์ ตั้งแต่ ป.3 ถึง ม.6\nแบบฝึกหัดภาษาอังกฤษพร้อมเฉลย ตั้งแต่ ป.3 ถึง ม.6: แต่ละเรื่องมีคำอธิบายสั้น ๆ เป็นภาษาไทย แบบฝึกเลือกตอบ 100 ข้อเรื่องไวยากรณ์ คำศัพท์ การอ่าน และการสื่อสาร ทำเสร็จแล้วตรวจคำตอบได้ทันที พร้อมใบงานขนาด A4 สำหรับพิมพ์ เนื้อหาสอดคล้องกับหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้ภาษาต่างประเทศ เหมาะสำหรับฝึกในห้องเรียน ทบทวนที่บ้าน เตรียมสอบ O-NET สอบเข้า ม.4 และสอบ TGAT และ A-Level ใน TCAS",
        "sort": 3}
G = [("prathom-3", "ป.3", 3, "ภาษาอังกฤษ ป.3: คำและประโยคแรก – การทักทาย การแนะนำตัว ตัวเลข 1 ถึง 20 สี เสื้อผ้า สัตว์ ครอบครัว และร่างกาย มีภาพมาก คำถามสั้นมาก"),
     ("prathom-4", "ป.4", 4, "ภาษาอังกฤษ ป.4: อุปกรณ์การเรียนและวิชาเรียน อาหารและเครื่องดื่ม สภาพอากาศและฤดูกาล ตัวเลขถึง 100 และการบอกเวลา ฝึกคำศัพท์ด้วยแบบฝึกสั้น ๆ"),
     ("prathom-5", "ป.5", 5, "ภาษาอังกฤษ ป.5: กริยา be, have got และ can ห้องและเครื่องเรือน งานอดิเรก สถานที่ในเมืองและยานพาหนะ การซื้อของและราคา"),
     ("prathom-6", "ป.6", 6, "ภาษาอังกฤษ ป.6: สรรพนามและ be, have got คำนามพหูพจน์ a/an และ this/that คำแสดงคำถาม การอ่านข้อความสั้น และบทสนทนาในชีวิตประจำวัน"),
     ("matthayom-1", "ม.1", 7, "ภาษาอังกฤษ ม.1: คำแสดงความเป็นเจ้าของและ ’s, present simple ในประโยคบอกเล่า ปฏิเสธ และคำถาม คำบอกความถี่ can คำบุพบท เวลาและวันที่ คำศัพท์โรงเรียนและครอบครัว และการอ่าน"),
     ("matthayom-2", "ม.2", 8, "ภาษาอังกฤษ ม.2: present continuous, past simple (be กริยาปกติและไม่ปกติ did) some และ any ขั้นกว่าและขั้นสุด อนาคต สรรพนาม คำศัพท์ การอ่าน และบทสนทนาตามสถานการณ์"),
     ("matthayom-3", "ม.3", 9, "ภาษาอังกฤษ ม.3: present perfect กับ since และ for, present perfect หรือ past simple, past continuous, if-clause กริยาวิเศษณ์ relative clause modal verb, passive voice การอ่าน และบทสนทนา – เตรียมสอบ O-NET และสอบเข้า ม.4"),
     ("matthayom-4", "ม.4", 10, "ภาษาอังกฤษ ม.4: present perfect continuous, past perfect, if-clause แบบที่ 2 และ 3, reported speech, V-ing และ to V, question tag, passive ในทุก tense, participle คำเชื่อม phrasal verb การสร้างคำ การอ่าน และจดหมายทางการ"),
     ("matthayom-5", "ม.5", 11, "ภาษาอังกฤษ ม.5: ทบทวน tense, modal + have V3, I wish, if-clause และ mixed conditional, future perfect, It’s time และ had better กริยารายงาน collocation ข้อผิดพลาดที่พบบ่อย การอ่านบทแสดงความคิดเห็น และคำเชื่อม"),
     ("matthayom-6", "ม.6", 12, "ภาษาอังกฤษ ม.6: inversion, cleft sentence, passive “มีคนกล่าวว่า” คำศัพท์เศรษฐกิจและสังคม ข้อความที่ยาก และเตรียมสอบ TGAT และ A-Level เรื่องไวยากรณ์ คำศัพท์ ข้อผิดพลาดที่ควรหลีกเลี่ยง และการเขียน")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "th" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "th" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "th" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "th", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "th", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "th" and g["subject"] == "english"}))
