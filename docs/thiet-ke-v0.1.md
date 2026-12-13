# Thiết kế v0.1 — App mô phỏng đơn cực từ

Ngày bắt đầu dự định: 2026-11-11. Đây là hồ sơ thiết kế, không phải code và không phải app hoàn chỉnh. Phạm vi v0.1 và quy ước đơn vị đã khóa trong `AGENTS.md`; file này đồng bộ lại ngày 2026-12-10 sau khi Gemini rà soát hồ sơ và cập nhật quyết định 3 ngày 2026-12-13. Còn một quyết định mở ở mục dưới; Bình tự quyết, Muse chỉ soát và phản biện.

## V0.1 làm gì — phạm vi đã khóa trong AGENTS.md

Một monopole duy nhất trong chân không. Người dùng chỉnh điện tích từ $g$, cực Bắc/Nam, vận tốc và vị trí ban đầu, rồi xem trường $\mathbf{B}$ và quỹ đạo của monopole.

Hiện tượng lõi của v0.1 chỉ là: trường của monopole hướng tâm và giảm theo $1/r^2$, monopole chuyển động thẳng đều khi không có trường ngoài hay vật chất. Nghe đơn giản, nhưng nó cho Bình một lõi vật lý kiểm tra được trước khi thêm vật chất.

## Cố ý bỏ qua ở v0.1

Ion hoá khi xuyên vật chất, dòng cảm ứng trong vòng dò, hiệu ứng Meissner trong siêu dẫn, bẫy trong sắt từ, và plasma/silicon. Những thứ này từng nằm trong bản prototype Monopole Lab với năm môi trường; đưa vào v0.1 sẽ làm dự án phình ra trước khi lõi chạy đúng.

## Quyết định trước khi viết code

1. (Còn mở) V0.1 chỉ vẽ trường và quỹ đạo, hay thêm một hạt mang điện làm đầu dò để nhìn thấy lực? Thêm đầu dò thì thú vị hơn, nhưng cũng thêm một mắt xích vật lý cần kiểm tra.
2. (Đã chốt) Đơn vị điện tích từ: quy ước SI–weber, $g_D = h/e \approx 4{,}14\times10^{-15}\,\text{Wb}$, $B = g/(4\pi r^2)$. Chi tiết và giá trị kiểm tra ở `docs/don-vi-dirac.md`.
3. (Đã chốt 2026-12-13) Giao diện đầu tiên: **3D xoay được** ngay từ đầu (Bình chốt ngày 13/12/2026, không hạ xuống 2D theo đề xuất cũ).

## Tách lõi vật lý khỏi giao diện

Học từ Genesis: “Nothing is scripted. A Python physics engine moves time forward and applies the laws of physics; every event happens at the moment the law decides, and comes with the calculation behind it.”

Áp vào app của Bình: một module lõi chỉ tính toán, không biết gì về nút bấm hay canvas; giao diện chỉ gọi lõi và hiển thị kết quả, kèm phép tính đằng sau hiện tượng. Như vậy Bình kiểm tra công thức mà không cần mở giao diện.

## Kiểm tra lõi trước khi thêm tính năng

- $|\mathbf{B}|$ tỉ lệ với $1/r^2$: tăng gấp đôi $r$ thì $|\mathbf{B}|$ còn một phần tư.
- Thông lượng qua mặt cầu bao quanh monopole không đổi khi đổi bán kính.
- Khi không có mất mát hay trường ngoài, động năng của monopole không đổi theo thời gian.
- Điều kiện lượng tử hoá Dirac $eg = nh$ (dạng viết theo quy ước SI–weber đã chốt; dạng $eg = n\hbar c/2$ thuộc quy ước Gauss/đơn vị tự nhiên) được ghi rõ là giả định của mô hình, vì monopole chưa được tìm thấy trong thực nghiệm.

Lưu ý con số 330 T: bản prototype ghi trường tại 1 nm của monopole $1\,g_D$ khoảng 330 T theo quy ước Gauss ($B = g/r^2$). App này dùng SI–weber, $B = g/(4\pi r^2)$ với $g_D = h/e$, và cùng monopole đó cũng cho khoảng 329 T tại 1 nm, vì vật lý không đổi theo quy ước. Giá trị kiểm tra đầy đủ ở `docs/don-vi-dirac.md`.

## Bước nhỏ đầu tiên, Bình tự làm

Viết một hàm thuần tính $\mathbf{B}$ tại một điểm cho trước từ vị trí và $g$ của monopole, rồi kiểm tra bằng hai điểm có khoảng cách gấp đôi nhau. Chỉ khi kiểm tra này đúng mới nối hàm đó vào giao diện.

## Ghi chú kiểu sổ còng cho v0.1 (để trống)

- Trang này nói gì: …
- Vì sao hợp lý: …
- Toán diễn tả ra sao: …
- Còn chưa hiểu gì: …
