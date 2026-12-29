## Công thức biết đi
Bạn viết =A2+B2 ở C2 rồi kéo xuống. Bảng tính không chép dòng chữ ấy. Nó hiểu là: “cộng **hai ô bên trái tôi**”. Ở C5, hai ô bên trái là A5 và B5.

Phần lớn lúc ta thích như vậy. Nhưng có một ô không được phép đi theo.

## Chuyến du lịch và tỉ giá
Cột A: giá vé bằng đô la. Ô F1: một đô la đổi được bao nhiêu đồng. Ở B2 bạn viết =A2*F1. Kéo xuống B3 thành =A3*F2. Nhưng F2 **trống**! Kết quả là 0.

Dấu $ đóng đinh ô ấy lại: =A2*$F$1.

| Viết | Kéo xuống 1 hàng | Kéo phải 1 cột |
| A2 | A3 | B2 |
| $F$1 | $F$1 | $F$1 |
| $A2 | $A3 | $A2 |
| A$1 | A$1 | B$1 |

Cách đọc: dấu $ đứng **trước cái gì thì khoá cái đó**. Trước chữ là khoá cột, trước số là khoá hàng.

::: Bảng cửu chương một công thức
? Hàng 1 có các số 1 đến 9 (từ B1), cột A có các số 1 đến 9 (từ A2). Công thức nào ở B2 kéo được ra cả bảng?
Số thứ nhất luôn ở cột A: khoá cột, viết $A2.
Số thứ hai luôn ở hàng 1: khoá hàng, viết B$1.
= =$A2*B$1
:::

## Sắp xếp mà không xé nát dữ liệu
Lỗi đáng sợ nhất: chỉ bôi đen **cột điểm** rồi sắp xếp. Điểm đổi chỗ, tên đứng yên. Bạn Lan bỗng có điểm của bạn Hùng. Hãy chọn **cả bảng** trước, hoặc bấm vào một ô trong bảng để phần mềm tự nhận ra.

Có hai bạn cùng điểm? Thêm tiêu chí thứ hai, chẳng hạn theo tên.

## Lọc là giấu, không phải xoá
Lọc “lớp 8A” thì các hàng khác biến khỏi màn hình nhưng vẫn còn. Bỏ lọc là chúng trở lại. Để ý: hàm SUM thông thường vẫn cộng **cả hàng đang bị giấu**.

## Chọn biểu đồ theo câu hỏi
| Câu hỏi | Biểu đồ |
| ai nhiều hơn ai? | cột |
| thay đổi thế nào theo thời gian? | đường |
| mỗi phần chiếm bao nhiêu của tổng? | tròn |

!graph 10 40 8A:32 8B:25 8C:38 | Số cây ba lớp trồng được. Nhìn cột là so sánh được ngay.

Biểu đồ tròn có mười hai miếng thì không ai đọc nổi. Quá sáu phần, hãy gộp các phần nhỏ thành “khác”.

## Biểu đồ biết nói dối
!draw 340 150 ; - 30,20 30,120 150,120 K 2 ; r 50 90 30 30 B ; r 100 30 30 90 O ; t 65 82 "98" 12 K ; t 115 22 "100" 12 K ; t 90 140 "trục từ 97" 12 K ; - 200,20 200,120 320,120 K 2 ; r 220 32 30 88 B ; r 270 30 30 90 O ; t 235 26 "98" 12 K ; t 285 22 "100" 12 K ; t 260 140 "trục từ 0" 12 K | Cùng hai con số 98 và 100. Bên trái trông như gấp ba!

Trước khi tin một biểu đồ cột, hãy nhìn trục đứng bắt đầu từ đâu.

## Nhà báo dữ liệu
Hỏi ít nhất 15 người trong trường: đi học bằng gì, mất bao nhiêu phút. Nhập vào bảng. Sắp xếp theo thời gian, lọc riêng người đi xe đạp, tính trung bình từng nhóm. Chọn **một** biểu đồ và viết tiêu đề là một câu kết luận, ví dụ “Đi bộ không hề chậm hơn xe buýt”. Tiêu đề kiểu “Biểu đồ 1” thì không tính.
