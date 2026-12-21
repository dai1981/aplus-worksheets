# -*- coding: utf-8 -*-
"""Adds the Taiwan car driving licence written test practice (tw/driving-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "tw", "driving-test", "汽車駕照筆試", 5
INTRO = ("普通小型車駕照筆試練習：標誌、標線與號誌，行車規則，安全駕駛與駕駛人責任。"
         "題目是本站依《道路交通管理處罰條例》、《道路交通安全規則》與《道路交通標誌標線號誌設置規則》自行編寫的練習題（不是公路局的筆試題庫），"
         "每個主題 1000 題，附答案與解說。2026 年 6 月 30 日起筆試改為 50 題選擇題並加入危險感知影片題，請同時練習公路局公布的題庫。")
GRADES = [
    ("road-signs", "標誌、標線與號誌", "警告標誌、禁制標誌、指示標誌、號誌與標線：每個主題 1000 題，從基礎到考試程度。"),
    ("traffic-rules", "行車規則", "路權與路口、速度與車距、超車與高速公路、停車迴車與倒車：每個主題 1000 題。"),
    ("safe-driving", "安全駕駛與駕駛人責任", "駕照與記點、酒駕與手機、安全帶與兒童、燈光天候與事故處理：每個主題 1000 題。"),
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
