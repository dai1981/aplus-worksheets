## Xe buýt và cầu thang
Leo cầu thang 20 bậc: bạn biết trước số lần nhấc chân. Đợi xe buýt: bạn nhìn ra đường mãi, **đến khi** xe tới. Hai kiểu lặp trong chương trình cũng khác nhau đúng như thế.

## Ba phần của mọi vòng lặp
1. **Khởi đầu**: biến bắt đầu từ mấy?
2. **Điều kiện dừng**: khi nào thôi?
3. **Thay đổi**: mỗi vòng, biến nhúc nhích thế nào?

Thiếu phần 3 thì điều kiện không bao giờ đổi, chương trình chạy mãi.

```blocks
đặt số thành 80
đặt đếm thành 0
lặp lại cho đến khi số < 5
  đặt số thành số ÷ 2
  thay đổi đếm một lượng 1
nói đếm
```

| đếm | số |
| 0 | 80 |
| 1 | 40 |
| 2 | 20 |
| 3 | 10 |
| 4 | 5 |
| 5 | 2,5 |

Tại 5, số vẫn chưa nhỏ hơn 5 nên còn chạy thêm một vòng. Đáp án là 5, không phải 4.

## Cộng dồn và đếm
Cộng dồn: *tổng* bắt đầu từ **0**. Nhân dồn: *tích* bắt đầu từ **1**, vì bắt đầu từ 0 thì nhân bao nhiêu cũng bằng 0.

::: Heo đất
? Tuần đầu bỏ heo 5000 đồng, mỗi tuần sau bỏ nhiều hơn tuần trước 1000 đồng. Sau 4 tuần có bao nhiêu?
Các tuần: 5000, 6000, 7000, 8000.
5000 + 6000 + 7000 + 8000 = 26 000
= 26 000 đồng
:::

Trong chương trình cần **hai** biến: *tiền tuần này* (tăng 1000) và *trong heo* (cộng dồn). Dùng một biến là sai.

## Lồng nhau: vẽ bằng ngôi sao
```blocks
đặt hàng thành 1
lặp lại 4 lần
  lặp lại (hàng) lần
    đóng dấu ngôi sao
    di chuyển 20 bước
  thay đổi hàng một lượng 1
  xuống dòng mới
| Vòng trong lặp số lần khác nhau: 1, 2, 3, 4 ngôi sao.
```

Số ngôi sao: 1 + 2 + 3 + 4 = 10. Công thức “ngoài nhân trong” chỉ dùng được khi vòng trong **không đổi**.

## Cái bẫy của số lẻ
Bắt đầu 0, mỗi lần thêm 0,1, dừng khi bằng đúng 1? Máy lưu 0,1 không chính xác tuyệt đối, có thể ra 0,9999999 rồi nhảy qua 1. Hãy dùng ≥ thay cho =.

## Gỡ lỗi như bác sĩ
| Triệu chứng | Nghi ngờ đầu tiên |
| chạy không dừng | biến trong điều kiện không đổi |
| thừa hoặc thiếu một lần | < hay ≤, bắt đầu 0 hay 1 |
| điểm luôn nhỏ | đặt về 0 nằm trong vòng lặp |
| không chạy lần nào | điều kiện dừng đúng ngay từ đầu |

Bác sĩ không kê mười loại thuốc cùng lúc. Bạn cũng vậy: **sửa một chỗ, chạy lại, rồi mới sửa chỗ khác**.

Khối **nói** đặt trong vòng lặp là chiếc ống nghe: nó cho bạn biết giá trị của biến ở mỗi vòng. Nhớ gỡ ra khi xong.

## Bệnh viện chương trình
Mỗi nhóm viết một chương trình chạy đúng, rồi cố ý “làm bệnh” bằng **một** thay đổi nhỏ. Đổi máy cho nhau. Nhóm bác sĩ có mười phút, phải viết phiếu khám gồm triệu chứng, chẩn đoán, dòng sửa. Bệnh khó tìm nhất được trưng bày trên bảng của lớp.
