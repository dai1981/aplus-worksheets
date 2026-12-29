## Hai mét chữ trong hạt bụi
Mỗi tế bào em chứa DNA dài khoảng 2 m, cuộn trong nhân 6 µm. In ra giấy là cả một thư viện. Và mỗi lần chia, tế bào chép lại toàn bộ trong khoảng 8 giờ, sai chưa đến một chữ trên một tỉ sau khi soát lỗi.

## Vì sao một mạch phải chép từng đoạn?
!draw 340 140 ; - 20,70 120,70 K 4 ; - 120,70 320,24 B 4 ; - 120,70 320,116 R 4 ; > 310,40 170,72 G ; > 150,92 184,100 O ; > 204,105 238,113 O ; > 258,118 292,126 O ; t 60 60 "← chạc mở" 12 K ; t 256 74 "mạch liên tục" 12 G ; t 170 130 "đoạn Okazaki" 12 O

DNA polymerase chỉ nối vào đầu **3′**. Hai mạch khuôn ngược chiều nhau, nên một mạch chép liền, một mạch phải chép giật lùi từng **Okazaki** rồi ligase nối lại.

::: Bán bảo toàn
? Phân tử DNA chứa toàn ¹⁵N nhân đôi 4 lần trong ¹⁴N. Bao nhiêu phân tử còn ¹⁵N?
Tổng: 2^4 = 16.
Chỉ hai mạch cũ, nằm ở hai phân tử.
= 2 trên 16
:::

## Đổi chữ không nhầm chiều
!flow key=mạch_gốc_3′_→_5′ ; sprout=mRNA_5′_→_3′ ; bee=tRNA_mang_bộ_ba_đối_mã ; ball=chuỗi_amino_acid

::: Từ mạch mã hoá
? Mạch **mã hoá** 5′-ATG GCA TAA-3′. mRNA và số amino acid?
mRNA giống mạch mã hoá, đổi T thành U: AUG GCA UAA.
UAA kết thúc, không mã hoá.
= 2 amino acid (Met, Ala)
:::

Bẫy: đề cho *mạch gốc* thì bổ sung; cho *mạch mã hoá* thì chỉ thay T bằng U.

## Mã di truyền
61 bộ ba cho 20 amino acid: **thoái hoá**, thường khác nhau ở chữ thứ ba. Đó là lớp đệm chống đột biến. **Phổ biến**: gene người đặt vào *E. coli* vẫn đọc ra insulin.

## Gene phân mảnh
Ở sinh vật nhân thực, mRNA sơ khai bị cắt **intron**, nối **exon**. Nối kiểu khác cho protein khác: người chỉ có khoảng 20 000 gene mà tạo ra nhiều loại protein hơn thế.

::: Chiều dài và số amino acid
? Gene vi khuẩn dài 4080 Å. Chuỗi polypeptide hoàn chỉnh có bao nhiêu amino acid?
1200 cặp nucleotide, 400 bộ ba.
Trừ bộ kết thúc và amino acid mở đầu.
= 398
:::

## Operon *lac*: công tắc tiết kiệm
| | Không lactose | Có lactose |
| Protein ức chế | bám operator | bị allolactose giữ lại |
| RNA polymerase | bị chặn | chạy |
| Enzyme | không làm | làm |

Đột biến hỏng **lacI**: gene cấu trúc chạy suốt, tốn năng lượng vô ích. Đề rất hay hỏi “hỏng chỗ này thì sao?”: hãy đi lần lượt ức chế → operator → promoter → gene cấu trúc.

## Đúng – Sai
- “Hai mạch DNA đều làm khuôn khi **phiên mã** một gene.” → Sai, chỉ mạch gốc.
- “Gene điều hoà *lacI* nằm ngoài operon.” → Đúng.
- “Một mRNA chỉ có một ribosome chạy.” → Sai, có polysome.
- “Tế bào gan và tế bào da khác nhau vì có gene khác nhau.” → Sai, cùng gene, **mở** gene khác nhau.

## Mật mã bằng bộ ba
Lập bảng gán mỗi chữ cái một bộ ba nucleotide. Viết tên bạn thân thành mRNA, rồi mạch gốc DNA. Đổi cho bạn giải. Sau đó “đột biến” một chữ của thông điệp: thay, thêm, mất. Trường hợp nào bạn vẫn đoán ra? Đó chính là lí do mã thoái hoá có ích.
