## Ao tôm biết gọi điện
Hai giờ sáng, ao tôm ở Bạc Liêu cũ thiếu ô-xi. Trước kia, người nuôi thức giấc, xách đèn ra ao. Nay một đầu đo dưới nước thấy ô-xi tụt, máy quạt nước tự chạy và điện thoại rung lên. Không ai ra lệnh. Đó là **Internet vạn vật**: đồ vật có cảm biến, biết xử lí và nối mạng.

## Vòng cảm nhận, quyết định, hành động
!cycle cảm biến đo ; bộ điều khiển so ngưỡng ; thiết bị hành động ; môi trường thay đổi | Môi trường đổi thì cảm biến lại đo được số mới.

| Hệ thống | Cảm biến | Thiết bị chấp hành |
| đèn hành lang | chuyển động | bóng đèn |
| tủ lạnh | nhiệt độ | máy nén |
| cửa siêu thị | hồng ngoại | động cơ cửa |

Đồng hồ hẹn giờ tưới cây mỗi 6 giờ sáng thì sao? Nó tự động, nhưng **không cảm nhận**: trời mưa nó vẫn tưới. Đó là khác biệt giữa hẹn giờ và phản hồi.

## Tránh cảnh bật tắt liên hồi
Đặt ngưỡng 30%: dưới 30 thì bật bơm, từ 30 trở lên thì tắt. Độ ẩm dao động 29,9 – 30,1 sẽ làm bơm bật tắt cả trăm lần, mau hỏng. Giải pháp là **hai ngưỡng**.

!draw 340 90 ; r 10 34 110 24 B ; r 120 34 100 24 W ; r 220 34 110 24 O ; t 65 50 "bật bơm" 12 K ; t 170 50 "giữ nguyên" 12 K ; t 275 50 "tắt bơm" 12 K ; t 120 24 "30%" 13 K ; t 220 24 "40%" 13 K | Dưới 30% thì bật, trên 40% mới tắt, ở giữa thì giữ nguyên.

::: Bơm đang chạy hay nghỉ?
? Theo quy tắc hai ngưỡng, độ ẩm lần lượt là 42, 35, 28, 36, 41. Lúc 36 bơm đang làm gì?
42: tắt. 35: ở giữa, giữ nguyên là tắt.
28: dưới 30, bật.
36: ở giữa, giữ nguyên là bật.
= Đang chạy
:::

Cùng ở khoảng giữa mà lúc 35 bơm nghỉ, lúc 36 bơm chạy. Máy phải **nhớ trạng thái** trước đó.

## Có cần gửi mọi thứ lên mây không?
Khoá cửa phải mở được cả khi mất mạng. Báo cháy phải kêu ngay, không chờ máy chủ ở nước ngoài. Việc gấp thì xử lí **tại chỗ**. Việc thống kê cả tháng thì đưa lên mây.

## Kẻ trộm mật khẩu mặc định
Camera mới mua thường có mật khẩu kiểu “admin”. Nhiều người không đổi. Hậu quả là người lạ có thể nhìn vào phòng khách nhà bạn. Ba việc khi lắp thiết bị mới:

1. Đổi mật khẩu.
2. Cập nhật phần mềm.
3. Tắt những chức năng không dùng, nhất là truy cập từ xa.

## Dữ liệu kể chuyện về bạn
Đồng hồ điện thông minh chỉ ghi số điện mỗi giờ. Nhưng nhìn vào đó, người ta biết nhà bạn dậy lúc mấy giờ, tuần nào đi vắng. Dữ liệu vô hại đứng một mình, ghép lại thì thành chân dung. Hãy hỏi trước khi mua: dữ liệu đi đâu, ai xem được, xoá thế nào?

## Kĩ sư của chính mình
Chọn một phiền toái ở nhà: quên tắt quạt, cây héo, mèo đói. Thiết kế trên giấy một hệ thống: đo gì, ngưỡng nào, làm gì, và **nếu cảm biến hỏng thì sao**. Nhờ một bạn tìm ra tình huống làm hệ thống của em làm bậy. Ví dụ: cảm biến chuyển động tắt đèn khi bạn đang ngồi yên đọc sách.
