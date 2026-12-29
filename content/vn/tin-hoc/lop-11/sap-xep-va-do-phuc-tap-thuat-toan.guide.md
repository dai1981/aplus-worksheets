## Máy nhanh gấp mười có cứu được không?
Thuật toán A cần n² bước, thuật toán B cần khoảng n × log₂n bước. Với một triệu phần tử: A cần 1 000 000 000 000 bước, B cần khoảng 20 000 000. Chạy A trên máy **nhanh gấp mười** vẫn thua B trên máy cũ, thua rất xa. Thuật toán tốt quý hơn máy mới.

## Đếm bước, không đếm giây
Giây phụ thuộc máy, nhiệt độ, chương trình khác đang chạy. Số bước thì không. Ta quan tâm: khi n **tăng gấp đôi**, số bước tăng thế nào?

| Kí hiệu | n gấp đôi thì | Ví dụ |
| O(1) | không đổi | lấy t[i] |
| O(log n) | thêm một bước | tìm nhị phân |
| O(n) | gấp đôi | tìm lớn nhất |
| O(n²) | gấp bốn | nổi bọt |

!fn 0 10 0 100 2 20 x^2 x .B,8,64 .R,8,8 | Đường cong là n², đường thẳng là n. Ở n = 8, khoảng cách đã là 64 so với 8.

## Chèn, viết bằng Python
```py
def chen(t):
    for i in range(1, len(t)):
        x = t[i]
        j = i - 1
        while j >= 0 and t[j] > x:
            t[j + 1] = t[j]
            j = j - 1
        t[j + 1] = x
        print(t)

chen([7, 3, 9, 4])
---
[3, 7, 9, 4]
[3, 7, 9, 4]
[3, 4, 7, 9]
```

Phải giữ x ra ngoài trước, vì ô của nó sắp bị ghi đè. Điều kiện `j >= 0` đứng **trước** `t[j] > x`: nếu đảo lại, khi j = −1 Python sẽ lặng lẽ nhìn vào phần tử cuối.

## Nổi bọt có cờ báo
```py
def noi_bot(t):
    n = len(t)
    luot = 0
    doi = True
    while doi:
        doi = False
        luot = luot + 1
        for i in range(n - luot):
            if t[i] > t[i + 1]:
                t[i], t[i + 1] = t[i + 1], t[i]
                doi = True
    return luot

print(noi_bot([1, 2, 3, 4, 5]))
print(noi_bot([5, 4, 3, 2, 1]))
---
1
5
```

Dãy đã đúng chỉ mất một lượt kiểm tra. Đó là trường hợp **tốt nhất**, O(n). Trường hợp **xấu nhất** là dãy ngược.

::: Ước lượng thời gian
? Sắp xếp nổi bọt 2000 phần tử mất 0,5 giây. Với 10 000 phần tử mất khoảng bao lâu?
n tăng 5 lần.
Với O(n²), thời gian tăng 5 × 5 = 25 lần.
0,5 × 25 = 12,5
= Khoảng 12,5 giây
:::

## Đọc độ phức tạp từ mã
- Hai vòng lặp **nối tiếp**: n + n, vẫn là O(n).
- Hai vòng **lồng nhau**: n × n, là O(n²).
- Mỗi vòng chia đôi: O(log n).
- Vòng trong chỉ chạy 10 lần cố định: 10n, vẫn là O(n).

O bỏ qua hằng số. Vì vậy với n nhỏ, thuật toán “chậm hơn” trên lí thuyết đôi khi lại nhanh hơn thật.

## Kiểm thử một hàm sắp xếp
Đừng chỉ thử [3, 1, 2]. Hãy thử: danh sách rỗng, một phần tử, tất cả bằng nhau, đã đúng, ngược hoàn toàn, có số âm. Và so với `sorted(t)` trên 1000 danh sách ngẫu nhiên: máy kiểm tra máy.

## Phòng thí nghiệm tốc độ
Đo thời gian ba cách sắp xếp với n = 500, 1000, 2000, 4000. Lập tỉ số giữa hai dòng liên tiếp. Nếu tỉ số gần 4, em vừa **thấy** O(n²) bằng thực nghiệm. Thử tiếp với `sorted()` có sẵn. Vẽ cả bốn đường trên một biểu đồ, và viết một câu cho người không học tin học hiểu được.
