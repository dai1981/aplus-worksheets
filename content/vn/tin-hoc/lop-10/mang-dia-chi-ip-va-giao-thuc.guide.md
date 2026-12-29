## Bưu điện của Internet
Lá thư cần hai điều: địa chỉ và quy tắc viết phong bì mà mọi bưu điện đều hiểu. Trên mạng, địa chỉ là **IP**, còn quy tắc là **giao thức**.

## Bốn con số
Mỗi số trong 192.168.1.20 là một byte, nên chỉ từ 0 đến 255. Toàn địa chỉ có 32 bit.

| Địa chỉ | Hợp lệ? | Vì sao |
| 172.16.9.255 | có thể viết | mỗi số ≤ 255 |
| 10.0.256.4 | không | 256 cần 9 bit |
| 192.168.7 | không | thiếu một số |

32 bit cho khoảng 4,3 tỉ địa chỉ, ít hơn cả số người trên Trái Đất. Vì vậy có **IPv6** dài 128 bit.

## Phần mạng, phần máy
Số điện thoại bàn có mã vùng rồi mới đến số riêng. Địa chỉ IP cũng thế. Kí hiệu /24 nói: 24 bit đầu là “mã vùng”.

!draw 340 96 ; r 10 34 80 30 B ; r 90 34 80 30 B ; r 170 34 80 30 B ; r 250 34 80 30 O ; t 50 54 "192" 14 K ; t 130 54 "168" 14 K ; t 210 54 "1" 14 K ; t 290 54 "20" 14 K ; t 130 24 "phần mạng: 24 bit" 12 K ; t 290 24 "phần máy" 12 K ; t 170 84 "192.168.1.20 /24" 12 K | Hai máy có cùng phần mạng thì nói chuyện trực tiếp được.

::: Phòng máy có bao nhiêu chỗ?
? Mạng /26 dùng được cho tối đa bao nhiêu thiết bị?
Phần máy còn 32 − 26 = 6 bit.
6 bit cho 64 địa chỉ.
Bỏ địa chỉ mạng và địa chỉ quảng bá: 64 − 2 = 62.
= 62 thiết bị
:::

Đừng quên một địa chỉ thường dành cho bộ định tuyến.

## Địa chỉ riêng và địa chỉ công cộng
Nhà bạn và nhà hàng xóm đều có máy 192.168.1.5 mà không đụng nhau, vì đó là địa chỉ **riêng**, chỉ dùng trong nhà. Khi ra Internet, bộ định tuyến thay bằng một địa chỉ công cộng chung cho cả nhà, giống như lễ tân nhận thư hộ mọi phòng.

## DNS: danh bạ của mạng
Bạn nhớ tên, máy cần số.

1. Bạn gõ thuvien.example.
2. Máy hỏi máy chủ DNS: “Tên này số mấy?”.
3. Nhận số, rồi mới kết nối.

Khi DNS hỏng, bạn tưởng mất mạng. Thật ra đường vẫn thông, chỉ là không ai tra danh bạ.

## Mỗi giao thức một việc
| Giao thức | Việc |
| IP | tìm đường đến đúng địa chỉ |
| TCP | đánh số, đòi lại gói bị mất |
| UDP | gửi nhanh, mất thì thôi |
| HTTP | hỏi và nhận trang web |
| HTTPS | như trên nhưng mã hoá |

Gọi video dùng UDP: hình của hai giây trước đến muộn thì chẳng để làm gì. Tải bài tập dùng TCP: thiếu một byte là hỏng tệp.

!pic vnd-tang

## Thám tử mạng
Trên máy tính ở nhà, mở cửa sổ lệnh và gõ `ipconfig` (Windows) để xem địa chỉ của máy và mặt nạ mạng. Tiếp theo gõ `ping` với địa chỉ bộ định tuyến, rồi với một trang web. So sánh thời gian. Vẽ lại đường đi và ghi thời gian lên từng đoạn. Chỉ làm trên mạng nhà mình, và đừng đăng ảnh chụp địa chỉ công cộng.
