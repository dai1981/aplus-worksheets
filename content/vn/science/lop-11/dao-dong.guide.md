## Một vòng tròn trốn trong con lắc
Chiếu đèn lên một viên bi quay tròn đều, bóng của nó trên tường chạy qua chạy lại đúng như con lắc lò xo. Vì thế trong dao động thẳng lại xuất hiện π, ω và góc pha.

!draw 340 160 ; o 90 76 56 W ; o 90 76 3 K ; - 90,76 130,37 K 2 ; o 130 37 7 R ; - 130,37 130,146 S 1 ; - 24,146 160,146 K 2 ; o 130 146 7 B ; t 98 58 "φ" 14 K ; t 250 60 "bi đỏ: quay đều" 13 R ; t 250 90 "bóng xanh:" 13 B ; t 250 110 "dao động điều hoà" 13 B

Mẹo **thời gian ngắn nhất**: đổi hai vị trí thành góc quay, lấy góc chia ω.

::: Từ cân bằng ra nửa biên độ
? T = 2,4 s. Đi từ x = 0 đến x = A/2 mất bao lâu?
sin của góc quay bằng {1/2} nên góc là 30°.
30° là {1/12} vòng.
2,4 : 12 = 0,2.
= 0,2 s. Còn từ A/2 ra A mất 0,4 s, gấp đôi, vì càng gần biên càng chậm
:::

## x, v, a trên cùng một bảng
| Vị trí | x | v | a | Động năng | Thế năng |
| biên dương | A | 0 | −ω²A | 0 | max |
| cân bằng | 0 | ±ωA | 0 | max | 0 |
| biên âm | −A | 0 | +ω²A | 0 | max |

Gia tốc luôn chỉ về vị trí cân bằng: a = −ω²x. Quan hệ không có thời gian: v² = ω²(A² − x²).

!fn 0 8 -1.2 1.2 1 1 cos(pi*x/4) -sin(pi*x/4) | Xanh: x. Cam: v. Vận tốc đạt đỉnh sớm hơn li độ một phần tư chu kì

## Hai con lắc, hai câu trả lời khác nhau
| Thay đổi | Con lắc lò xo | Con lắc đơn |
| m gấp 4 | T gấp 2 | không đổi |
| lên Mặt Trăng | không đổi | chậm lại |
| biên độ gấp đôi | không đổi | không đổi nếu góc nhỏ |

::: Đồng hồ quả lắc chạy chậm
? Con lắc dài 1 m, g = 9,8. Tính T. Đồng hồ chạy chậm thì vặn ốc cho dài ra hay ngắn lại?
T = 2π√(1 : 9,8) ≈ 2,01 s.
Chậm nghĩa là T quá lớn.
= Khoảng 2 s; làm ngắn lại
:::

## Cộng hưởng: đẩy xích đu đúng nhịp
!fn 0 4 0 6 1 1 1/sqrt((1-x^2)^2+0.03*x^2)@0:4 1/sqrt((1-x^2)^2+0.4*x^2)@0:4 | Trục ngang: f : f₀. Đỉnh cao, nhọn khi ít lực cản

Dao động cưỡng bức có tần số của **ngoại lực**, không phải tần số riêng. Lợi: đàn, lò vi sóng, chụp cộng hưởng từ. Hại: cầu, toà nhà khi động đất. Toà nhà cao có quả nặng khổng lồ trên đỉnh để dập dao động.

## Đo g bằng dây và cái cốc
Treo cốc nhỏ, đo chiều dài đến **tâm** vật. Bấm 20 dao động góc dưới 10°. Làm với l = 40, 60, 80, 100 cm. Vẽ **T² theo l**, tìm độ dốc, g = 4π² : độ dốc. Vì sao vẽ T² mà không vẽ T? Vì sao bấm 20 dao động chứ không bấm một?
