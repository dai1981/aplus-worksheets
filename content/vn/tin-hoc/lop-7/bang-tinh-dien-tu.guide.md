## Quỹ lớp và tờ giấy tẩy xoá
Thủ quỹ Hạnh ghi quỹ lớp ra giấy. Một bạn đóng bổ sung, Hạnh phải tính lại từ đầu. Hôm sau lại một bạn nữa. Với bảng tính, Hạnh sửa **một ô**, mọi phép cộng tự thay đổi theo.

Bí quyết: ô kết quả không chứa con số, mà chứa **công thức**.

!pic vnd-bangtinh

## Địa chỉ ô: chữ trước, số sau
Giống chỗ ngồi trong rạp: dãy B, ghế 4. Khối ô viết bằng dấu hai chấm: **B2:B6** là từ B2 **đến** B6, gồm 5 ô chứ không phải 4.

::: Đếm ô trong khối
? Khối C3:C12 có bao nhiêu ô?
Lấy 12 − 3 = 9 là khoảng cách.
Cả hai đầu đều được tính nên thêm 1.
= 10 ô
:::

Khối nhiều cột: A2:C4 có 3 hàng, 3 cột, vậy 9 ô.

## Kí hiệu phép tính
| Toán | Bảng tính |
| 6 × 7 | =6*7 |
| 20 : 4 | =20/4 |
| 5 mũ 2 | =5^2 |
| 2,5 | tuỳ cài đặt máy: 2,5 hoặc 2.5 |

Quên dấu = thì máy coi đó là chữ và hiện y nguyên. Đó là cách nhanh nhất để nhận ra lỗi này.

## Bốn hàm làm được nhiều việc
Quỹ lớp tuần này (nghìn đồng), ở B2 đến B6: 20, 15, 30, 20, 25.

| Công thức | Trả lời câu hỏi | Kết quả |
| =SUM(B2:B6) | cả tuần thu bao nhiêu? | 110 |
| =AVERAGE(B2:B6) | trung bình mỗi ngày? | 22 |
| =MAX(B2:B6) | ngày nhiều nhất? | 30 |
| =MIN(B2:B6) | ngày ít nhất? | 15 |

## Ô trống khác ô có số 0
Ngày thứ bảy không thu tiền. Để trống thì AVERAGE **bỏ qua** nó. Gõ số 0 thì AVERAGE **tính** nó và trung bình tụt xuống. Trước khi gõ 0, hãy hỏi: “Hôm đó thu được 0 đồng, hay hôm đó không thu?”.

## Chép công thức
Ở D2 viết =B2*C2 (giá nhân số lượng). Kéo góc dưới bên phải của ô xuống, D3 tự thành =B3*C3. Đó là lí do nên viết **địa chỉ ô**, đừng gõ thẳng con số vào công thức.

## Khi ô kêu cứu
| Hiện ra | Nghĩa là |
| \#\#\#\# | cột quá hẹp, kéo rộng ra |
| \#DIV/0! | chia cho 0 hoặc ô trống |
| \#NAME? | gõ sai tên hàm |
| \#VALUE! | tính toán với ô chứa chữ |

## Sổ chi tiêu của một chuyến đi
Lập bảng cho chuyến tham quan của nhóm: cột tên khoản, cột đơn giá, cột số lượng, cột thành tiền (công thức). Cuối bảng có tổng và số tiền **mỗi người**. Đổi số người từ 6 thành 7: ô nào thay đổi, ô nào đứng yên? Nếu có ô đáng lẽ phải đổi mà đứng yên, bạn đã gõ tay một con số ở đâu đó.
