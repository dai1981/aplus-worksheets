# -*- coding: utf-8 -*-
"""catalog.json に 中国 / 语文 の教科と学年を足す（content/cn/yuwen にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "cn", "slug": "yuwen", "name": "语文",
        "intro": "小学和初中语文免费练习题：汉语拼音、笔画和部首、多音字、近义词和反义词、量词、成语、歇后语、修辞手法、病句、标点符号、古诗词、文言文和名著常识，以及初中的词性、短语、句子成分、复句、病句类型、说明文、议论文和文言知识。每个单元有简短讲解、100题在线练习（即时判分），以及A4可打印的练习题和答案。依据义务教育语文课程标准（2022年版），按统编版教材的内容编排。",
        "sort": 0}
G = [("grade-1", "一年级", 1, "一年级语文：汉语拼音、拼音和词语、笔画、偏旁部首、反义词、量词、句末标点和古诗，每单元100题。"),
     ("grade-2", "二年级", 2, "二年级语文：音序查字法、部首查字法、形近字、近义词、ABB式词语、词语搭配和古诗，每单元100题。"),
     ("grade-3", "三年级", 3, "三年级语文：多音字、“的地得”、成语、比喻和拟人、冒号和引号、寓言故事和古诗，每单元100题。"),
     ("grade-4", "四年级", 4, "四年级语文：关联词、修改病句、修辞手法、成语填空、神话故事、歇后语和古诗，每单元100题。"),
     ("grade-5", "五年级", 5, "五年级语文：文言文入门、四大名著、说明方法、缩句、分号省略号破折号书名号和古诗，每单元100题。"),
     ("grade-6", "六年级", 6, "六年级语文：文言文阅读、作家与作品、句式转换、名言警句和谚语、古诗，每单元100题。"),
     ("grade-7", "七年级", 7, "七年级语文：词性、表达方式和记叙顺序、人物和环境描写、《论语》《狼》《木兰诗》等文言文、名著导读和古诗词，每单元100题。"),
     ("grade-8", "八年级", 8, "八年级语文：短语的结构、病句的类型和修改、说明文、《桃花源记》《三峡》等文言文、名著导读和古诗词，每单元100题。"),
     ("grade-9", "九年级", 9, "九年级语文：句子成分、复句和关联词、议论文、文言知识、《岳阳楼记》《出师表》等文言文、名著导读和古诗词，每单元100题。")]
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "cn" and s["slug"] == "yuwen" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "cn" and s["slug"] == "yuwen") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "cn" and g["subject"] == "yuwen"}
base = os.path.join(HERE, "..", "content", "cn", "yuwen")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "cn", "subject": "yuwen", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
