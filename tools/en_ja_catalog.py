# -*- coding: utf-8 -*-
"""catalog.json に 日本 / 英語（アプリ用）の教科と学年を足す（content/jp/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "jp", "slug": "english", "name": "英語",
        "intro": "小学3年生の外国語活動から中学・高校まで、学年ごとに。単元ごとに日本語の短い説明と、文法・語彙・読解・場面の会話の100問、答えつきのA4印刷プリントがあります。和製英語や日本の生徒によくあるまちがいもあつかいます。",
        "sort": 6}
G = [("grade-3", "小学3年生", 3, "小学3年生の英語（外国語活動）：あいさつと自己紹介、1〜20の数、色、服、動物、家族と体。絵が多く、問題が短い。"),
     ("grade-4", "小学4年生", 4, "小学4年生の英語（外国語活動）：学用品と教科、食べ物と飲み物、天気と季節、100までの数、時刻。"),
     ("grade-5", "小学5年生", 5, "小学5年生の英語：be動詞、have got、can、部屋と家具、しゅみ、町と乗り物、買い物と値段。"),
     ("grade-6", "小学6年生", 6, "小学6年生の英語：代名詞と be動詞、have got、複数形、a/an と this/that、疑問詞、短い文を読む、毎日の会話 — 中学校の準備。"),
     ("grade-7", "中学1年生", 7, "中学1年生の英語：所有格、一般動詞と3単現、疑問文と否定文、頻度の副詞、can、前置詞、現在進行形、過去形、時刻と一日の生活、読むこと。"),
     ("grade-8", "中学2年生", 8, "中学2年生の英語：be動詞の過去、過去進行形、未来、比較、動名詞と不定詞、助動詞、接続詞 if、代名詞、some と any、受け身、語彙、読むこと、場面の会話。"),
     ("grade-9", "中学3年生", 9, "中学3年生の英語：現在完了と現在完了進行形、関係代名詞、分詞、間接疑問文、仮定法と I wish、副詞、語彙、読むこと、場面の会話 — 高校入試の準備。"),
     ("high-school-1", "高校1年生", 10, "高校1年生の英語（英語コミュニケーションI・論理・表現I）：過去完了、受動態、話法、付加疑問、仮定法過去完了、句動詞、語の成り立ち、和製英語、読解、つなぎの語。"),
     ("high-school-2", "高校2年生", 11, "高校2年生の英語（英語コミュニケーションII・論理・表現II）：時制のまとめ、助動詞 + have 過去分詞、仮定法のまとめと混合、未来完了、伝達動詞、コロケーション、よくあるまちがい、改まった英語。"),
     ("high-school-3", "高校3年生", 12, "高校3年生の英語（英語コミュニケーションIII・論理・表現III）：倒置、強調構文、「〜と言われている」、意見文、むずかしい長文、入試の文法・語彙・英作文の対策。")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "jp" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "jp" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "jp" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "jp", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "jp", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "jp" and g["subject"] == "english"}))
