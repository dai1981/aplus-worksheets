## Ba cách xếp hàng của lớp 7
Cô bảo cả lớp xếp hàng từ thấp đến cao. Ba tổ làm ba kiểu.

- Tổ 1: hai bạn cạnh nhau so vai, ai cao hơn đứng ra sau. Cứ thế đi dọc hàng. Đó là **nổi bọt**.
- Tổ 2: tìm bạn thấp nhất, mời lên đầu. Rồi tìm bạn thấp nhất trong số còn lại. Đó là **chọn**.
- Tổ 3: từng bạn một bước vào hàng, chen vào đúng chỗ của mình. Đó là **chèn**.

Kết quả giống nhau. Con đường khác nhau.

## Nổi bọt từng lượt
Bắt đầu: 6, 2, 9, 4.

!cells Lượt_1: 2 6 4 9* noidx | 6 và 2 đổi chỗ; 6 và 9 giữ nguyên; 9 và 4 đổi chỗ. Số 9 đã về đúng chỗ.
!cells Lượt_2: 2 4 6* 9* noidx | 2 và 6 giữ nguyên; 6 và 4 đổi chỗ.
!cells Lượt_3: 2* 4* 6* 9* noidx | Không đổi chỗ lần nào: đã xong.

Sau mỗi lượt, **số lớn nhất của phần chưa xong nổi về cuối**. Vì vậy lượt sau ngắn hơn lượt trước một bước.

::: Đếm số lần so sánh
? Sắp xếp nổi bọt 5 số, làm đủ các lượt. Có bao nhiêu lần so sánh?
Lượt 1: 4 lần, lượt 2: 3 lần, lượt 3: 2 lần, lượt 4: 1 lần.
4 + 3 + 2 + 1 = 10
= 10 lần
:::

## Chọn: ít đổi chỗ nhất
Với 6, 2, 9, 4: số nhỏ nhất là 2, đổi với 6 được 2, 6, 9, 4. Trong 6, 9, 4 số nhỏ nhất là 4, đổi với 6 được 2, 4, 9, 6. Cuối cùng 6 đổi với 9: 2, 4, 6, 9.

Mỗi vòng **nhiều nhất một lần** đổi chỗ. Nếu “đổi chỗ” là việc nặng nhọc, như khiêng các thùng hàng, thì cách này có lợi.

## Chèn: như cầm bài
Bạn đang cầm 3, 7, 10 trên tay và rút thêm lá 5. Bạn trượt lá 5 từ phải sang: qua 10, qua 7, gặp 3 thì dừng.

!cells 3* 7 10 5! noidx | Trước khi chèn.
!cells 3 5* 7 10 noidx | Sau khi chèn: 7 và 10 lùi một ô.

Danh sách gần như đã đúng thứ tự thì cách chèn nhanh nhất, vì hầu như chẳng phải trượt.

## So sánh ba cách
| | Nổi bọt | Chọn | Chèn |
| Động tác | so hai số cạnh nhau | tìm nhỏ nhất | trượt vào chỗ |
| Chắc chắn đúng trước | phần cuối | phần đầu | chưa chắc |
| Dãy gần đúng sẵn | nhanh | không nhanh hơn | rất nhanh |

Với cách chèn, phần bên trái đã đúng **thứ tự với nhau**, nhưng chưa chắc đúng chỗ cuối cùng: số nhỏ hơn có thể đến sau.

## Bẫy khi viết dãy trung gian
- Dừng sau một lượt vì “trông gần đúng rồi”.
- Đổi chỗ nhưng chép thiếu một số. Hãy đếm lại xem đủ phần tử chưa.
- Nhầm “sau một lần đổi chỗ” với “sau một lượt”.

Có hai số **bằng nhau** thì không cần đổi. Đổi cũng chẳng sai, chỉ phí công.

## Vì sao phải học nhiều cách?
Máy tính sắp xếp cả triệu số bằng những thuật toán nhanh hơn nhiều. Nhưng ý tưởng “chia để trị” của chúng dễ hiểu hơn khi bạn đã đếm thử công sức của ba cách này. Gấp đôi số phần tử thì số lần so sánh của nổi bọt tăng khoảng **bốn lần**.

## Vũ hội tám lá bài
Lấy tám lá bài, xáo trộn. Sắp xếp ba lần bằng ba cách, bắt đầu từ **cùng một** thứ tự (chụp ảnh lại để nhớ). Một bạn đếm số lần so sánh, một bạn đếm số lần đổi chỗ. Vẽ hai cột cho mỗi cách. Sau đó thử với tám lá đã gần đúng thứ tự: cách nào cải thiện nhiều nhất?
