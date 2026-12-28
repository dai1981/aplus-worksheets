## Hoặc thì cộng, và thì nhân
Từ nhà ra trường có 3 tuyến xe buýt **hoặc** 2 đường đi bộ: 3 + 2 = 5 cách. Đi học rồi **và** về nhà, mỗi lượt 5 cách: 5 · 5 = 25.
!pic vn_cay | Món ăn và đồ uống: mỗi món đi với mọi đồ uống, nhân số nhánh.
Tự hỏi: xong một bước là xong việc (cộng), hay còn phải làm bước tiếp (nhân)?
## Lập số: bắt đầu từ ô khó
::: Số chẵn có ba chữ số khác nhau
? Lập từ 0; 1; 2; 3; 4; 5.
Tận cùng 0: hai ô đầu 5 · 4 = 20.
Tận cùng 2 hoặc 4: 2 cách; ô trăm khác 0 và khác số cuối: 4 cách; ô chục: 4 cách. 2 · 4 · 4 = 32.
= 20 + 32 = 52 số
:::
Ô có điều kiện (chữ số đầu khác 0, chữ số cuối chẵn) làm **trước**. Chữ số 0 gây rắc rối cho cả hai ô nên phải chia trường hợp.
## Có thứ tự hay không?
| | Chọn hết | Chọn một phần |
| có thứ tự | P_n = n! | A_n^k |
| không thứ tự | 1 | C_n^k |
Phép thử: **đổi chỗ** hai phần tử đã chọn. Ra kết quả mới (lớp trưởng, lớp phó) thì là chỉnh hợp. Vẫn như cũ (hai bạn trực nhật) thì là tổ hợp.
A_10^3 = 10 · 9 · 8 = 720. C_10^3 = 720 : 6 = 120. Mỗi nhóm 3 bạn bị đếm 3! = 6 lần trong A_10^3, nên chia 6.
## Các con số nên nhớ
0! = 1, 4! = 24, 5! = 120, 6! = 720. C_n^k = C_n^(n−k): chọn 8 trong 10 bạn đi cũng như chọn 2 bạn ở nhà, C_10^8 = 45.
## Ít nhất, đứng cạnh nhau, xen kẽ
- **Ít nhất một nữ**: tất cả trừ toàn nam. 5 nam 4 nữ chọn 3: C_9^3 − C_5^3 = 84 − 10 = 74.
- **Đứng cạnh nhau**: buộc lại thành một khối. 6 người, A và B cạnh nhau: 5! · 2! = 240. Quên 2! là quên A và B đổi chỗ trong khối.
- **Không cạnh nhau**: 720 − 240 = 480.
::: Đếm trùng
? Chọn 3 bạn có ít nhất một nữ. Một bạn làm: chọn 1 nữ (4 cách), rồi chọn 2 bạn trong 8 bạn còn lại (28 cách), được 112. Sai ở đâu?
Nhóm có hai nữ Lan, Hoa bị đếm hai lần: khi chọn Lan trước, và khi chọn Hoa trước.
= Phải là 74, không phải 112
:::
Khi kết quả lớn hơn tổng số C_9^3 = 84 thì chắc chắn đã đếm trùng.
## Đường đi trên lưới
Từ góc dưới trái đến góc trên phải lưới 4 × 3, chỉ sang phải hoặc lên: 7 bước, chọn 3 bước lên: C_7^3 = 35.
## Mật khẩu của em mạnh cỡ nào?
Tính số mật khẩu 6 chữ số; 6 chữ cái thường; 8 kí tự gồm chữ thường và số. Nếu máy thử một triệu mật khẩu mỗi giây thì hết bao lâu cho từng loại? Đừng viết mật khẩu thật ra giấy. Thêm một kí tự hay thêm một **loại** kí tự thì lợi hơn?
