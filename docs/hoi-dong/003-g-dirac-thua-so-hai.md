# Chủ đề 003 — g_D trong hồ sơ sai thừa số 2: h/2e hay h/e?

*Chủ trì: Bình. Thư ký: Muse. Trạng thái: Bình chốt sửa ngày 2026-12-12, hồ sơ đã sửa và đẩy một mẻ.*

## Câu hỏi

Quy ước SI–weber đã khóa trong `AGENTS.md` ghi g_D = h/2e ≈ 2,07×10⁻¹⁵ Wb, điều kiện Dirac eg = nh/2, mốc kiểm tra 165 T tại 1 nm. Nhưng cùng bảng trong `docs/don-vi-dirac.md`, quy ước Gauss cho 1 g_D = 68,5e và 329 T tại 1 nm. Trường của một monopole thật không đổi theo cách chọn đơn vị, nên hai dòng không thể là cùng một monopole. Giá trị nào đúng?

## Ý kiến

### Claude — phát hiện ngày 2026-12-12, khi trả lời câu hỏi "g_D là gì"

- Bảng tự mâu thuẫn là chắc chắn, kiểm được bằng tay: 329 T (Gauss) so với 165 T (SI–weber) cho cùng "1 g_D".
- Chạy lại: g_D = ħc/2e = 68,5e (số của MoEDAL, có trong hồ sơ) cho 329,1 T. Giá trị SI cho đúng 329,1 T là g_D = h/e ≈ 4,14×10⁻¹⁵ Wb, gấp đôi h/2e.
- h/2e ≈ 2,07×10⁻¹⁵ Wb là lượng tử từ thông trong siêu dẫn (cặp Cooper điện tích 2e), hằng số rất nổi tiếng nên dễ lẫn.
- Nhận lỗi của chính mình: lần trước nói "tính lại 165 T thì khớp" nhưng chỉ kiểm phép tính g/(4πr²) với g có sẵn, không kiểm định nghĩa g_D có đúng vật lý không. "Khớp hồ sơ" chưa chắc là "đúng vật lý".
- Đề xuất: mở chủ đề riêng đối chiếu nguồn; khi Bình học tới mắt xích 5 trong handoff, tự suy ra h/e hay h/2e là một phép kiểm tra tốt. Không gấp.

### Thư ký đối chiếu — Muse, 2026-12-12

Kiểm chứng độc lập, khớp kết luận của Claude:

- Tính lại bằng số: h/e = 4,1357×10⁻¹⁵ Wb cho B = g/(4πr²) = 329,1 T tại 1 nm, khớp quy ước Gauss (68,5e, với 1/(2α) = 68,52). h/2e cho 164,6 T, lệch đúng thừa số 2.
- Điều kiện Dirac trong SI (quy ước weber): eg/(2πħ) là số nguyên, tức eg = nh, nên từ tích nhỏ nhất g_D = h/e. Nguồn: Wikipedia "Magnetic monopole", bảng điều kiện lượng tử hoá theo hệ đơn vị; bài arXiv:1701.00592 ghi rõ điều kiện Dirac là qm₀ = nh trong SI và 4πqm₀ = nhc trong hệ Gauss; bài giảng UIUC Physics 435 (Errede) ghi lượng tử từ thông h/e = 4,136×10⁻¹⁵ Wb là đơn vị từ tích nhỏ nhất.
- Gốc của lỗi: h/2e là lượng tử từ thông siêu dẫn Φ₀, xuất hiện khi điện tích là 2e (cặp Cooper). Điều kiện Dirac cho điện tích e cho h/e. Hồ sơ đã lẫn hai hằng số này, và thư ký đã đồng bộ cái sai vào don-vi-dirac.md, thiet-ke-v0.1.md và AGENTS.md trong mẻ đẩy ngày 2026-12-10, kể cả sửa eg = nħ/2 thành eg = nh/2 cho "khớp" — khớp với cái sai.
- Code thu_nghiem.py của Bình không sai: nó tính đúng h/(2e) như hồ sơ dặn. Sai nằm ở hồ sơ, không nằm ở code.

## Đề xuất sửa (chờ Bình chốt)

- g_D = h/e ≈ 4,14×10⁻¹⁵ Wb; điều kiện Dirac eg = nh.
- Mốc kiểm tra 1 g_D sửa thành: 329 T tại 1 nm, 82,3 T tại 2 nm, 3,29 T tại 10 nm.
- File cần sửa: `docs/don-vi-dirac.md`, `docs/thiet-ke-v0.1.md`, `AGENTS.md` (mục quy ước đơn vị đã khóa, ghi lý do mở lại là chủ đề này).
- Ghi chú phân biệt h/e (Dirac) với h/2e (lượng tử từ thông siêu dẫn) vào don-vi-dirac.md để không lẫn lại.

## Điểm còn để mở / giả định tạm

- [x] Bình chốt sửa theo đề xuất trên ngày 2026-12-12.
- [ ] Sau khi sửa, Bình tự sửa dòng g_D trong thu_nghiem.py thành h/e và chạy lại đối chiếu 4,14×10⁻¹⁵, hay để nguyên file thử nghiệm như dấu vết buổi đầu.
