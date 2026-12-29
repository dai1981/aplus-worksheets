## Đếm bằng ngón tay đến 1023
Mười ngón tay đếm được mấy? Nếu giơ dần từng ngón: 10. Nếu mỗi ngón là một bit, gập là 0, giơ là 1: từ 0 đến **1023**. Mỗi ngón thêm vào làm số cách đếm tăng gấp đôi.

## Đọc nhị phân
!bits 01001101 | 77 viết trong một byte.

Bắt đầu từ **bên phải**: 1, 2, 4, 8, 16… Chỗ nào có 1 thì cộng. Bit cuối cho biết ngay chẵn hay lẻ.

## Viết sang nhị phân: hai cách
Cách 1, chia lấy dư: chia 2 liên tiếp, đọc số dư **từ dưới lên**.

| 45 chia 2 | Thương | Dư |
| 45 | 22 | 1 |
| 22 | 11 | 0 |
| 11 | 5 | 1 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

Đọc ngược: 101101.

Cách 2, trả tiền: có các tờ 32, 16, 8, 4, 2, 1, mỗi loại một tờ. Trả 45: lấy 32 (còn 13), bỏ 16, lấy 8 (còn 5), lấy 4 (còn 1), bỏ 2, lấy 1. Cùng kết quả: 101101.

## Hệ mười sáu: viết tắt của nhị phân
Gộp **bốn bit một** từ phải sang. Mỗi nhóm là một chữ số từ 0 đến F.

::: Màu trên trang web
? Đổi 1111 1010 sang hệ 16.
1111 là 15, viết F.
1010 là 10, viết A.
= FA
:::

Mã màu \#FA8000 gồm ba byte: đỏ FA, lục 80, lam 00. Một màu cam.

## Chữ và ảnh cũng là số
Chữ **A** có mã 65, **B** là 66. Tiếng Việt có “ế”, “ợ” nên cần bảng mã lớn hơn: **Unicode**. Trong UTF-8, “a” chiếm 1 byte còn “ế” chiếm 3 byte. Tin nhắn có dấu vì thế nặng hơn tin nhắn không dấu.

Ảnh 800 × 600, mỗi điểm 3 byte: 800 × 600 × 3 = 1 440 000 byte, khoảng 1,4 MB khi chưa nén.

## Phép toán lôgic
| A | B | A AND B | A OR B | A XOR B |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

- AND: thầy hiệu trưởng khó tính, cả hai chữ kí mới duyệt.
- OR: chỉ cần một chữ kí.
- XOR: **đúng một** chữ kí. Công tắc cầu thang hai đầu là XOR.

Trong đời thường, “hoặc” nhiều khi là XOR: “Em chọn cơm **hoặc** phở”. Trong tin học, OR luôn cho phép cả hai.

## Mẹo giấu tin bằng XOR
XOR hai lần với cùng một khoá thì trở về như cũ. 1011 XOR 0110 cho 1101. Lấy 1101 XOR 0110 lại được 1011. Mã hoá và giải mã dùng **cùng một thao tác**.

## Ảo thuật đoán ngày sinh
Làm năm tấm thẻ. Thẻ 1 ghi mọi số từ 1 đến 31 có bit cuối là 1, thẻ 2 ghi các số có bit thứ hai là 1, cứ thế. Mời một người nghĩ đến ngày sinh và chỉ ra **các thẻ có số ấy**. Bạn cộng số nhỏ nhất trên mỗi thẻ được chỉ và đọc đáp án. Hãy giải thích vì sao trò này không bao giờ sai.
