## Con bướm đêm nổi tiếng
Năm 1947, nhóm vận hành máy Harvard Mark II tìm ra một con bướm đêm kẹt trong rơ-le. Họ dán nó vào sổ và ghi: “trường hợp đầu tiên thật sự tìm thấy bọ”. Từ *bug* đã có trước đó, nhưng câu chuyện này làm nó nổi tiếng.

## Ba tầng lỗi
| Loại | Máy nói gì? | Khi nào biết? |
| cú pháp | SyntaxError | chưa chạy được dòng nào |
| khi chạy | ZeroDivisionError, IndexError… | đang chạy thì dừng |
| logic | **im lặng** | khi ai đó nhìn kết quả |

Lỗi thứ ba nguy hiểm nhất, vì mọi thứ trông rất ổn.

## Đọc thông báo từ dưới lên
```text
Traceback (most recent call last):
  File "bai3.py", line 7, in <module>
    print(tb(diem))
  File "bai3.py", line 3, in tb
    return sum(t) / len(t)
ZeroDivisionError: division by zero
```

1. **Dòng cuối**: chuyện gì xảy ra? Chia cho 0.
2. **Dòng ngay trên**: ở đâu? Dòng 3, trong hàm tb.
3. Nghĩ: len(t) bằng 0 khi nào? Khi danh sách rỗng.

Vậy dòng 3 **không sai**. Sai là ở chỗ ai đó đưa vào danh sách rỗng. Nơi máy ngã chưa chắc là nơi có hòn đá.

## Một lỗi logic điển hình
```py
def tb(t):
    tong = 0
    for x in t:
        tong = tong + x
        return tong / len(t)

print(tb([6, 8, 10]))
---
2.0
```

Trung bình phải là 8. return bị lùi vào trong vòng lặp nên hàm dừng ngay sau số đầu tiên: 6 : 3 = 2. Dời return ra ngoài **một mức** là xong.

## Chọn dữ liệu thử
Bài: xếp loại vé theo tuổi, dưới 6 miễn phí, 6 đến 15 nửa giá, còn lại nguyên giá.

!pic vnd-kiemthu

| Nhóm | Giá trị nên thử |
| bình thường | 3, 10, 40 |
| **biên** | 5, 6, 15, 16 |
| vô lí | −2, 200, “mười” |

Lỗi thích trốn ở biên. Nếu chỉ có thời gian cho bốn lần thử, hãy chọn bốn giá trị biên.

::: Tìm lỗi bằng một phép thử
? Người viết dùng `if tuoi < 15` cho vé nửa giá. Giá trị thử nào làm lộ lỗi?
Với 10 và 40, kết quả vẫn đúng.
Với 15, đề nói nửa giá, chương trình tính nguyên giá.
= 15
:::

## Hai cách soi bên trong
- **Chạy tay**: kẻ bảng, mỗi biến một cột, đi từng dòng.
- **print thăm dò**: in giá trị ở giữa vòng lặp, như `print("i =", i, "tong =", tong)`.

Trình soạn thảo còn có **điểm dừng**: máy tạm nghỉ ở dòng bạn chọn để bạn xem mọi biến.

## Kể cho con vịt nghe
Nhiều lập trình viên để một con vịt cao su trên bàn. Bí lỗi thì giải thích từng dòng **thành tiếng** cho vịt. Đến câu “dòng này thì… ơ kìa”, lỗi thường tự lộ ra. Không có vịt? Bạn cùng bàn cũng được.

## Chợ bọ
Cả lớp mở một phiên chợ. Mỗi nhóm đem đến một chương trình ngắn có đúng ba lỗi, mỗi tầng một lỗi. Người mua phải “trả giá” bằng bộ dữ liệu thử làm lộ lỗi trước khi được xem mã. Nhóm nào làm lộ lỗi logic bằng ít lần thử nhất được mang con bọ về trưng bày.
