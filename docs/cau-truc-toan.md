# Lớp cấu trúc toán — ý Bình chốt thêm ngày 2026-11-21

Bình muốn app không chỉ hiện hiện tượng và con số kết quả, mà hiện cả cấu trúc toán đứng sau hiện tượng. Hai ảnh tham khảo Bình lụm trên mạng (kênh matheorems, đã lưu kèm trong thư mục này):

- `tham-khao-vi-phan-taylor.jpg`: mặt cong + mặt phẳng tiếp tuyến; công thức tổng quát ở trên, bên dưới là thay số cụ thể vào ma trận/vectơ, rồi so kết quả gần đúng tuyến tính df(v) với thay đổi thật Δf kèm sai lệch.
- `tham-khao-vector-co-so-metric.jpg`: mặt cong tham số; vectơ cơ sở sinh ra từ đạo hàm riêng e_i = ∂y/∂x_i, một vectơ bất kỳ phân tích theo cơ sở đó, và metric g_ij = e_i · e_j hiện thành ma trận số cụ thể.

## Mẫu số chung của hai ảnh

1. Công thức tổng quát luôn đi kèm hình hình học tương ứng.
2. Ngay dưới công thức là một ví dụ số cụ thể đang chạy, không để công thức đứng một mình.
3. Có đối chiếu: giá trị gần đúng/dự đoán đặt cạnh giá trị thật để người xem thấy cấu trúc toán khớp tới đâu.

## Áp vào app monopole (đề xuất, chờ Bình duyệt khi quay lại dự án)

- Panel phải có một lớp/mục "cấu trúc toán" mở ra được (Genesis cũng có tab kiểu "Modèle & données"): mặc định app gọn, ai muốn xem toán thì mở lớp này.
- Với trường monopole: hiện B = g/(4πr²) r̂ kèm thay số trực tiếp theo g và r hiện tại; hiện thông lượng Φ qua mặt cầu ở r và ở 2r để người dùng tự thấy Φ không đổi.
- Với lượng tử hoá Dirac: hiện tỉ số eg/(ħ/2) và khoảng cách tới số nguyên n gần nhất, thay vì chỉ báo "thoả/không thoả".
- Khi thêm hạt dò sau này: hiện phân tích vectơ (vị trí, vận tốc, lực) theo cơ sở tại điểm xét, theo tinh thần ảnh vectơ cơ sở.
- Khi thêm vật chất sau này: hiện dE/dx và năng lượng còn lại theo quãng đường, vẫn theo mẫu công thức → thay số → đối chiếu.
