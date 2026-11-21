# Thiết kế v0.1 — App mô phỏng đơn cực từ (bản nháp để Bình tự điền)

Ngày bắt đầu dự định: 2026-11-11. Đây là bản nháp thiết kế, không phải code và không phải app hoàn chỉnh. Bình tự quyết các chỗ còn trống; Muse chỉ soát và phản biện.

## V0.1 làm gì — đề xuất, chưa chốt

Một monopole duy nhất trong chân không. Người dùng chỉnh điện tích từ $g$, cực Bắc/Nam, vận tốc và vị trí ban đầu, rồi xem trường $\mathbf{B}$ và quỹ đạo của monopole.

Hiện tượng lõi của v0.1 chỉ là: trường của monopole hướng tâm và giảm theo $1/r^2$, monopole chuyển động thẳng đều khi không có trường ngoài hay vật chất. Nghe đơn giản, nhưng nó cho Bình một lõi vật lý kiểm tra được trước khi thêm vật chất.

## Cố ý bỏ qua ở v0.1

Ion hoá khi xuyên vật chất, dòng cảm ứng trong vòng dò, hiệu ứng Meissner trong siêu dẫn, bẫy trong sắt từ, và plasma/silicon. Những thứ này từng nằm trong bản prototype Monopole Lab với năm môi trường; đưa vào v0.1 sẽ làm dự án phình ra trước khi lõi chạy đúng.

## Ba quyết định Bình cần chốt trước khi viết code

1. V0.1 chỉ vẽ trường và quỹ đạo, hay thêm một hạt mang điện làm đầu dò để nhìn thấy lực? Thêm đầu dò thì thú vị hơn, nhưng cũng thêm một mắt xích vật lý cần kiểm tra.
2. Đơn vị điện tích từ dùng gì — theo đơn vị Dirac $g_D$, và $g_D$ được định nghĩa thế nào trong app của Bình? Cần chốt định nghĩa này trước khi ghi bất kỳ con số trường nào.
3. Giao diện đầu tiên là cửa sổ 2D đơn giản hay 3D? Đề xuất: 2D trước, vì lõi vật lý mới là phần cần kiểm tra ở v0.1.

## Tách lõi vật lý khỏi giao diện

Học từ Genesis: “Nothing is scripted. A Python physics engine moves time forward and applies the laws of physics; every event happens at the moment the law decides, and comes with the calculation behind it.”

Áp vào app của Bình: một module lõi chỉ tính toán, không biết gì về nút bấm hay canvas; giao diện chỉ gọi lõi và hiển thị kết quả, kèm phép tính đằng sau hiện tượng. Như vậy Bình kiểm tra công thức mà không cần mở giao diện.

## Kiểm tra lõi trước khi thêm tính năng

- $|\mathbf{B}|$ tỉ lệ với $1/r^2$: tăng gấp đôi $r$ thì $|\mathbf{B}|$ còn một phần tư.
- Thông lượng qua mặt cầu bao quanh monopole không đổi khi đổi bán kính.
- Khi không có mất mát hay trường ngoài, động năng của monopole không đổi theo thời gian.
- Điều kiện lượng tử hoá Dirac $eg = n\hbar/2$ được ghi rõ là giả định của mô hình, vì monopole chưa được tìm thấy trong thực nghiệm.

Lưu ý cần kiểm tra lại: bản prototype từng ghi trường tại 1 nm của monopole $1\,g_D$ khoảng 330 T. Con số này phụ thuộc vào định nghĩa $g_D$ đã chọn, nên đừng sao chép sang app của Bình trước khi tự tính lại từ $B = (\mu_0/4\pi)\, g/r^2$ với định nghĩa Bình đã chốt.

## Bước nhỏ đầu tiên, Bình tự làm

Viết một hàm thuần tính $\mathbf{B}$ tại một điểm cho trước từ vị trí và $g$ của monopole, rồi kiểm tra bằng hai điểm có khoảng cách gấp đôi nhau. Chỉ khi kiểm tra này đúng mới nối hàm đó vào giao diện.

## Ghi chú kiểu sổ còng cho v0.1 (để trống)

- Trang này nói gì: …
- Vì sao hợp lý: …
- Toán diễn tả ra sao: …
- Còn chưa hiểu gì: …
