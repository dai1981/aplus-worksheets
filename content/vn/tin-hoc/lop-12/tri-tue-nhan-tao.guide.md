## Dạy mà không cần quy tắc
Hãy thử viết quy tắc nhận ra con mèo: “có tai nhọn, có râu…”. Mèo quay lưng thì sao? Mèo cuộn tròn thì sao? Quy tắc cứ dài ra mãi. Cách khác: cho máy xem mười nghìn tấm ảnh **có ghi nhãn** và để nó tự tìm điểm chung. Đó là học máy, phần quan trọng nhất của AI ngày nay.

!draw 340 130 ; r 10 14 90 34 B ; r 10 62 90 34 O ; r 135 38 80 34 W ; r 250 38 80 34 G ; t 55 36 "dữ liệu" 12 K ; t 55 84 "quy tắc" 12 K ; t 175 60 "chương trình" 11 K ; t 290 60 "đáp án" 12 W ; > 102,30 133,48 K ; > 102,80 133,64 K ; > 217,55 248,55 K ; t 170 120 "Lập trình thông thường: người viết quy tắc" 12 K
!draw 340 130 ; r 10 14 90 34 B ; r 10 62 90 34 G ; r 135 38 80 34 W ; r 250 38 80 34 O ; t 55 36 "dữ liệu" 12 K ; t 55 84 "đáp án" 12 W ; t 175 60 "học máy" 12 K ; t 290 60 "quy tắc" 12 K ; > 102,30 133,48 K ; > 102,80 133,64 K ; > 217,55 248,55 K ; t 170 120 "Học máy: máy tìm ra quy tắc" 12 K

## Bài kiểm tra không được lộ đề
Nếu cho học sinh làm đúng những câu đã chữa, ai cũng 10 điểm. Với mô hình cũng vậy: phải giữ lại một phần dữ liệu nó **chưa từng thấy**.

::: Học vẹt hay hiểu bài?
? Mô hình đúng 99% trên dữ liệu huấn luyện nhưng chỉ 62% trên dữ liệu kiểm tra. Chuyện gì xảy ra?
Trên ảnh cũ thì gần hoàn hảo.
Trên ảnh mới thì kém hẳn.
Nó nhớ từng ảnh thay vì học điểm chung.
= Quá khớp (overfitting)
:::

## Độ chính xác có thể đánh lừa
Một bệnh hiếm: 10 người mắc trong 1000 người. Mô hình lười biếng nói “không ai mắc” đúng 990 trong 1000 lần, tức 99%. Nhưng nó **bỏ sót cả mười** bệnh nhân. Luôn hỏi: sai theo hướng nào, và hướng nào nguy hiểm hơn?

## Thiên lệch đến từ đâu?
| Dữ liệu huấn luyện | Hậu quả |
| giọng nói chủ yếu miền Bắc | nghe kém giọng Quảng Nam |
| ảnh lúa chụp lúc nắng | nhầm khi trời âm u |
| hồ sơ tuyển dụng cũ, ít nữ | chấm thấp ứng viên nữ |

Máy không ghét ai. Nó **lặp lại** điều có trong dữ liệu, với vẻ ngoài khách quan.

## AI tạo sinh nói rất trôi chảy
Mô hình ngôn ngữ đoán từ tiếp theo **nghe hợp lí**, không tra cứu sự thật. Vì thế nó có thể bịa một điều luật, một cuốn sách, kèm số trang. Càng trôi chảy càng dễ tin.

| Giao cho AI | Tự mình giữ |
| gợi ý dàn ý, đặt câu hỏi ôn tập | kiểm tra sự thật |
| giải thích lại một đoạn khó | quyết định cuối cùng |
| sửa lỗi chính tả | trách nhiệm khi sai |

Và đừng dán vào đó thông tin cá nhân của mình hay của người khác.

## AI yếu, AI mạnh
Mọi hệ thống hiện nay đều được làm cho những phạm vi nhất định, dù phạm vi ấy ngày càng rộng. Chương trình thắng nhà vô địch cờ không biết pha trà. Một trí tuệ hiểu và làm được mọi thứ như người vẫn là đề tài tranh luận.

## Huấn luyện mô hình trên giấy
Vẽ 20 chiếc lá thuộc hai loài, đo chiều dài và chiều rộng, chấm lên hệ trục. Giữ lại 5 lá làm dữ liệu kiểm tra. Với mỗi lá kiểm tra, xem **ba điểm gần nhất** thuộc loài nào rồi bỏ phiếu. Tính độ chính xác. Sau đó cố ý chỉ huấn luyện bằng lá non: độ chính xác thay đổi ra sao?
