# -*- coding: utf-8 -*-
"""Adds the Korean driving licence written test (kr/driving-test) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "kr", "driving-test", "운전면허 학과시험", 9
INTRO = ("운전면허 학과시험(필기) 연습문제: 안전표지와 신호, 교통법규, 음주·졸음 운전, 악천후, 안전띠와 사고 조치. "
         "도로교통공단의 문제은행이 아닌 직접 만든 문제이며, 영역마다 1000문제를 정답·해설과 함께 풉니다.")
GRADES = [
    ("road-signs", "안전표지와 신호", "주의표지, 규제표지, 지시표지, 신호와 노면표시: 영역마다 1000문제, 기초부터 시험 수준까지."),
    ("traffic-laws", "교통법규", "속도와 안전거리, 교차로와 양보, 앞지르기와 고속도로, 정차와 주차: 영역마다 1000문제."),
    ("safe-driving", "안전운전과 운전자", "운전면허와 벌점, 음주·졸음·휴대전화, 악천후·야간과 자동차 관리, 안전띠·어린이·교통사고: 영역마다 1000문제."),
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
