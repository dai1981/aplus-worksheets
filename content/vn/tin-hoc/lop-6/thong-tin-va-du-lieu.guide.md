## Con số 39 nói gì?
Trên mảnh giấy chỉ có con số 39. Nó là số nhà? Cỡ dép? Hay nhiệt độ của em bé đang sốt? Một mình con số chưa giúp được ai. Khi biết “bé Na, 39 °C, 8 giờ tối”, mẹ hiểu ngay: **phải hạ sốt**.

- **Dữ liệu**: con số, chữ, hình, âm thanh được ghi lại. Ở đây là “39”.
- **Thông tin**: điều ta hiểu ra. Ở đây là “bé đang sốt cao”.
- **Vật mang tin**: thứ chứa dữ liệu. Ở đây là mảnh giấy.

Cùng một dữ liệu, người khác nhau có thể rút ra thông tin khác nhau. Bác sĩ nhìn điện tâm đồ thấy nhiều điều, còn ta chỉ thấy đường zíc zắc.

## Bốn hoạt động, một vòng
!cycle thu nhận ; xử lí ; lưu trữ ; truyền | Bốn hoạt động cơ bản trong xử lí thông tin.

Bạn nghe thầy đọc đề (thu nhận), giải (xử lí), ghi vào vở (lưu trữ), rồi giảng cho bạn bên cạnh (truyền). Chỉ một tiết Toán mà đủ cả bốn.

## Vì sao lại là 0 và 1?
Máy tính làm từ hàng tỉ công tắc tí hon. Công tắc chỉ có hai trạng thái: tắt hoặc bật. Phân biệt hai trạng thái thì rất dễ và ít nhầm, còn mười mức điện khác nhau thì dễ lẫn.

!bits 00010110 | Bật các ô 16, 4 và 2 thì được số 22.

::: Bao nhiêu tín hiệu?
? Ba bóng đèn, mỗi bóng tắt hoặc sáng. Tạo được bao nhiêu tín hiệu khác nhau?
Bóng thứ nhất có 2 cách.
Thêm một bóng thì số cách nhân đôi: 2 × 2 × 2.
= 8 tín hiệu
:::

Thêm **một** bit là **gấp đôi** số khả năng. Vì vậy 8 bit đã cho 256 dãy khác nhau.

## Ảnh thành bit như thế nào?
!pixel 01010 11111 11111 01110 00100 | 1 là ô tô màu, 0 là ô trắng.

Hình trái tim này cần 5 × 5 = 25 bit. Chia nhỏ hơn nữa thì hình mịn hơn, nhưng tốn nhiều bit hơn. Văn bản cũng vậy: mỗi chữ cái được gán một số, số ấy viết bằng bit.

## Leo thang đơn vị
| Đơn vị | Xấp xỉ | Cỡ chừng |
| 1 byte | 8 bit | một chữ cái tiếng Anh |
| 1 KB | 1000 byte | nửa trang chữ |
| 1 MB | 1000 KB | một ảnh nén nhỏ |
| 1 GB | 1000 MB | một bộ phim ngắn |

Con số chính xác trong máy là 1024, nhưng để ước lượng thì dùng 1000 cho nhanh.

## Đổi đơn vị không nhầm hướng
Đổi sang đơn vị **nhỏ hơn** thì con số **lớn lên**: 3 MB thành 3000 KB. Đổi sang đơn vị lớn hơn thì con số nhỏ đi: 5000 MB thành 5 GB. Nếu bạn tính ra “3 MB = 0,003 KB”, hãy dừng lại: chẳng lẽ một tấm ảnh lại bé hơn một chữ cái?

## Mật thư bóng đèn
Hai người ngồi hai đầu phòng tối, mỗi người một đèn pin. Quy ước: nháy ngắn là 0, nháy dài là 1, mỗi chữ cái gồm 5 nháy (A = 00001, B = 00010…). Gửi cho nhau từ **BE**. Sau đó thử gửi khi có người bật đèn phòng. Lúc nào bị nhầm? Bạn sẽ hiểu vì sao máy tính cần tín hiệu thật rõ ràng.
