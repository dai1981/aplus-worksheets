# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Korean instructions (country kr) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "kr"
SUBJ = [
    ("dtz", "독일어 DTZ (Deutsch-Test für Zuwanderer)",
     "독일 이민자를 위한 독일어 시험(DTZ, A2–B1)을 한국어 해설로 준비합니다. 안내판, 광고, 공고, 편지 읽기, "
     "Sprachbausteine, 문법과 어휘, 쓰기와 말하기의 정해진 표현을 연습합니다. 과제는 시험처럼 독일어입니다. 주제마다 답이 있는 1000문제.",
     [("reading", "읽기", "안내판, 광고, 공고, 편지: 주제마다 1000개의 독일어 읽기 문제를 한국어 해설과 함께 쉬운 문제부터 시험 수준까지 풉니다."),
      ("sprachbausteine-grammar-and-vocabulary", "Sprachbausteine, 문법, 어휘",
       "빈칸 편지, 동사와 시제, 문장 구조와 연결어, 관사, 전치사, 형용사, 생활 어휘: 주제마다 1000문제."),
      ("writing-and-speaking", "쓰기와 말하기", "편지와 이메일 쓰기, 생활 표현, 함께 계획하고 토론하기: 주제마다 1000문제.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (독일어)",
     "독일어 Goethe-Zertifikat B1을 한국어 해설로 준비합니다. 읽기 다섯 부분, B1 문법과 어휘, 쓰기와 말하기의 정해진 표현을 연습합니다. "
     "과제는 시험처럼 독일어입니다. 주제마다 답이 있는 1000문제.",
     [("reading", "읽기", "1~5부: 블로그와 이메일, 신문 기사, 광고, 의견, 규칙, 그리고 종합 읽기: 부분마다 1000문제."),
      ("grammar", "문법", "Perfekt 시제와 과거형, 부문장과 연결어, 관계문, 수동태와 접속법 2식, 전치사와 함께 쓰는 동사, 형용사와 전치사: 주제마다 1000문제."),
      ("vocabulary", "어휘", "집, 쇼핑, 여가; 일, 관공서, 건강; 고정 표현과 낱말 만들기: 주제마다 1000문제."),
      ("writing-and-speaking", "쓰기와 말하기", "이메일과 편지, 함께 계획하기, 발표와 토론: 주제마다 1000문제.")]),
]


def main():
    c = json.load(open(CAT))
    top = max([s["sort"] for s in c["subjects"] if s["country"] == CC and s["slug"] not in ("dtz", "goethe-zertifikat-b1")] or [0])
    for i, (slug, name, intro, grades) in enumerate(SUBJ):
        c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == slug)]
        c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == slug)]
        c["subjects"].append({"country": CC, "slug": slug, "name": name, "intro": intro, "sort": top + 1 + i})
        n = 0
        for j, (g, gn, gi) in enumerate(grades, 1):
            if os.path.isdir(os.path.join(ROOT, "content", CC, slug, g)):
                c["grades"].append({"country": CC, "subject": slug, "slug": g, "name": gn, "intro": gi, "sort": j})
                n += 1
        print("catalog:", CC, slug, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
