## Cốc nước và phép đổi chỗ
Cốc A đựng nước cam, cốc B đựng sữa. Muốn đổi cho nhau, bạn cần **cốc thứ ba**. Trong lập trình cũng vậy.

```blocks
đặt tạm thành a
đặt a thành b
đặt b thành tạm
| Cần một biến “tạm” để giữ giá trị cũ.
```

Bỏ dòng đầu, chỉ viết hai dòng “đặt a thành b, đặt b thành a”, thì cả hai đều chứa giá trị của b. Giá trị cũ của a đã bị ghi đè mất.

## Hai loại dữ liệu hay lẫn
“12” là chữ hay là số? Với phép **cộng**, 12 + 5 cho 17. Với khối **kết hợp**, “12” và “5” cho “125”. Khi kết quả dài bất thường, hãy nhìn xem bạn đang cộng hay đang nối.

## Biểu thức: thứ tự như trong Toán
| Biểu thức | Kết quả |
| 10 − 2 × 3 | 4 |
| (10 − 2) × 3 | 24 |
| 17 chia lấy dư 5 | 2 |

Trong Scratch, khối nằm **bên trong** được tính trước. Muốn (10 − 2) × 3, hãy thả khối trừ vào trong khối nhân.

Phép chia lấy dư rất đa năng: dư 0 khi chia cho 2 là số chẵn; chia cho 10 cho chữ số cuối cùng.

## Rẽ nhánh nhiều tầng
Xếp loại: từ 8 trở lên là “Tốt”, từ 6,5 là “Khá”, từ 5 là “Đạt”, còn lại “Cần cố gắng”.

```blocks
nếu điểm ≥ 8 thì
  nói “Tốt”
nếu không thì
  nếu điểm ≥ 6.5 thì
    nói “Khá”
  nếu không thì
    nếu điểm ≥ 5 thì
      nói “Đạt”
    nếu không thì
      nói “Cần cố gắng”
```

Ở tầng thứ hai không cần viết “điểm < 8 và điểm ≥ 6.5”. Đã xuống đến đây nghĩa là điểm **chắc chắn** dưới 8.

::: Bốn khối “nếu” rời nhau
? Một bạn dùng ba khối “nếu” riêng: ≥ 5 nói “Đạt”, ≥ 6.5 nói “Khá”, ≥ 8 nói “Tốt”. Với 9 điểm, máy nói gì?
9 ≥ 5 đúng, nói “Đạt”.
9 ≥ 6,5 đúng, nói “Khá”.
9 ≥ 8 đúng, nói “Tốt”.
= Nói cả ba câu, vì mỗi khối được xét riêng
:::

## Và, hoặc, không phải
Khách được vào khu trượt nước nếu cao **từ 120 cm** và **không** mang giày.

| Cao | Mang giày | Được vào? |
| 135 | không | được |
| 135 | có | không |
| 110 | không | không |

Phủ định dễ sai: “không phải (cao ≥ 120)” là **cao < 120**, chứ không phải cao ≤ 120.

## Thử ở ranh giới
Mỗi ngưỡng cần ba lần thử: 7,9 – 8 – 8,1. Lỗi “lớn hơn” thay vì “lớn hơn hoặc bằng” chỉ lộ ra ở đúng số 8.

## Đặt tên biến
*x*, *a1*, *biến của tôi* khiến bạn quên ngay ngày mai. *số mạng*, *điểm cao nhất* thì tự kể chuyện. Biến có hai loại: dùng cho **mọi nhân vật** hoặc **chỉ nhân vật này**. Mỗi con cá trong bể có tốc độ riêng, vậy tốc độ thuộc loại thứ hai.

## Máy bán vé xe buýt
Viết chương trình hỏi tuổi và có phải học sinh không. Dưới 6 tuổi: miễn phí. Học sinh: nửa giá. Từ 60 tuổi: miễn phí. Còn lại: nguyên giá 7000 đồng. Lập bảng gồm sáu khách thử, trong đó có người **đúng 6 tuổi** và **đúng 60 tuổi**. Ghi kết quả mong đợi **trước** khi chạy, rồi mới bấm lá cờ.
