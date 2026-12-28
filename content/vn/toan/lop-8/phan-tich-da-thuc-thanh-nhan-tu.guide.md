## Tháo rời để thấy bên trong
Nhân đa thức là lắp ráp: 3x(2x − 3) thành 6x^2 − 9x. **Phân tích thành nhân tử** là tháo ngược lại. Để làm gì? Vì một tích bằng 0 thì có thừa số bằng 0, và vì phân thức chỉ rút gọn được khi đã ở dạng tích.
## Sơ đồ ra quyết định
!flow Có_nhân_tử_chung? ; Có_hằng_đẳng_thức? ; Nhóm_hạng_tử ; Còn_tháo_được? | Làm theo thứ tự này, đến khi không tháo được nữa.
**Bước 1 luôn là nhân tử chung.** 2x^2 − 18 trông không giống gì, nhưng 2(x^2 − 9) = 2(x − 3)(x + 3).
## Nhân tử chung lấy bao nhiêu?
Số: ƯCLN của các hệ số. Chữ: biến có mặt ở mọi hạng tử, số mũ **nhỏ nhất**.
| Đa thức | Nhân tử chung | Kết quả |
| 6x^2 − 9x | 3x | 3x(2x − 3) |
| 4x^3y − 8x^2y^2 | 4x^2y | 4x^2y(x − 2y) |
| 5x + 5 | 5 | 5(x + 1) |
| x(y − 2) − 3(y − 2) | y − 2 | (y − 2)(x − 3) |
Dòng ba: 5 : 5 = 1, đừng bỏ mất số 1. Dòng bốn: nhân tử chung là cả một cái ngoặc.
Khi gặp (y − 2) và (2 − y), đổi dấu: 2 − y = −(y − 2).
## Đếm hạng tử để đoán hằng đẳng thức
- Hai hạng tử, dấu trừ, đều là bình phương: A^2 − B^2.
- Hai hạng tử, đều là lập phương: A^3 ± B^3.
- Ba hạng tử, hai đầu là bình phương: kiểm tra số giữa có bằng 2AB không.
- Bốn hạng tử: nhóm hoặc lập phương.
x^2 + 16 thì dừng lại. Không tách được bằng số thực.
## Nhóm hạng tử
::: Bốn hạng tử
? x^2 − xy + 3x − 3y
(x^2 − xy) + (3x − 3y) = x(x − y) + 3(x − y).
Hai nhóm cùng có x − y.
= (x − y)(x + 3)
:::
Nhóm xong mà không xuất hiện ngoặc chung thì đổi cách nhóm. Nhóm có dấu trừ đằng trước phải đổi dấu bên trong.
x^2 + 2x + 1 − y^2 nhóm **ba** hạng tử đầu: (x + 1)^2 − y^2 = (x + 1 − y)(x + 1 + y).
## Tách hạng tử giữa
x^2 + 5x + 6: tìm hai số có tổng 5, tích 6, là 2 và 3. Viết x^2 + 2x + 3x + 6 = x(x + 2) + 3(x + 2) = (x + 2)(x + 3).
## Dùng ngay: giải phương trình
x^2 = 4x. Đừng chia hai vế cho x, sẽ mất nghiệm 0. Chuyển về x(x − 4) = 0, vậy x = 0 hoặc x = 4.
## Kiểm tra
Nhân ngược lại, hoặc thay x = 1. Câu hỏi cuối: trong ngoặc còn nhân tử chung không? 3(2x^2 − 3x) là tháo dở dang.
## Xưởng tháo lắp
Người thứ nhất chọn hai hoặc ba nhân tử đơn giản, nhân ra và đưa kết quả. Người thứ hai tháo ngược và phải nói **tên** từng cách đã dùng. Mỗi vòng thêm một nhân tử. Đa thức nào tháo lâu nhất?
