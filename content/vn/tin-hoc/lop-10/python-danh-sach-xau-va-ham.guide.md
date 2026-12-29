## Toa tàu đánh số từ 0
!cells Sa_Pa Huế Đà_Lạt Cà_Mau | Danh sách noi: bốn phần tử, chỉ số từ 0 đến 3.

```py
noi = ["Sa Pa", "Huế", "Đà Lạt", "Cà Mau"]
print(noi[1])
print(noi[-1])
print(len(noi))
---
Huế
Cà Mau
4
```

Có 4 phần tử nhưng **không có** noi[4]. Hỏi noi[4] thì gặp IndexError. Muốn phần tử cuối, viết noi[−1] cho chắc.

## Cắt lát
`t[a:b]` lấy từ a đến **trước** b. Hãy tưởng tượng con dao đặt vào khe giữa các toa: số lượng luôn là b − a.

```py
tu = "chocolate"
print(tu[0:3], tu[5:], tu[::-1])
---
cho late etalocohc
```

## Danh sách đổi được, xâu thì không
```py
gio = ["cam", "ổi"]
gio.append("mận")
gio[0] = "bưởi"
print(gio)
s = "mèo"
s = "M" + s[1:]
print(s)
---
['bưởi', 'ổi', 'mận']
Mèo
```

Viết `s[0] = "M"` sẽ báo lỗi. Với xâu, ta phải tạo xâu **mới**.

Bẫy khác: `b = a` với danh sách không chép ra bản thứ hai. Đó là hai cái tên cho cùng một danh sách. Muốn chép, viết `b = a[:]`.

## Hàm: chiếc máy xay
!pic vnd-ham

Bỏ nguyên liệu vào (tham số), lấy sản phẩm ra (return). Viết một lần, dùng trăm lần.

```py
def tien_dien(so):
    if so <= 50:
        return so * 2000
    return 50 * 2000 + (so - 50) * 2500

print(tien_dien(40))
print(tien_dien(80))
---
80000
175000
```

(Giá điện ở đây được đơn giản hoá.) Gặp return là hàm **kết thúc ngay**. Vì vậy không cần else.

## print khác return
| | print | return |
| Ai nhận được? | mắt người | chương trình |
| Dùng tiếp để tính? | không | được |
| Quên thì sao? | không thấy gì | hàm cho None |

::: Hàm lồng nhau
? def g(x): return x * x − 1. Tính g(g(2)).
Trong cùng trước: g(2) = 4 − 1 = 3.
g(3) = 9 − 1 = 8
= 8
:::

## Biến sống ở đâu?
Biến tạo trong hàm chỉ sống trong hàm. Ra khỏi hàm là biến mất. Nhờ vậy hai người viết hai hàm đều dùng tên *i* mà không giẫm chân nhau.

## Việc nhỏ hay dùng
- `"-".join(["27", "12", "2026"])` cho “27-12-2026”.
- `"sữa,trứng,bột".split(",")` cho danh sách ba phần tử.
- `"huế".upper()` cho “HUẾ”.
- `3 in [1, 2, 3]` cho True.

## Bộ công cụ cá nhân
Viết ba hàm em thật sự cần: đổi điểm số thành xếp loại, đếm nguyên âm trong một từ, tính tuổi từ năm sinh. Với mỗi hàm, ghi trước ba cặp “đưa vào – mong nhận ra”. Đổi tệp với một bạn: bạn ấy chỉ được **gọi** hàm, không được xem bên trong. Tên hàm có đủ rõ để bạn dùng đúng ngay không?
