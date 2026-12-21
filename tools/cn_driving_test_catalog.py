# -*- coding: utf-8 -*-
"""Adds the China 科目一 practice (cn/driving-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "cn", "driving-test", "科目一", 5
INTRO = ("机动车驾驶人科目一（小型汽车）练习：交通标志、信号灯与标线，道路通行规定，安全驾驶与驾驶人的责任。"
         "题目是本站依据《道路交通安全法》《道路交通安全法实施条例》《机动车驾驶证申领和使用规定》和 GB 5768 自行编写的练习题（不是官方题库），"
         "每个主题 1000 题，附答案和解析。科目一考试共 100 题，90 分及格；最新的规定请以“交管 12123”公布的为准。")
GRADES = [
    ("road-signs", "交通标志、信号灯与标线", "警告标志、禁令标志、指示和指路标志、信号灯与标线：每个主题 1000 题，从基础到考试水平。"),
    ("traffic-rules", "道路通行规定", "让行与路口、速度与跟车距离、超车与高速公路、停车掉头与倒车：每个主题 1000 题。"),
    ("safe-driving", "安全驾驶与驾驶人的责任", "驾驶证与记分、饮酒手机与疲劳、安全带与儿童、灯光天气与事故处理：每个主题 1000 题。"),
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
