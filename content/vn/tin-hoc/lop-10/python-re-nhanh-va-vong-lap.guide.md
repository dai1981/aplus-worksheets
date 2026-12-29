## Khoảng trắng có quyền lực
Trong Python, lùi đầu dòng không phải để cho đẹp. Nó cho biết lệnh nào **thuộc về** câu if hay for.

```py
diem = 4
if diem >= 5:
    print("Đạt")
    print("Chúc mừng")
print("Hết")
---
Hết
```

Nếu dòng “Chúc mừng” không lùi vào, bạn 4 điểm cũng được chúc mừng.

## elif: dừng ở cánh cửa đầu tiên mở được
```py
cao = 172
if cao >= 180:
    co = "XL"
elif cao >= 170:
    co = "L"
elif cao >= 160:
    co = "M"
else:
    co = "S"
print(co)
---
L
```

172 cũng ≥ 160, nhưng Python đã đi qua cửa L rồi. Viết ngược từ nhỏ đến lớn thì hầu hết mọi người nhận cỡ M.

## range: ba tham số, một cái bẫy
| Viết | Dãy số |
| range(4) | 0, 1, 2, 3 |
| range(2, 6) | 2, 3, 4, 5 |
| range(1, 10, 3) | 1, 4, 7 |
| range(5, 0, −1) | 5, 4, 3, 2, 1 |

Số cuối **không bao giờ** được lấy. Muốn từ 1 đến n, viết range(1, n + 1).

## Cộng dồn, đếm, tìm lớn nhất
```py
mua = [12, 0, 35, 8, 0, 21]
tong = 0
ngay_kho = 0
for m in mua:
    tong = tong + m
    if m == 0:
        ngay_kho = ngay_kho + 1
print(tong, ngay_kho)
---
76 2
```

Hai biến được đặt về 0 **trước** vòng lặp. Đặt vào trong thì chúng bị xoá trắng ở mỗi vòng.

## while: khi chưa biết mấy lần
```py
tien = 1000
nam = 0
while tien < 2000:
    tien = tien * 1.1
    nam = nam + 1
print(nam)
---
8
```

Gửi tiết kiệm lãi 10% mỗi năm thì sau 8 năm tiền mới gấp đôi, chứ không phải 10 năm. Lãi cũng đẻ ra lãi.

Quên dòng đổi `tien` là chương trình chạy mãi. Trên bàn phím, **Ctrl + C** sẽ cứu bạn.

::: Lặp bao nhiêu lần?
? n = 100; while n > 1: n = n // 3. Vòng lặp chạy mấy lần?
100 thành 33, rồi 11, rồi 3, rồi 1.
Tại 1, điều kiện sai nên dừng.
= 4 lần
:::

## Vòng lặp lồng nhau
```py
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()
---
1 2 3 
2 4 6 
3 6 9 
```

`end=" "` giữ con trỏ ở lại dòng. Lệnh `print()` trống ở cuối vòng ngoài mới xuống dòng. Nó lùi vào **một** mức, không phải hai.

## break và continue
break là bước ra khỏi vòng lặp. continue là bỏ qua phần còn lại của vòng này rồi sang vòng sau. Dùng ít thì chương trình gọn, dùng nhiều thì người đọc bị lạc.

## Trò đoán số ngược
Bạn nghĩ một số từ 1 đến 100, **chương trình** đoán. Bạn chỉ gõ “lớn”, “nhỏ” hoặc “đúng”. Dùng while và hai biến thap, cao. Chương trình phải đoán được trong 7 lượt. Rồi thử nói dối nó một lần: làm sao để chương trình phát hiện ra?
