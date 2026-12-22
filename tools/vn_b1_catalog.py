# -*- coding: utf-8 -*-
"""Adds the DTZ and Goethe-Zertifikat B1 practice with Vietnamese instructions (country vn) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC = "vn"
SUBJ = [
    ("dtz", "DTZ tiếng Đức (Deutsch-Test für Zuwanderer)",
     "Luyện thi tiếng Đức dành cho người nhập cư (DTZ, A2–B1) với giải thích bằng tiếng Việt: đọc bảng, quảng cáo, thông báo và thư, "
     "Sprachbausteine, ngữ pháp và từ vựng, cách diễn đạt cố định để viết và nói. Đề bài bằng tiếng Đức như trong kỳ thi. 1000 câu hỏi có đáp án cho mỗi chủ đề.",
     [("doc", "Đọc", "Bảng chỉ dẫn, quảng cáo, thông báo và thư: 1000 câu hỏi đọc tiếng Đức cho mỗi chủ đề, giải thích bằng tiếng Việt, từ dễ đến mức độ thi."),
      ("sprachbausteine-ngu-phap-va-tu-vung", "Sprachbausteine, ngữ pháp và từ vựng",
       "Thư điền khuyết, động từ và thì, cấu trúc câu và từ nối, mạo từ, giới từ và tính từ, từ vựng đời sống hằng ngày: 1000 câu hỏi cho mỗi chủ đề."),
      ("viet-va-noi", "Viết và nói", "Viết thư và e-mail, cách nói hằng ngày, cùng lên kế hoạch và thảo luận: 1000 câu hỏi cho mỗi chủ đề.")]),
    ("goethe-zertifikat-b1", "Goethe-Zertifikat B1 (tiếng Đức)",
     "Luyện thi Goethe-Zertifikat B1 tiếng Đức với giải thích bằng tiếng Việt: năm phần của phần thi đọc, ngữ pháp và từ vựng B1, cách diễn đạt cố định "
     "để viết và nói. Đề bài bằng tiếng Đức như trong kỳ thi. 1000 câu hỏi có đáp án cho mỗi chủ đề.",
     [("doc", "Đọc", "Phần 1 đến 5: blog và e-mail, bài báo, quảng cáo, ý kiến và quy định, cùng bài đọc tổng hợp: 1000 câu hỏi cho mỗi phần."),
      ("ngu-phap", "Ngữ pháp", "Perfekt và Präteritum, mệnh đề phụ và từ nối, mệnh đề quan hệ, bị động và Konjunktiv II, động từ đi với giới từ, tính từ và giới từ: 1000 câu hỏi cho mỗi chủ đề."),
      ("tu-vung", "Từ vựng", "Nhà ở, mua sắm và thời gian rảnh; công việc, cơ quan và sức khỏe; cụm từ cố định và cấu tạo từ: 1000 câu hỏi cho mỗi chủ đề."),
      ("viet-va-noi", "Viết và nói", "E-mail và thư, cùng lên kế hoạch, thuyết trình và thảo luận: 1000 câu hỏi cho mỗi chủ đề.")]),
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
