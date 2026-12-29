## Trọng tài tự động
Câu lạc bộ bóng rổ có 60 bạn đăng kí. Điều kiện: ném trúng từ 7 trên 10 quả. Xét tay từng dòng thì mỏi mắt và dễ sai. Hàm IF là trọng tài không biết mệt: hỏi một câu, có hai câu trả lời soạn sẵn.

=IF(**câu hỏi**, **nếu đúng**, **nếu sai**)

| B (số quả trúng) | =IF(B2>=7,"Vào đội","Tập thêm") |
| 9 | Vào đội |
| 7 | Vào đội |
| 6 | Tập thêm |

## Chữ có nháy, số không nháy
"7" có nháy là **chữ**. So sánh số với chữ cho kết quả lạ mà máy không báo lỗi. Ngược lại, viết Đạt không nháy thì máy tưởng đó là tên hàm và hiện \#NAME?.

## IF trong IF
Ba mức cần hai câu hỏi. Từ 8: “Tốt”, từ 5: “Đạt”, còn lại: “Chưa đạt”.

=IF(A2>=8,"Tốt",IF(A2>=5,"Đạt","Chưa đạt"))

!tree A2_>=_8?(Tốt,A2_>=_5?(Đạt,Chưa_đạt)) yn | Câu hỏi thứ hai chỉ được hỏi khi câu thứ nhất trả lời không.

::: Đổi chỗ hai câu hỏi
? =IF(A2>=5,"Đạt",IF(A2>=8,"Tốt","Chưa đạt")). Bạn được 9 điểm nhận gì?
9 ≥ 5 đúng ngay ở câu đầu.
Máy trả “Đạt” và dừng, không hỏi tiếp.
= “Đạt”: không ai có thể được “Tốt”
:::

Quy tắc: hỏi mức **khó nhất** trước.

## Đếm và cộng có chọn lọc
Sổ chi tiêu (nghìn đồng):

| A: Loại | B: Tiền |
| Ăn | 35 |
| Xe | 14 |
| Ăn | 40 |
| Sách | 60 |
| Ăn | 25 |

- =COUNTIF(A2:A6,"Ăn") cho **3**: có mấy lần?
- =SUMIF(A2:A6,"Ăn",B2:B6) cho **100**: hết bao nhiêu?
- =COUNTIF(B2:B6,">30") cho **3**: mấy khoản trên 30 nghìn?

SUMIF cần **hai khối dài bằng nhau**: khối để xét và khối để cộng. Lệch một hàng, A2:A6 với B3:B7, là tiền ăn bị thay bằng tiền xe.

## Nối điều kiện với một ô
Viết ">30" thì con số bị cứng. Viết ">"&D1 thì ngưỡng nằm ở D1, đổi lúc nào cũng được. Dấu & nối chữ > với giá trị của ô.

## Tính phần trăm đạt
=COUNTIF(B2:B61,">=7")/COUNT(B2:B61), rồi định dạng ô thành phần trăm. Vì sao chia cho COUNT mà không chia thẳng cho 60? Vì có thể ba bạn vắng, và danh sách tuần sau lại khác.

## Kiểm tra trước khi tin
Thử công thức trên **năm dòng** tự tính tay được. Đặt vào đó một giá trị đúng ngay ngưỡng, một ô trống. Công thức đúng với năm dòng khó thì mới kéo xuống sáu mươi dòng.

## Trợ lí của câu lạc bộ
Tạo bảng cho câu lạc bộ của em: tên, lớp, số buổi có mặt, đã nộp quỹ chưa. Viết công thức cho cột “Nhắc nhở”: hiện “Nhắc quỹ” hoặc để trống "". Thêm ba ô tổng kết dùng COUNTIF và SUMIF. Rồi đổi trạng thái của một bạn và đếm xem có bao nhiêu ô tự thay đổi.
