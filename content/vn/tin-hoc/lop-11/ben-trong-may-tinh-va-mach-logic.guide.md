## Đầu bếp và căn bếp
CPU là đầu bếp. **Thanh ghi** là tay đang cầm. **Cache** là thớt. **RAM** là mặt bàn. **SSD** là kho cuối sân. Đầu bếp giỏi mà cứ phải chạy ra kho thì vẫn chậm.

| Nơi | Thời gian lấy, nếu đổi thanh ghi thành 1 giây |
| thanh ghi | 1 giây |
| cache | vài giây đến nửa phút |
| RAM | vài phút |
| SSD | hơn một ngày |

Vì vậy thêm RAM thường làm máy cũ nhanh lên rõ rệt, còn thay CPU thì chưa chắc.

## Chu kì lệnh
!cycle nạp lệnh từ RAM ; giải mã ; thực hiện ; ghi kết quả | Một nhân 3 GHz có ba tỉ nhịp mỗi giây.

GHz cao hơn chưa chắc nhanh hơn: còn phụ thuộc số nhân, cỡ cache và mỗi nhịp làm được bao nhiêu việc.

## Cổng lôgic
!gate AND OR NOT | Ba cổng cơ bản. Từ chúng dựng được mọi mạch khác.

Bằng cách nào? Ví dụ XOR: “một trong hai, nhưng không phải cả hai” viết thành (A OR B) AND NOT (A AND B).

| A | B | A OR B | NOT (A AND B) | XOR |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 |

## Mạch cộng
Cộng hai bit có bốn trường hợp. Trường hợp 1 và 1 cho “10”: tổng 0, nhớ 1. Nhìn cột tổng: đó là **XOR**. Nhìn cột nhớ: đó là **AND**. Máy tính “biết” cộng nhờ hai cổng!

!pic vnd-machcong

::: Đọc một mạch
? Đầu ra = NOT (A OR B). Đầu vào nào cho đầu ra 1?
A OR B phải bằng 0.
Chỉ xảy ra khi cả A và B đều 0.
= A = 0 và B = 0
:::

## Hai định luật giúp viết gọn
- NOT (A AND B) giống (NOT A) OR (NOT B).
- NOT (A OR B) giống (NOT A) AND (NOT B).

Đời thường: “Không phải cả hai cùng đến” nghĩa là **ít nhất một** người vắng. Còn “không ai trong hai người đến” nghĩa là cả hai vắng. Nhầm hai câu này là lỗi phổ biến trong cả điều kiện if.

## Bảng chân lí lớn nhanh thế nào?
2 đầu vào có 4 dòng, 3 có 8, 4 có 16. Để không sót, hãy viết như đếm nhị phân: 000, 001, 010, 011…

## Đọc cấu hình khi mua máy
| Dòng quảng cáo | Hỏi thêm |
| “Bộ nhớ 512 GB” | đó là SSD, còn RAM bao nhiêu? |
| “8 nhân” | phần mềm mình dùng có tận dụng không? |
| “Card đồ hoạ rời” | mình có dựng phim, chơi trò chơi nặng không? |

## Máy cộng bằng domino hoặc bằng người
Bảy bạn làm mạch cộng hai bit. Hai bạn là đầu vào (giơ tay là 1), các bạn khác là cổng AND, OR, NOT, chỉ nhìn đúng những người mình “nối dây”. Người cuối đọc tổng và nhớ. Thử đủ bốn trường hợp. Sau đó tính: muốn cộng hai số 8 bit thì cả lớp có đủ người không?
