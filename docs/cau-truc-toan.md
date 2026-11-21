# Lớp cấu trúc toán — ý Bình chốt thêm ngày 2026-11-21

Bình muốn app không chỉ hiện hiện tượng và con số kết quả, mà hiện cả cấu trúc toán đứng sau hiện tượng. Hai ảnh tham khảo Bình lụm trên mạng (kênh matheorems, đã lưu kèm trong thư mục này):

- `Screenshot_2026-11-21-11-13-19-51_a23b203fd3aafc6dcb84e438dda678b6.jpg`: mặt cong + mặt phẳng tiếp tuyến; công thức tổng quát ở trên, bên dưới là thay số cụ thể vào ma trận/vectơ, rồi so kết quả gần đúng tuyến tính df(v) với thay đổi thật Δf kèm sai lệch.
- `Screenshot_2026-11-19-18-21-40-83_a23b203fd3aafc6dcb84e438dda678b6.jpg`: mặt cong tham số; vectơ cơ sở sinh ra từ đạo hàm riêng e_i = ∂y/∂x_i, một vectơ bất kỳ phân tích theo cơ sở đó, và metric g_ij = e_i · e_j hiện thành ma trận số cụ thể.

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

## Cốt lõi và hướng mở rộng (Bình nói thêm ngày 21/11/2026)

Bình nói rõ: cốt lõi mình muốn chính là phần cấu trúc toán, monopole chỉ là hiện tượng đầu tiên. Vì vậy lớp cấu trúc toán nên được xây như một khuôn dùng lại được — mỗi hiện tượng đưa vào app đều đi qua cùng một khuôn: công thức tổng quát kèm hình hình học → thay số cụ thể đang chạy → đối chiếu gần đúng/dự đoán với giá trị thật.

Hướng mở rộng sau này (ứng viên, chưa chốt thứ tự): các hiện tượng khác mà Bình học tới, miễn là chúng có cấu trúc toán nhìn thấy được theo khuôn trên — ví dụ trường của điện tích điểm đặt cạnh trường monopole để so cấu trúc, hạt mang điện chuyển động trong trường monopole, hay hai miền Wu–Yang. Phạm vi v0.1 không đổi: vẫn chỉ một monopole trong chân không, phần mở rộng để dành cho các giai đoạn sau của dự án.
