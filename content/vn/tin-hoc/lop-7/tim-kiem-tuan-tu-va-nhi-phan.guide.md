## Tôi nghĩ một số từ 1 đến 100
Bạn đoán, tôi chỉ nói “lớn hơn” hoặc “nhỏ hơn”. Người đoán 1, 2, 3, 4… có thể mất 100 lượt. Người đoán 50 trước thì một nửa số khả năng **biến mất ngay lập tức**. Bạn vừa gặp hai thuật toán tìm kiếm.

## Tuần tự: thật thà mà chắc chắn
!cells 14 3 27* 8 19 noidx | Tìm 27: xem 14, xem 3, xem 27. Ba lần so sánh.

- Danh sách lộn xộn cũng dùng được.
- May mắn thì gặp ngay ô đầu.
- Xui thì đi hết danh sách. Nếu số cần tìm **không có**, luôn phải đi hết.

## Nhị phân: chia đôi rồi chia đôi
Tìm 31 trong bảy số đã sắp xếp:

!cells 5 12 18 24! 31 40 56 | Lần 1: ở giữa là 24. Vì 31 > 24, bỏ cả nửa trái.
!cells 5~ 12~ 18~ 24~ 31 40! 56 | Lần 2: ở giữa phần còn lại là 40. Vì 31 < 40, bỏ bên phải.
!cells 5~ 12~ 18~ 24~ 31* 40~ 56~ | Lần 3: còn 31. Tìm thấy!

Khi còn số phần tử **chẵn** thì không có phần tử chính giữa. Ta quy ước lấy phần tử bên trái và giữ quy ước ấy đến cuối.

## Cần tối đa bao nhiêu lần?
Hãy đếm xem chia đôi mấy lần thì hết.

| Số phần tử | Tuần tự, xấu nhất | Nhị phân, xấu nhất |
| 7 | 7 | 3 |
| 15 | 15 | 4 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

::: Thêm gấp đôi
? Danh bạ 1000 người tăng thành 2000 người. Mỗi cách cần thêm bao nhiêu lần so sánh?
Tuần tự: thêm 1000 lần.
Nhị phân: chia đôi thêm một lần nữa là về 1000 người.
= Tuần tự thêm 1000, nhị phân chỉ thêm 1
:::

## Vì sao phải sắp xếp trước?
Thử tìm 9 trong danh sách 9, 40, 2, 15, 7 bằng nhị phân. Ở giữa là 2. Vì 9 > 2 nên ta bỏ nửa trái, **đúng nơi có số 9**! Phép “bỏ một nửa” chỉ hợp lí khi mọi số bên trái đều nhỏ hơn.

## Chọn cách nào?
| Tình huống | Nên dùng |
| tìm chiếc áo trong giỏ đồ | tuần tự |
| tra một từ trong từ điển giấy | nhị phân |
| danh sách 8 bạn, tìm một lần | tuần tự |
| danh sách 5000 mã sách, tìm cả ngày | sắp xếp một lần rồi nhị phân |

Sắp xếp cũng tốn công. Nếu chỉ tìm một lần thì chẳng đáng.

## Lỗi khi làm tay
- Tính nhầm vị trí giữa sau lần đầu: phải lấy giữa của **phần còn lại**, không phải của cả danh sách.
- Quên loại luôn phần tử vừa so sánh, nên cứ quay lại nó.
- Còn một phần tử mà không kiểm tra, đã vội nói “không có”.

## Thách đấu từ điển
Mỗi đội một quyển từ điển dày như nhau. Trọng tài đọc một từ. Đội A chỉ được lật từng tờ từ đầu, đội B được mở giữa. Đếm số lần mở sách của đội B với năm từ khác nhau. Từ điển có bao nhiêu trang? Số lần đội B mở có vượt quá con số bạn dự đoán bằng cách chia đôi không?
