# -*- coding: utf-8 -*-
"""catalog.json に 中国 / 英语 の教科と学年を足す（content/cn/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "cn", "slug": "english", "name": "英语",
        "intro": "每个单元有简短讲解、100道即时判分的练习题和可打印的练习纸，从三年级到高三。\n小学三年级到高三的英语练习题（附答案）：每个单元有用中文写的简短讲解，100道语法、词汇、阅读理解和情景交际练习题，做完立即判分，还有A4可打印的练习纸。依据义务教育英语课程标准（2022年版）和普通高中英语课程标准（2017年版2020年修订）编排，适合课堂练习、复习和中考、高考备考。",
        "sort": 3}
G = [("grade-3", "三年级", 3, "三年级英语：第一批单词和句子——打招呼、自我介绍、1～20的数字、颜色、衣服、动物、家庭和身体。图片多，题目很短。"),
     ("grade-4", "四年级", 4, "四年级英语：学习用品和学科、食物和饮料、天气和季节、100以内的数字和认读时间。用简短的练习巩固词汇。"),
     ("grade-5", "五年级", 5, "五年级英语：be 动词、have got 和 can，房间和家具、爱好、城市和交通、购物和价钱。"),
     ("grade-6", "六年级", 6, "六年级英语：人称代词和 be 动词、have got、名词复数、a/an 和 this/that、疑问词、阅读小短文和日常对话——为升入初中做准备。"),
     ("grade-7", "七年级", 7, "七年级英语：物主代词和所有格，一般现在时的肯定、否定和疑问，频度副词，can，介词，时间和日期，学校和家庭的词汇，阅读理解。"),
     ("grade-8", "八年级", 8, "八年级英语：现在进行时，一般过去时（be 动词、规则和不规则动词、did），some 和 any，比较级和最高级，将来时，代词，词汇，阅读和情景对话。"),
     ("grade-9", "九年级", 9, "九年级英语：现在完成时和 since、for，现在完成时还是一般过去时，过去进行时，条件句，方式副词，定语从句，情态动词，被动语态，阅读和情景对话——为中考做准备。"),
     ("grade-10", "高一", 10, "高一英语：现在完成进行时，过去完成时，第二、三类条件句，间接引语，动名词和不定式，反意疑问句，各种时态的被动语态，分词，连接词，短语动词，构词法，阅读和正式书信。"),
     ("grade-11", "高二", 11, "高二英语：时态复习，情态动词完成式，I wish，条件句和混合条件句，将来完成时，It’s time 和 had better，引述动词，固定搭配，常见错误，议论文的阅读和连接词。"),
     ("grade-12", "高三", 12, "高三英语：倒装句，强调句，“据说”类被动语态，经济和社会的词汇，较难的语篇，高考语法复习、高考词汇、要避免的错误和书面表达。")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "cn" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "cn" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "cn" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "cn", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "cn", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "cn" and g["subject"] == "english"}))
