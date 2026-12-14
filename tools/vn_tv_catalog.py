# -*- coding: utf-8 -*-
"""catalog.json に Việt Nam / Tiếng Việt – Ngữ văn の教科と学年を足す（content/vn/tieng-viet にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "vn", "slug": "tieng-viet", "name": "Tiếng Việt – Ngữ văn",
        "intro": "Từ lớp 1 đến lớp 9: bài học ngắn, 100 câu hỏi có đáp án ngay và phiếu bài tập in được.\nPhiếu bài tập Tiếng Việt và Ngữ văn có đáp án: chữ cái, thanh điệu, vần, chính tả, từ loại, câu, dấu câu, biện pháp tu từ, từ đồng nghĩa, từ đồng âm, từ Hán Việt, tục ngữ, thơ lục bát, thơ Đường luật, văn nghị luận và tác giả, tác phẩm. Mỗi chủ đề có bài học ngắn, 100 câu hỏi và phiếu bài tập khổ A4; bám sát Chương trình môn Ngữ văn (GDPT 2018).",
        "sort": 0}
INTRO = {
    1: "Tiếng Việt lớp 1: bảng chữ cái, thanh điệu, c/k, g/gh, ng/ngh, vần, viết hoa và dấu câu.",
    2: "Tiếng Việt lớp 2: từ chỉ sự vật, hoạt động, đặc điểm, câu giới thiệu, câu nêu hoạt động, dấu câu, chính tả tr/ch, s/x và từ trái nghĩa.",
    3: "Tiếng Việt lớp 3: so sánh, nhân hóa, câu kể, câu hỏi, câu cảm, câu khiến, chính tả d/gi/r và l/n.",
    4: "Tiếng Việt lớp 4: danh từ, động từ, tính từ, chủ ngữ và vị ngữ, trạng ngữ.",
    5: "Tiếng Việt lớp 5: từ đồng nghĩa, từ đồng âm và từ nhiều nghĩa, đại từ, kết từ và câu ghép.",
    6: "Ngữ văn lớp 6: từ đơn, từ ghép, từ láy, ẩn dụ và hoán dụ, truyện dân gian, thơ lục bát và tác giả, tác phẩm.",
    7: "Ngữ văn lớp 7: số từ và phó từ, nói quá và nói giảm nói tránh, tục ngữ, văn nghị luận và tác giả, tác phẩm.",
    8: "Ngữ văn lớp 8: trợ từ, thán từ, nghĩa tường minh và hàm ý, biện pháp tu từ, từ Hán Việt và thơ Đường luật.",
    9: "Ngữ văn lớp 9: thành phần biệt lập, lời dẫn, phương châm hội thoại, nghị luận xã hội và tác giả, tác phẩm.",
}
c = json.load(open(P, encoding="utf-8"))
if any(s["country"] == "vn" and s["slug"] == "tieng-viet" for s in c["subjects"]):
    c["subjects"] = [SUBJ if (s["country"] == "vn" and s["slug"] == "tieng-viet") else s for s in c["subjects"]]
else:
    c["subjects"].append(SUBJ)
have = {g["slug"] for g in c["grades"] if g["country"] == "vn" and g["subject"] == "tieng-viet"}
base = os.path.join(HERE, "..", "content", "vn", "tieng-viet")
for n in range(1, 10):
    slug = "lop-%d" % n
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "vn", "subject": "tieng-viet", "slug": slug, "name": "Lớp %d" % n, "intro": INTRO[n], "sort": n})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok")
