## Xếp gạch thành hình chữ nhật
Có 12 viên gạch vuông. Xếp được hình 1 × 12, 2 × 6, 3 × 4. Có 13 viên thì chỉ xếp được một hàng dài. Số như 13 là **số nguyên tố**; số như 12 là **hợp số**.
!array 3 4 | 12 = 3 · 4: các cạnh hình chữ nhật là ước của 12.
Các cạnh tìm được, 1; 2; 3; 4; 6; 12, chính là tập Ư(12).
## Tìm ước theo cặp
Với 36: 1 · 36, 2 · 18, 3 · 12, 4 · 9, 6 · 6. Khi hai số trong cặp gặp nhau (6 và 6) thì dừng, không sót và không cần thử tới 36.
Bội thì ngược lại: nhân lần lượt với 0, 1, 2, 3… B(7) = &#123;0; 7; 14; 21; …&#125;. Ước có hạn, bội thì vô hạn. Đừng quên 0 là bội của mọi số khác 0.
## Sàng Ê-ra-tô-xten
Viết các số từ 2 đến 50. Khoanh 2, gạch các bội khác của 2. Khoanh 3, gạch các bội khác của 3. Rồi 5, rồi 7. Những số còn lại đều nguyên tố:
| 2 | 3 | 5 | 7 | 11 |
| 13 | 17 | 19 | 23 | 29 |
| 31 | 37 | 41 | 43 | 47 |
Chỉ cần sàng tới 7 vì 7 · 7 = 49 còn 11 · 11 = 121 đã vượt 50. Tương tự, muốn thử 97 có nguyên tố không, chỉ cần thử 2, 3, 5, 7.
Số 1 không phải nguyên tố: nó chỉ có **một** ước. Số 2 là số nguyên tố chẵn duy nhất. Những số dễ nhầm: 51 = 3 · 17, 57 = 3 · 19, 87 = 3 · 29, 91 = 7 · 13.
## Phân tích ra thừa số nguyên tố
!tree 60(2,30(2,15(3,5))) | Các lá của cây là thừa số nguyên tố: 60 = 2 · 2 · 3 · 5.
Bắt đầu 60 = 6 · 10 hay 60 = 4 · 15 đều dẫn tới cùng những chiếc lá. Mỗi hợp số chỉ có **một** kết quả phân tích.
::: Phân tích 756
? Viết 756 thành tích các thừa số nguyên tố.
756 : 2 = 378; 378 : 2 = 189.
189 : 3 = 63; 63 : 3 = 21; 21 : 3 = 7.
= 2^2 · 3^3 · 7
:::
Viết 60 = 4 · 15 là chưa xong vì 4 và 15 không nguyên tố.
## Dùng kết quả để làm gì?
Nhìn 756 = 2^2 · 3^3 · 7 biết ngay 756 chia hết cho 4, 21, 27, 28 nhưng không chia hết cho 8 hay 5. Phân tích là bản căn cước của một số, và bài sau dùng nó để tìm ƯCLN, BCNN.
## Ai lấy ước, ai mất điểm
Viết các số từ 1 đến 20. Người thứ nhất gạch một số và được bấy nhiêu điểm; người thứ hai được tất cả các **ước còn lại** của số đó. Đổi lượt. Số không còn ước nào thì không được chọn. Nên mở đầu bằng số nào? Hãy thử vài số nguyên tố lớn.
