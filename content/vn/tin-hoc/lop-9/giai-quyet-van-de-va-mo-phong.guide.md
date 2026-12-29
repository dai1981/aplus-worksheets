## Đốt trường để tập thoát hiểm?
Muốn biết 800 học sinh rời toà nhà mất bao lâu, không ai đi đốt trường. Người ta cho 800 chấm tròn chạy trên màn hình, khoá thử một cầu thang và xem chỗ nào tắc. Đó là **mô phỏng**: dùng khi việc thật quá nguy hiểm, quá đắt, quá chậm hoặc quá nhanh.

## Mô hình là bản đồ, không phải vùng đất
Bản đồ xe buýt không vẽ cây cối. Nó vẫn tốt, vì ta chỉ cần biết trạm. Làm mô hình là quyết định **bỏ đi cái gì**.

| Mô phỏng căng tin | Giữ | Bỏ |
| | số người đến mỗi phút | màu áo |
| | thời gian phục vụ | tên món |
| | số quầy | chuyện mọi người nói |

Bỏ nhầm thứ quan trọng thì kết quả sai. Quên rằng mọi người ùa đến **cùng lúc** ngay khi trống đánh, và mô hình báo “không bao giờ phải xếp hàng”.

## Các bước giải quyết vấn đề
!flow mountain=Hiểu_vấn_đề ; brick=Lập_mô_hình ; wind=Chạy_thử ; owl=So_thực_tế | Lệch với thực tế thì quay lại sửa mô hình.

Hiểu vấn đề nghĩa là viết được đầu vào, đầu ra và **ràng buộc**: chỉ có hai quầy, chỉ 20 phút giải lao.

## Chạy bằng tay một mô phỏng
Căng tin: ban đầu 10 người. Mỗi phút thêm 6, phục vụ được 4 người mỗi quầy.

| Phút | 1 quầy | 2 quầy |
| 0 | 10 | 10 |
| 1 | 12 | 8 |
| 2 | 14 | 6 |
| 3 | 16 | 4 |

Một quầy: hàng **dài mãi**. Hai quầy: hàng cạn dần. Điều quyết định không phải là hàng ban đầu dài bao nhiêu, mà là **vào nhiều hơn hay ra nhiều hơn**.

::: Bao giờ hết hàng?
? Với hai quầy, sau mấy phút không còn ai đợi?
Mỗi phút giảm 8 − 6 = 2 người.
10 : 2 = 5
= 5 phút
:::

## Tăng gấp đôi rồi sao nữa?
100 con cá, mỗi năm gấp đôi: 200, 400, 800. Sau 10 năm là 102 400 con trong một cái ao! Mô hình “gấp đôi” đúng lúc đầu, rồi thức ăn cạn. Mọi quy luật đều có **phạm vi**, và người dùng mô hình phải nói rõ phạm vi ấy.

## Thêm một chút ngẫu nhiên
Người thật không đến đều đặn 6 người mỗi phút. Có phút 2 người, phút 11 người. Vì vậy hãy cho máy chọn ngẫu nhiên, và **chạy nhiều lần**. Một lần chạy là một câu chuyện, một trăm lần chạy mới là bằng chứng.

## Mô phỏng nói gì, không nói gì?
Nó trả lời: “**Nếu** mọi thứ như em giả định **thì** điều này xảy ra”. Chữ *nếu* ấy hay bị quên khi kể lại. Báo cáo tốt luôn ghi kèm các giả định.

## Lửa rừng trên giấy ô li
Vẽ bảng 10 × 10. Tô ngẫu nhiên khoảng một nửa số ô làm “cây”. Châm lửa ở cột trái: mỗi lượt, cây sát cạnh cây đang cháy sẽ cháy theo. Lửa có sang được cột phải không? Làm lại với 40 cây, rồi 70 cây. Ghi kết quả của cả lớp vào bảng chung. Em sẽ thấy có một mật độ mà mọi thứ **đột ngột** thay đổi.
