## Từ khối lệnh sang dòng lệnh
Ở THCS, bạn kéo khối. Từ đây bạn **gõ**. Cái được là tốc độ và tự do. Cái mất là người gác cổng: không còn hình dạng khối ngăn bạn ghép sai. Một dấu ngoặc thiếu cũng đủ làm chương trình đứng lại.

```py
ten = "Mai"
tuoi = 15
print("Chào", ten)
print("Năm sau em", tuoi + 1, "tuổi")
---
Chào Mai
Năm sau em 16 tuổi
```

Dấu phẩy trong print tự thêm một khoảng trắng. Tên biến không có dấu cách, không bắt đầu bằng số, và *Ten* khác *ten*.

## Dấu = không phải là “bằng”
Dòng `x = x + 3` vô nghĩa trong Toán, nhưng rất có nghĩa ở đây: tính vế phải trước, rồi **cất** vào tên bên trái.

```py
a = 5
b = a
a = a * 2
print(a, b)
---
10 5
```

b không đổi theo a. Khi gán, b nhận **giá trị lúc đó**, chứ không bám theo a mãi.

Python còn cho đổi chỗ trong một dòng: `a, b = b, a`. Không cần biến tạm.

## Bốn kiểu cơ bản
| Kiểu | Ví dụ | Ghi nhớ |
| int | 42, −7 | số nguyên |
| float | 3.5, 2.0 | dấu chấm, không phải dấu phẩy |
| str | "42" | luôn có nháy |
| bool | True, False | viết hoa chữ đầu |

Viết `3,5` thì Python hiểu là **hai số** 3 và 5. Đây là lỗi rất Việt Nam!

## Ba phép chia
```py
phut = 200
print(phut / 60)
print(phut // 60)
print(phut % 60)
---
3.3333333333333335
3
20
```

200 phút là 3 giờ 20 phút. Cặp đôi // và % dùng để **tách**: giờ và phút, chục và đơn vị, thùng và lon lẻ.

Phép / luôn cho float: `6 / 2` là 3.0, không phải 3.

::: Tách chữ số
? Lấy chữ số hàng chục của n = 4837 bằng phép toán nào?
n // 10 bỏ chữ số cuối, còn lại 483.
Lấy tiếp phần dư khi chia 483 cho 10, được 3.
= n // 10 % 10
:::

## input() luôn trả về chữ
```py
# input: 6
so = input()
print(so * 3)
print(int(so) * 3)
---
666
18
```

Nhân xâu với 3 là **lặp lại** ba lần. Không có thông báo lỗi nào, chỉ có kết quả kì quặc. Với số thập phân dùng `float(input())`.

## Số thực không hoàn hảo
```py
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
---
0.30000000000000004
0.3
```

Máy lưu số bằng nhị phân, và 0.1 không viết gọn được trong hệ ấy, giống như {1/3} không viết gọn trong hệ mười. Tiền thì nên tính bằng **số nguyên đồng**.

## Máy trả tiền thừa
Viết chương trình nhận số tiền cần trả lại (bội của 1000) và in ra bao nhiêu tờ 50 000, 20 000, 10 000, 5000, 2000, 1000. Chỉ dùng // và %. Thử với 87 000, rồi 0. Sau đó hỏi một cô bán hàng: cô có trả đúng như chương trình không, và vì sao đôi khi không?
