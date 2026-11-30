# -*- coding: utf-8 -*-
"""catalog.json に Việt Nam / Tiếng Anh の教科と学年を足す（content/vn/english にある学年だけ）。何度実行しても同じ結果"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")
SUBJ = {"country": "vn", "slug": "english", "name": "Tiếng Anh",
        "intro": "Mỗi bài có phần bài học ngắn, 100 câu luyện tập được chấm ngay và phiếu bài tập để in, từ lớp 3 đến lớp 12.\nPhiếu bài tập Tiếng Anh có đáp án từ lớp 3 đến lớp 12: mỗi bài có phần giải thích ngắn bằng tiếng Việt, 100 câu trắc nghiệm về ngữ pháp, từ vựng, đọc hiểu và giao tiếp, làm xong được chấm ngay, kèm phiếu bài tập khổ A4 để in. Bài học bám theo Chương trình môn Tiếng Anh trong Chương trình giáo dục phổ thông 2018 (bậc 1 ở tiểu học, bậc 2 ở THCS, bậc 3 ở THPT), phù hợp để luyện tập trên lớp, ôn tập ở nhà, ôn thi vào lớp 10 và thi tốt nghiệp THPT.",
        "sort": 3}
G = [("lop-3", "Lớp 3", 3, "Tiếng Anh lớp 3: những từ và câu đầu tiên – chào hỏi, giới thiệu bản thân, số từ 1 đến 20, màu sắc, quần áo, con vật, gia đình và cơ thể. Nhiều tranh, câu hỏi rất ngắn."),
     ("lop-4", "Lớp 4", 4, "Tiếng Anh lớp 4: đồ dùng học tập và môn học, đồ ăn và thức uống, thời tiết và các mùa, số đến 100 và xem giờ. Luyện từ vựng bằng các bài tập ngắn."),
     ("lop-5", "Lớp 5", 5, "Tiếng Anh lớp 5: động từ be, have got và can, phòng và đồ đạc, sở thích, thành phố và giao thông, mua sắm và giá tiền."),
     ("lop-6", "Lớp 6", 6, "Tiếng Anh lớp 6: đại từ nhân xưng và be, have got, danh từ số nhiều, a/an và this/that, từ để hỏi, đọc đoạn văn ngắn và hội thoại hằng ngày."),
     ("lop-7", "Lớp 7", 7, "Tiếng Anh lớp 7: tính từ sở hữu và ’s, thì hiện tại đơn ở câu khẳng định, phủ định và câu hỏi, trạng từ tần suất, can, giới từ, giờ và ngày tháng, từ vựng về trường học và gia đình, đọc hiểu."),
     ("lop-8", "Lớp 8", 8, "Tiếng Anh lớp 8: thì hiện tại tiếp diễn, quá khứ đơn (be, động từ có quy tắc và bất quy tắc, did), some và any, so sánh hơn và nhất, tương lai, đại từ, từ vựng, đọc hiểu và hội thoại theo tình huống."),
     ("lop-9", "Lớp 9", 9, "Tiếng Anh lớp 9: thì hiện tại hoàn thành với since và for, hiện tại hoàn thành hay quá khứ đơn, quá khứ tiếp diễn, câu điều kiện, trạng từ cách thức, mệnh đề quan hệ, động từ khuyết thiếu, câu bị động, đọc hiểu và hội thoại – chuẩn bị thi vào lớp 10."),
     ("lop-10", "Lớp 10", 10, "Tiếng Anh lớp 10: hiện tại hoàn thành tiếp diễn, quá khứ hoàn thành, câu điều kiện loại 2 và 3, câu tường thuật, V-ing và to V, câu hỏi đuôi, bị động ở các thì, phân từ, từ nối, cụm động từ, cấu tạo từ, đọc hiểu và thư trang trọng."),
     ("lop-11", "Lớp 11", 11, "Tiếng Anh lớp 11: ôn tập các thì, modal + have V3, câu ước, câu điều kiện và câu điều kiện hỗn hợp, tương lai hoàn thành, It’s time và had better, động từ tường thuật, cụm từ cố định, lỗi thường gặp, đọc bài nghị luận và từ nối."),
     ("lop-12", "Lớp 12", 12, "Tiếng Anh lớp 12: câu đảo ngữ, câu chẻ, bị động “người ta nói”, từ vựng kinh tế và xã hội, văn bản khó, ôn thi tốt nghiệp THPT về ngữ pháp, từ vựng, lỗi cần tránh và kỹ năng viết.")]
c = json.load(open(P, encoding="utf-8"))
if not any(s["country"] == "vn" and s["slug"] == "english" for s in c["subjects"]):
    c["subjects"].append(SUBJ)
else:
    c["subjects"] = [SUBJ if (s["country"] == "vn" and s["slug"] == "english") else s for s in c["subjects"]]
have = {g["slug"] for g in c["grades"] if g["country"] == "vn" and g["subject"] == "english"}
base = os.path.join(HERE, "..", "content", "vn", "english")
for slug, name, sort, intro in G:
    if slug not in have and os.path.isdir(os.path.join(base, slug)):
        c["grades"].append({"country": "vn", "subject": "english", "slug": slug, "name": name, "intro": intro, "sort": sort})
with open(P, "w", encoding="utf-8") as f:
    f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
print("ok", sorted({g["slug"] for g in c["grades"] if g["country"] == "vn" and g["subject"] == "english"}))
