## Hai cách nhìn về tương lai
Muốn biết ngày mai có mưa không, ta có hai cách.

- **Mô phỏng**: biết quy luật vật lí của khí quyển, tính trạng thái từng giờ một.
- **Học máy**: không cần biết quy luật, xem hàng nghìn ngày cũ và tìm ngày giống hôm nay.

Cách thứ nhất cần **hiểu**. Cách thứ hai cần **dữ liệu**. Dự báo thời tiết ngày nay dùng cả hai.

## Mô phỏng từng bước bằng Python
```py
ca = 100
for thang in range(1, 6):
    sinh = ca * 0.3
    bat = 20
    ca = ca + sinh - bat
    print(thang, round(ca))
---
1 110
2 123
3 140
4 162
5 190
```

Nếu mỗi tháng bắt 40 con thì sao?

| Tháng | Bắt 20 | Bắt 30 | Bắt 40 |
| 0 | 100 | 100 | 100 |
| 1 | 110 | 100 | 90 |
| 2 | 123 | 100 | 77 |
| 3 | 140 | 100 | 60 |

Bắt 30 con là điểm **cân bằng**: vừa bằng số cá sinh ra. Lệch một chút về bên nào, đàn cá cũng rời xa mãi. Một câu hỏi về nghề cá được trả lời mà chưa phải thả lưới.

## Ngẫu nhiên có ích
Phương pháp Monte Carlo: ném hạt đậu vào hình vuông có vẽ một phần tư hình tròn.

!draw 200 190 ; r 20 14 150 150 W ; p B 20,164 170,164 167,135 159,107 145,81 126,58 103,39 77,25 49,17 20,14 ; o 60 50 3 R ; o 110 120 3 R ; o 150 40 3 K ; o 45 130 3 R ; o 95 90 3 R ; o 160 70 3 K ; o 130 145 3 R ; t 95 182 "tỉ lệ trong hình ≈ π : 4" 12 K

Ném 1000 hạt, 785 hạt vào trong thì π ≈ 4 × 0,785 = 3,14. Ném càng nhiều càng gần, nhưng tiến bộ chậm: muốn chính xác gấp 10 phải ném gấp 100.

## Học có giám sát và không giám sát
| | Có giám sát | Không giám sát |
| Dữ liệu | có nhãn | không nhãn |
| Việc | phân loại, dự đoán số | tìm nhóm giống nhau |
| Ví dụ | lọc thư rác, đoán giá nhà | chia nhóm khách hàng |

::: Bài toán thuộc loại nào?
? Có số liệu 500 căn nhà gồm diện tích, số phòng và **giá đã bán**. Muốn đoán giá căn thứ 501.
Mỗi căn đã có đáp án (giá).
Đáp án là một con số, không phải tên nhóm.
= Học có giám sát, bài toán hồi quy
:::

## Khi nào nên dừng huấn luyện?
!pic vnd-huanluyen

Luyện quá ít: chưa thuộc bài. Luyện quá nhiều: thuộc cả lỗi in trong sách. Nhìn điểm trên dữ liệu **chưa thấy** để biết lúc dừng.

## Chọn công cụ nào?
- Biết rõ quy luật, ít dữ liệu: mô phỏng.
- Quy luật quá rối, dữ liệu nhiều: học máy.
- Quy tắc đơn giản như “đủ 18 tuổi”: chỉ cần câu lệnh **if**. Đừng mang xe tải đi mua rau.

## Hạn chế phải nói ra
Mô phỏng cá không có bão, không có ô nhiễm. Mô hình đoán giá nhà học từ năm ngoái không biết năm nay có con đường mới. Kết quả đẹp mà không kèm giả định là một lời quảng cáo.

## Vé gửi xe buổi sáng
Mô phỏng cổng gửi xe của trường. Đứng quan sát mười phút, đếm số xe đến mỗi phút và số giây để nhận một vé. Dùng xúc xắc để tạo số xe ngẫu nhiên có trung bình gần như số đo, chạy 15 phút trên giấy hoặc bằng Python. Hàng dài nhất bao nhiêu xe? Thử thêm một bàn phát vé **chỉ trong 5 phút cao điểm** và so sánh.
