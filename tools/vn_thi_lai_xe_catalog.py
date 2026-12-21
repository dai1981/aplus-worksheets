# -*- coding: utf-8 -*-
"""Adds the Vietnamese driving licence theory test practice (vn/thi-lai-xe) to content/catalog.json."""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CAT = os.path.join(ROOT, "content", "catalog.json")
CC, SLUG, NAME, SORT = "vn", "thi-lai-xe", "Thi lý thuyết lái xe", 5
INTRO = ("Luyện thi lý thuyết sát hạch giấy phép lái xe hạng B: biển báo hiệu, quy tắc giao thông và lái xe an toàn. "
         "Các câu hỏi được viết riêng cho trang này (không phải bộ câu hỏi chính thức) và dựa trên Luật Trật tự, an toàn giao thông đường bộ năm 2024 "
         "và Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ; mỗi chủ đề có 1000 câu hỏi kèm đáp án và giải thích. Hãy ôn thêm bộ câu hỏi chính thức, nhất là các câu điểm liệt.")
GRADES = [
    ("bien-bao-hieu", "Biển báo hiệu và tín hiệu", "Biển báo cấm, biển báo nguy hiểm, biển hiệu lệnh và chỉ dẫn, đèn tín hiệu, người điều khiển giao thông và vạch kẻ đường: 1000 câu hỏi mỗi chủ đề, từ cơ bản đến mức đề thi."),
    ("quy-tac-giao-thong", "Quy tắc giao thông", "Tốc độ và khoảng cách an toàn, nhường đường và nơi giao nhau, vượt xe và đường cao tốc, dừng đỗ, quay đầu và lùi xe: 1000 câu hỏi mỗi chủ đề."),
    ("lai-xe-an-toan", "Lái xe an toàn và người lái xe", "Giấy phép lái xe và giấy tờ, rượu bia và điện thoại, dây an toàn và trẻ em, đèn xe, thời tiết và xử lý tai nạn: 1000 câu hỏi mỗi chủ đề."),
]


def main():
    c = json.load(open(CAT))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == CC and s["slug"] == SLUG)]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == CC and g.get("subject") == SLUG)]
    c["subjects"].append({"country": CC, "slug": SLUG, "name": NAME, "intro": INTRO, "sort": SORT})
    n = 0
    for i, (g, gn, gi) in enumerate(GRADES, 1):
        if os.path.isdir(os.path.join(ROOT, "content", CC, SLUG, g)):
            c["grades"].append({"country": CC, "subject": SLUG, "slug": g, "name": gn, "intro": gi, "sort": i})
            n += 1
    print("catalog:", CC, SLUG, n)
    open(CAT, "w").write(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
