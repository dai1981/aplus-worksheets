# -*- coding: utf-8 -*-
"""catalog.json に 대한민국 / 국어 の教科と学年を足す（content/kr/korean にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "kr", "slug": "korean", "name": "국어",
        "intro": "초등학교와 중학교 국어 무료 학습지: 자음과 모음, 받침, 흉내 내는 말, 높임말, 띄어쓰기, 속담과 관용 표현, 사자성어, 맞춤법, 이어 주는 말, 사실과 의견, 주장과 근거, 비유 표현, 이야기의 구성, 품사와 문장 성분, 음운의 변동, 논증과 오류, 높임 표현, 고전 시가. 단원마다 짧은 설명, 바로 채점되는 100문제 온라인 연습, A4 인쇄용 학습지와 정답이 있습니다. 2022 개정 국어과 교육과정에 맞추었습니다.",
        "sort": 0}
G = [("grade-1", "초등 1학년", 1, "초등 1학년 국어: 자음과 모음, 글자의 짜임과 받침, 흉내 내는 말, 반대말, 문장 부호, 문장 만들기. 단원마다 100문제."),
     ("grade-2", "초등 2학년", 2, "초등 2학년 국어: 높임말, 소리와 글자가 다른 낱말, 비슷한 말, 헷갈리는 낱말, 꾸며 주는 말. 단원마다 100문제."),
     ("grade-3", "초등 3학년", 3, "초등 3학년 국어: 국어사전 찾기, 속담, 띄어쓰기, 문장의 종류, 동음이의어. 단원마다 100문제."),
     ("grade-4", "초등 4학년", 4, "초등 4학년 국어: 관용 표현, 비유하는 표현, 사실과 의견, 이어 주는 말, 시간을 나타내는 표현. 단원마다 100문제."),
     ("grade-5", "초등 5학년", 5, "초등 5학년 국어: 낱말의 짜임, 사자성어, 설명하는 방법, 주장과 근거, 헷갈리는 맞춤법. 단원마다 100문제."),
     ("grade-6", "초등 6학년", 6, "초등 6학년 국어: 다의어와 동음이의어, 문장의 호응, 토론, 매체 자료 읽기, 이야기의 구성. 단원마다 100문제."),
     ("grade-7", "중학교 1학년", 7, "중학교 1학년 국어: 품사, 단어의 짜임, 시의 표현과 심상, 소설의 시점과 갈등. 단원마다 100문제."),
     ("grade-8", "중학교 2학년", 8, "중학교 2학년 국어: 문장 성분, 문장의 짜임, 음운의 변동, 논증 방법과 오류. 단원마다 100문제."),
     ("grade-9", "중학교 3학년", 9, "중학교 3학년 국어: 자음과 모음의 체계, 한글의 창제 원리, 높임 표현, 피동과 사동, 고전 시가. 단원마다 100문제.")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "kr" and s["slug"] == "korean" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "kr" and s["slug"] == "korean") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "kr" and g["subject"] == "korean"}
base = os.path.join(HERE, "..", "content", "kr", "korean")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "kr", "subject": "korean", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
