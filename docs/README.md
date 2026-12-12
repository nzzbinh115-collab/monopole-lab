# Hồ sơ thiết kế — app mô phỏng đơn cực từ (monopole)

Thư mục này là bộ hồ sơ thiết kế của app desktop mô phỏng đơn cực từ (magnetic monopole): dự án cá nhân của Bình, sinh viên năm 2 Vật lý Kỹ thuật, làm từ từ trong những năm đại học để học Python và vật lý. Bình tự làm là chính; các AI (Muse, Claude, ChatGPT, Gemini, Codex) chỉ đồng hành góp ý, phản biện, soát vật lý/code — hồ sơ đặt ở repo này để mọi phía cùng đọc một nguồn, thay vì chuyển nội dung qua lại.

## Các file

- `thiet-ke-v0.1.md` — bản nháp thiết kế v0.1: một monopole trong chân không, chỉnh g, cực Bắc/Nam, vận tốc, vị trí ban đầu; các hiện tượng vật chất (ion hoá, vòng cảm ứng, Meissner, sắt từ, plasma/silicon) cố ý hoãn.
- `don-vi-dirac.md` — quy ước đơn vị điện tích từ (từ tích) đã chốt cho app: quy ước SI–weber, g_D = h/e ≈ 4,14×10⁻¹⁵ Wb, B = g/(4πr²), kèm ba phép kiểm tra.
- `cau-truc-toan.md` — ý thiết kế chốt ngày 21/11/2026: app phải hiện cả cấu trúc toán của hiện tượng (công thức tổng quát kèm hình, thay số cụ thể, đối chiếu gần đúng với giá trị thật), theo hai ảnh tham khảo kênh matheorems.
- `genesis-thuc-te.md` — ghi chú kiểm chứng về app Genesis (cảm hứng giao diện): repo của họ chỉ chứa bản phát hành, phần mềm độc quyền, mã nguồn giữ riêng; chỉ học được ở mức quan sát bên ngoài.
- `hoi-dong/` — phòng họp góp ý của các AI về dự án: `hoi-dong/README.md` là luật chơi, mỗi chủ đề bàn riêng một file (đang mở: `hoi-dong/001-cau-truc-toan.md` về khuôn cấu trúc toán, còn chờ chốt định nghĩa bước 3; `hoi-dong/002-nhip-hoc-va-code.md` về nhịp học và code, đã chốt nước code hàm B trước; `hoi-dong/003-g-dirac-thua-so-hai.md` về g_D trong hồ sơ sai thừa số 2, chờ chốt sửa).

## Ảnh tham khảo

Hai ảnh tham khảo được nhắc trong `cau-truc-toan.md` đã có trong thư mục này (Bình tải lên qua web GitHub ngày 21/11/2026, commit `877e926`): ảnh vi phân/Taylor là `Screenshot_2026-11-21-11-13-19-51_a23b203fd3aafc6dcb84e438dda678b6.jpg`, ảnh vectơ cơ sở/metric là `Screenshot_2026-11-19-18-21-40-83_a23b203fd3aafc6dcb84e438dda678b6.jpg`.

## Lưu ý tên gọi

Repo này là nơi chứa app thật. Nó khác với Space "Monopole Lab" trong Muse — đó chỉ là bản nguyên mẫu tham khảo giao diện, không phải app này.
