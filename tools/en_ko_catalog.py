# -*- coding: utf-8 -*-
"""catalog.json に 대한민국 / 영어 の教科と学年を足す（content/kr/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "kr", "slug": "english", "name": "영어",
        "intro": "단원마다 짧은 설명, 바로 채점되는 100문제, 인쇄용 학습지. 초등 3학년부터 고등학교 3학년까지.\n초등 3학년부터 고등학교 3학년까지의 영어 학습지(정답 포함): 단원마다 한국어로 쓴 짧은 설명과 문법, 어휘, 읽기, 상황별 대화 100문제가 있고, 풀면 바로 채점되며 A4 학습지로 인쇄할 수 있어요. 2022 개정 영어과 교육과정(초등학교, 중학교, 공통영어1·2, 영어Ⅰ·Ⅱ, 영어 독해와 작문)에 맞추어, 콩글리시와 한국 학생이 자주 하는 실수도 다루었어요. 수업, 복습, 내신과 수능 대비에 쓸 수 있어요.",
        "sort": 3}
G = [("grade-3", "초등 3학년", 3, "초등 3학년 영어: 처음 배우는 단어와 문장 — 인사와 자기소개, 1~20의 수, 색깔, 옷, 동물, 가족과 몸. 그림이 많고 문제가 짧아요."),
     ("grade-4", "초등 4학년", 4, "초등 4학년 영어: 학용품과 과목, 음식과 음료, 날씨와 계절, 100까지의 수, 시각 읽기. 짧은 문제로 어휘를 익혀요."),
     ("grade-5", "초등 5학년", 5, "초등 5학년 영어: be동사, have got, can, 방과 가구, 취미, 도시와 교통, 쇼핑과 가격."),
     ("grade-6", "초등 6학년", 6, "초등 6학년 영어: 인칭대명사와 be동사, have got, 명사의 복수형, a/an과 this/that, 의문사, 짧은 글 읽기, 일상 대화 — 중학교 준비."),
     ("grade-7", "중학교 1학년", 7, "중학교 1학년 영어: 소유격과 ’s, 현재시제의 긍정·부정·의문, 빈도부사, can, 전치사, 시각과 날짜, 학교와 가족 어휘, 읽기."),
     ("grade-8", "중학교 2학년", 8, "중학교 2학년 영어: 현재진행형, 과거시제(be동사, 규칙·불규칙동사, did), some과 any, 비교급과 최상급, 미래 표현, 대명사, 어휘, 읽기, 상황별 대화."),
     ("grade-9", "중학교 3학년", 9, "중학교 3학년 영어: 현재완료와 since, for, 현재완료와 과거시제, 과거진행형, 조건문, 방법의 부사, 관계사절, 조동사, 수동태, 읽기, 상황별 대화 — 고등학교 준비."),
     ("grade-10", "고등학교 1학년", 10, "고등학교 1학년 영어(공통영어1·2): 현재완료진행형, 과거완료, 2형·3형 조건문, 간접화법, 동명사와 to부정사, 부가의문문, 콩글리시, 여러 시제의 수동태, 분사, 연결어, 구동사, 단어 만들기, 읽기, 격식 있는 편지."),
     ("grade-11", "고등학교 2학년", 11, "고등학교 2학년 영어(영어Ⅰ·Ⅱ): 시제 총정리, 조동사 + have p.p., I wish, 조건문과 혼합 조건문, 미래완료, It’s time과 had better, 전달 동사, 연어, 자주 하는 실수, 논설문 읽기와 연결어."),
     ("grade-12", "고등학교 3학년", 12, "고등학교 3학년 영어(영어 독해와 작문): 도치, 강조 구문, “~라고 한다” 수동태, 경제와 사회 어휘, 어려운 글 읽기, 수능 어법 복습, 수능 어휘, 피해야 할 실수, 영어 글쓰기.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "kr" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "kr" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "kr" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "kr", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "kr", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "kr" and g["subject"] == "english"}))
