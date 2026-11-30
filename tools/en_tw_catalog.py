# -*- coding: utf-8 -*-
"""catalog.json に 臺灣 / 英語 の教科と學年を足す（content/tw/english にある學年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "tw", "slug": "english", "name": "英語",
        "intro": "每個單元有簡短講解、100道立即批改的練習題和可列印的學習單，從國小三年級到高中三年級。\n國小三年級到高中三年級的英語練習題（附答案）：每個單元有用中文寫的簡短講解，100道語法、字彙、閱讀理解和溝通練習題，做完立即批改，還有A4可列印的學習單。依據十二年國民基本教育課程綱要 語文領域—英語文（108課綱）編排，適合課堂練習、複習和會考、學測備考。",
        "sort": 3}
G = [("grade-3", "國小三年級", 3, "三年級英語：第一批單字和句子——打招呼、自我介紹、1～20的數字、顏色、衣服、動物、家庭和身體。圖片多，題目很短。"),
     ("grade-4", "國小四年級", 4, "四年級英語：文具和科目、食物和飲料、天氣和季節、100以內的數字和認讀時間。用簡短的練習鞏固字彙。"),
     ("grade-5", "國小五年級", 5, "五年級英語：be 動詞、have got 和 can，房間和家具、愛好、城市和交通、購物和價錢。"),
     ("grade-6", "國小六年級", 6, "六年級英語：人稱代名詞和 be 動詞、have got、名詞複數、a/an 和 this/that、疑問詞、閱讀小短文和日常對話——為升入國中做準備。"),
     ("grade-7", "國中七年級", 7, "七年級英語：所有格形容詞和名詞所有格，現在簡單式的肯定、否定和疑問，頻率副詞，can，介系詞，時間和日期，學校和家庭的字彙，閱讀理解。"),
     ("grade-8", "國中八年級", 8, "八年級英語：現在進行式，過去簡單式（be 動詞、規則和不規則動詞、did），some 和 any，比較級和最高級，未來式，代名詞，字彙，閱讀和情景對話。"),
     ("grade-9", "國中九年級", 9, "九年級英語：現在完成式和 since、for，現在完成式還是過去簡單式，過去進行式，條件句，方式副詞，關係子句，助動詞，被動語態，閱讀和情景對話——為會考做準備。"),
     ("grade-10", "高中一年級", 10, "高一英語：現在完成進行式，過去完成式，第二、三類條件句，間接引述，動名詞和不定詞，附加問句，各種時態的被動語態，分詞，連接詞，片語動詞，構詞法，閱讀和正式書信。"),
     ("grade-11", "高中二年級", 11, "高二英語：時態複習，助動詞完成式，I wish，條件句和混合條件句，未來完成式，It’s time 和 had better，引述動詞，慣用搭配，常見錯誤，議論文的閱讀和連接詞。"),
     ("grade-12", "高中三年級", 12, "高三英語：倒裝句，強調句，「據說」類被動語態，經濟和社會的字彙，較難的語篇，學測語法複習、學測字彙、要避免的錯誤和書面表達。")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "tw" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "tw" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "tw" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "tw", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "tw", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "tw" and g["subject"] == "english"}))
