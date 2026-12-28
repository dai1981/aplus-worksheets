## Tích bằng 0 thì sao?
Hai người bắt tay qua một cánh cửa đang đóng: ít nhất một bên phải là số 0. A · B = 0 **khi và chỉ khi** A = 0 hoặc B = 0. Chỉ số 0 có đặc quyền này. A · B = 6 thì không suy ra được A = 6 hay B = 6.
(x − 2)(x + 5) = 0: x = 2 hoặc x = −5. Chú ý nghiệm của x + 5 = 0 là **−5**, nhiều bạn chép lại số 5.
## Đưa về dạng tích
1. Chuyển **tất cả** sang vế trái, vế phải là 0.
2. Phân tích thành nhân tử.
3. Cho từng nhân tử bằng 0.
::: Vế phải chưa bằng 0
? (x − 1)(x + 2) = 4
Khai triển: x^2 + x − 2 − 4 = 0, x^2 + x − 6 = 0.
Tách: (x + 3)(x − 2) = 0.
= x = −3 hoặc x = 2
:::
Viết x − 1 = 4 hoặc x + 2 = 4 là sai ngay từ đầu.
## Đừng chia cho thứ có thể bằng 0
x^2 = 3x. Chia cho x được x = 3, mất nghiệm x = 0. Cũng vậy với (x + 1)(2x − 3) = (x + 1)(x + 4): chuyển vế, đặt x + 1 chung: (x + 1)(x − 7) = 0, hai nghiệm −1 và 7.
## Ẩn ở mẫu: bốn chặng
!flow Tìm_ĐKXĐ ; Quy_đồng,_khử_mẫu ; Giải ; Đối_chiếu_ĐKXĐ | Chặng đầu và chặng cuối là một cặp, thiếu một thì mất cả hai.
::: Có nghiệm phải loại
? {x//x − 2} − {4//x^2 − 2x} = {2//x}
ĐKXĐ: x ≠ 0; x ≠ 2. Mẫu chung x(x − 2).
x^2 − 4 = 2(x − 2), (x − 2)(x + 2) − 2(x − 2) = 0.
(x − 2) · x = 0, x = 2 hoặc x = 0. Cả hai vi phạm ĐKXĐ.
= Phương trình vô nghiệm
:::
Vì sao xuất hiện nghiệm “giả”? Vì nhân hai vế với x(x − 2), mà tại x = 2 đó là nhân với 0. Nhân với 0 thì điều gì cũng thành đúng.
## Phân biệt hai công việc
| | Cộng phân thức | Giải phương trình |
| có dấu bằng? | không | có |
| mẫu | giữ lại | được khử |
| kết quả | một phân thức | tập nghiệm |
Khử mẫu khi đang rút gọn biểu thức là một trong những lỗi mất nhiều điểm nhất.
## Bài toán có thật
::: Chia tiền thuê xe
? Một nhóm thuê xe 1,2 triệu đồng, chia đều. Hai bạn bận nên mỗi bạn còn lại góp thêm 100 nghìn. Lúc đầu có mấy bạn?
{1200//x − 2} − {1200//x} = 100, với x > 2.
12x − 12(x − 2) = x(x − 2), x^2 − 2x − 24 = 0.
(x − 6)(x + 4) = 0, loại −4.
= 6 bạn
:::
Kiểm tra: 6 bạn mỗi bạn 200, 4 bạn mỗi bạn 300. Đúng.
## Bẫy cho bạn cùng bàn
Viết một phương trình chứa ẩn ở mẫu mà khi giải ra đúng một nghiệm nhưng phải loại. Gợi ý: bắt đầu từ x = 3 và cho mẫu là x − 3. Trao đổi, xem ai quên đối chiếu điều kiện.
