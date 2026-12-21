# -*- coding: utf-8 -*-
"""Adds the Thai driving licence theory test (th/driving-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "th", "driving-test", "ข้อสอบใบขับขี่", 5
INTRO = ("แนวข้อสอบใบขับขี่รถยนต์ภาคทฤษฎีของประเทศไทย ตามพระราชบัญญัติจราจรทางบก พ.ศ. 2522: ป้ายจราจรและสัญญาณ กฎจราจร และการขับขี่อย่างปลอดภัย "
         "เป็นแนวข้อสอบที่เขียนขึ้นเอง ไม่ใช่ข้อสอบจริงของกรมการขนส่งทางบก หัวข้อละ 1000 ข้อ พร้อมเฉลยและคำอธิบาย")
GRADES = [
    ("road-signs", "ป้ายจราจรและสัญญาณ", "ป้ายบังคับ ป้ายเตือน ป้ายแนะนำ สัญญาณไฟจราจร และเครื่องหมายบนพื้นทาง: หัวข้อละ 1000 ข้อ จากง่ายไปถึงระดับข้อสอบจริง"),
    ("traffic-rules", "กฎจราจร", "การให้ทางที่ทางแยก ความเร็วและระยะห่าง การแซงและการเลี้ยว การหยุดรถและจอดรถ: หัวข้อละ 1000 ข้อ"),
    ("safe-driving", "การขับขี่อย่างปลอดภัยและผู้ขับขี่", "ใบขับขี่และคะแนนความประพฤติ แอลกอฮอล์และโทรศัพท์ อุปกรณ์ความปลอดภัยและไฟ รถเสีย อุบัติเหตุ และการปฐมพยาบาล: หัวข้อละ 1000 ข้อ"),
]

def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == SLUG)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == SLUG)]
    c["subjects"].append({"country": CC, "slug": SLUG, "name": NAME, "intro": INTRO, "sort": SORT})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", CC, SLUG, g)):
            c["grades"].append({"country": CC, "subject": SLUG, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog:", CC, SLUG, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
