## Danh sách trong bộ nhớ
Các phần tử của danh sách có số thứ tự liền nhau. Nhờ vậy máy nhảy thẳng tới phần tử thứ 5000 ngay, không phải đi qua 4999 phần tử trước. Nhưng **chèn vào đầu** thì mọi phần tử phải dịch một bước.

| Thao tác | Tốn công |
| t[i] | ít, không phụ thuộc độ dài |
| t.append(x) | ít |
| t.insert(0, x) | nhiều, dịch cả danh sách |
| x in t | có thể phải xem hết |

## Tìm tuần tự
```py
def tim(t, x):
    for i in range(len(t)):
        if t[i] == x:
            return i
    return -1

print(tim([31, 4, 15, 9], 15))
print(tim([31, 4, 15, 9], 7))
---
2
-1
```

Dòng `return -1` nằm **ngoài** vòng lặp. Lùi nó vào trong thì hàm bỏ cuộc ngay sau phần tử đầu tiên, một lỗi kinh điển.

Vì sao trả về −1 chứ không phải 0? Vì 0 là một vị trí thật.

## Tìm nhị phân
```py
def nhi_phan(t, x):
    trai, phai = 0, len(t) - 1
    while trai <= phai:
        giua = (trai + phai) // 2
        if t[giua] == x:
            return giua
        if t[giua] < x:
            trai = giua + 1
        else:
            phai = giua - 1
    return -1

print(nhi_phan([3, 8, 12, 20, 27, 35, 41, 50], 35))
---
5
```

Lần theo:

| Lượt | trai | phai | giua | t[giua] |
| 1 | 0 | 7 | 3 | 20 |
| 2 | 4 | 7 | 5 | 35 |

Hai lần so sánh, trong khi tuần tự cần 6.

## Ba chỗ hay sai
1. `while trai < phai`: bỏ sót khi chỉ còn một phần tử.
2. `trai = giua`: với hai phần tử cuối, giua mãi bằng trai, chạy vô tận.
3. Dùng cho danh sách chưa sắp xếp: không báo lỗi, chỉ trả lời **sai**.

::: Bao nhiêu lượt là đủ?
? Danh bạ có 50 000 số đã sắp xếp. Tìm nhị phân cần tối đa mấy lượt?
2 mũ 15 là 32 768, chưa đủ.
2 mũ 16 là 65 536, đủ.
= 16 lượt
:::

## Có đáng sắp xếp không?
Sắp xếp tốn công một lần. Nếu tìm 3 lần thì đi tuần tự cho xong. Nếu mỗi giây có trăm người tra cứu, công sắp xếp được trả lại rất nhanh.

## Tìm vị trí đầu tiên trong các số bằng nhau
Danh sách 2, 5, 5, 5, 9. Nhị phân gặp ngay số 5 ở giữa và dừng, nhưng đó không phải số 5 **đầu tiên**. Muốn tìm số đầu tiên, khi gặp x hãy ghi nhớ rồi tiếp tục tìm bên trái.

## Cuộc đua có đồng hồ
Tạo danh sách 100 000 số bằng `list(range(100000))`. Dùng `time.time()` đo thời gian tìm 1000 số bằng hai cách. Ghi kết quả vào bảng với n = 1000, 10 000, 100 000. Cột nào gần như đứng yên? Thử tìm những số **không có** trong danh sách: cách nào bị thiệt nhiều hơn?
