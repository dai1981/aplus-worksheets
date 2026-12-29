## Cùng một món, hai người nấu
Bà nấu canh chua ngon nhưng chỉ dặn: “cho me vừa đủ”. Người khác làm theo không ra vị ấy. Lời dặn của bà là kinh nghiệm, chưa phải **thuật toán**. Thuật toán là dãy bước rõ ràng, ai làm theo cũng ra cùng kết quả, và phải **kết thúc**.

## Đầu vào, đầu ra
Trước khi nghĩ các bước, hãy điền hai chỗ trống: “Cho biết ____, cần tìm ____”.

| Bài toán | Đầu vào | Đầu ra |
| đổi giờ ra phút | số giờ | số phút |
| tìm bạn cao nhất | danh sách chiều cao | chiều cao lớn nhất |
| kiểm tra số chẵn | một số nguyên | “chẵn” hoặc “lẻ” |

## Bốn hình của sơ đồ khối
!pic vnd-sodokhoi

Hình thoi luôn có **hai** đường ra. Các hình khác chỉ có một. Nếu trong bài của bạn có hình thoi một đường ra, chắc chắn thiếu gì đó.

## Tuần tự, rẽ nhánh, lặp
!chart Bắt_đầu ; /Nhập_số_a ; ?a_>_0 => Nói_dương => Nói_không_dương ; Kết_thúc | Cấu trúc rẽ nhánh: chỉ một trong hai ô được làm.

Số 0 đi về đâu? 0 > 0 là sai, nên máy nói “không dương”. Đúng rồi: số 0 không phải số dương.

## Lần theo từng bước
Thuật toán: đặt *tổng* = 0, i = 1. Lặp khi i ≤ 4: cộng i vào *tổng*, tăng i thêm 1.

| i | tổng sau bước này |
| 1 | 1 |
| 2 | 3 |
| 3 | 6 |
| 4 | 10 |
| 5 | dừng |

i kết thúc ở **5**, không phải 4. Phải tăng đến 5 thì điều kiện mới sai.

::: Đổi chỗ hai bước
? Nếu tăng i trước rồi mới cộng vào tổng thì kết quả là bao nhiêu?
i = 1 tăng thành 2, cộng 2.
Tiếp theo cộng 3, 4 và 5.
2 + 3 + 4 + 5 = 14
= 14, không còn là 10
:::

Cùng các bước nhưng khác thứ tự thì đã là thuật toán khác.

## Tìm số lớn nhất
Hãy nghĩ mình là người giữ chiếc cúp:

1. Trao cúp cho người đầu tiên.
2. Gặp từng người tiếp theo. **Nếu** cao hơn người đang giữ, chuyển cúp.
3. Hết hàng thì người giữ cúp là cao nhất.

Đừng bắt đầu bằng “đặt lớn nhất = 0”. Nếu các số đều âm, như nhiệt độ −3, −7, −1, kết quả 0 sẽ là số không có trong danh sách!

## Thử thuật toán bằng dữ liệu khó chịu
Dữ liệu đẹp thì cái gì cũng chạy. Hãy thử: số 0, số âm, hai số bằng nhau, danh sách chỉ có một phần tử.

## Thuật toán xếp hàng
Ra sân cùng cả tổ. Viết thuật toán để mọi người tự xếp theo **ngày sinh trong năm** mà không ai được nói. Chỉ được dùng ngón tay và ba lệnh bạn viết sẵn. Chạy thử, ghi lại mất bao lâu, sửa một lệnh rồi chạy lại. Vẽ thuật toán tốt nhất thành sơ đồ khối.
