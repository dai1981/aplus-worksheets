## Ba chiếc hộp trông giống nhau
Hub, switch, router đều là hộp nhỏ nhấp nháy đèn. Bên trong là ba tính cách.

- **Hub** hét to cho cả phòng: ai cũng nhận được, phần lớn vứt đi. Ngày nay hầu như không dùng nữa.
- **Switch** nhớ mặt: bảng của nó ghi địa chỉ MAC nào ở cổng nào, và đưa thư đến đúng cổng.
- **Router** là cửa khẩu: đưa gói tin từ mạng này sang mạng khác, chọn đường theo địa chỉ IP.

!pic vnd-mangtruong

Chiếc “cục Wi-Fi” ở nhà gộp cả bốn thứ: modem hoặc bộ quang, router, switch và access point.

## MAC và IP
| | MAC | IP |
| Giống như | số căn cước | địa chỉ nhà |
| Ai đặt | hãng sản xuất | mạng cấp |
| Chuyển sang quán cà phê | giữ nguyên | thay đổi |
| Dùng trong | mạng cục bộ | toàn Internet |

(Nhiều điện thoại mới dùng MAC ngẫu nhiên để khó bị theo dõi.)

## DHCP: xin số phòng
Khi bạn nối Wi-Fi, bốn câu trao đổi diễn ra trong chưa đầy một giây.

> **Máy bạn:** Có ai cấp địa chỉ không? /
> **Máy chủ DHCP:** Tôi có 192.168.1.37. /
> **Máy bạn:** Cho tôi xin số ấy. /
> **Máy chủ DHCP:** Được, dùng trong 24 giờ.

Bạn nhận thêm mặt nạ mạng, địa chỉ cổng ra và địa chỉ DNS. Thấy máy có địa chỉ bắt đầu bằng 169.254? Nghĩa là **không ai trả lời** câu đầu tiên.

## Chọn đường truyền
| Loại | Mạnh | Yếu |
| cáp xoắn | rẻ, dễ làm | khoảng 100 m mỗi đoạn |
| cáp quang | rất xa, không nhiễu điện | dễ gãy khi gập, thiết bị đắt hơn |
| Wi-Fi | không dây | tường cản, nhiều người thì chậm |
| di động 4G, 5G | phủ rộng | phụ thuộc trạm phát |

Sóng 5 GHz nhanh hơn nhưng kém xuyên tường so với 2,4 GHz. Phòng ngủ cách ba bức tường thì đôi khi 2,4 GHz lại tốt hơn.

::: Lập kế hoạch cho phòng học
? Cần nối 34 máy bằng switch 24 cổng. Hai switch nối với nhau, và một switch nối lên router. Đủ cổng không?
Hai switch có 48 cổng.
Nối hai switch với nhau tốn 2 cổng, nối router tốn 1.
48 − 3 = 45, lớn hơn 34.
= Đủ, còn thừa 11 cổng
:::

## Chồng giao thức như lớp phong bì
Nội dung được bỏ vào phong bì TCP (số thứ tự), rồi phong bì IP (địa chỉ), rồi phong bì của mạng cục bộ (MAC). Đến mỗi chặng, chỉ phong bì ngoài cùng được bóc và thay. Phong bì IP đi suốt hành trình.

## Khám bệnh “mất mạng”
Đi từ gần ra xa:

1. Đèn trên hộp có sáng không? Dây lỏng?
2. Máy có địa chỉ IP hợp lí không?
3. Có liên lạc được với router không?
4. Mở được trang web bằng địa chỉ IP nhưng không mở được bằng tên? Lỗi ở **DNS**.
5. Chỉ một trang không vào được? Lỗi ở trang ấy.

## Thiết kế mạng cho một homestay
Một homestay ở Mộc Châu có hai tầng, sáu phòng, sân nướng ngoài trời, camera cổng. Vẽ sơ đồ: đặt router, switch, access point ở đâu, đoạn nào đi dây. Khách và máy tính tiền có nên **chung một mạng** không? Lập bảng chi phí ước tính và giải thích một chỗ em chấp nhận chậm hơn để tiết kiệm.
