# monopole-lab — luật nhà cho agent

## Dự án là gì

App desktop mô phỏng đơn cực từ (magnetic monopole): dự án cá nhân của Bình (sinh viên năm 2 Vật lý Kỹ thuật, CTU), làm từ từ trong những năm đại học để học Python và vật lý. Không deadline — rảnh thì chạm một chút. Bình tự làm là chính; các AI chỉ đồng hành: góp ý thiết kế, phản biện, soát vật lý/code, gỡ rối — giữ phần tự làm và tự quyết cho Bình.

Mục đích theo lời Bình (11/12/2026): app vừa là sân tập Python từ từ, vừa là nơi diễn đạt cấu trúc toán cho những gì đã nắm, monopole chỉ là hiện tượng mở màn. Không có cổng kiểm tra "đã nắm" trước khi code: trong phạm vi đã khoá, Bình code tự do, không cần tự hỏi mình đã nắm chưa. Chỗ duy nhất cần trung thực là dòng chữ giải thích trong lớp cấu trúc toán: chỉ khẳng định những gì Bình thực sự giải thích được, phần còn lại ghi thẳng là "giả định" hoặc "đang học" (như Dirac ở v0.1). Code chạy đúng không tự nó chứng minh đã hiểu; điều đó Bình tự nhận ra khi cần, không ai kiểm tra thay (chi tiết: `docs/hoi-dong/002-nhip-hoc-va-code.md`).

Hồ sơ thiết kế nằm trong `docs/` (`docs/README.md` là mục lục). Trước khi làm bất cứ việc gì trong repo này, đọc `docs/README.md` và file hồ sơ liên quan.

## Quyết định đã khóa

- **Phạm vi v0.1** (`docs/thiet-ke-v0.1.md`): một monopole trong chân không — chỉnh g, cực Bắc/Nam, vận tốc, vị trí ban đầu. Các hiện tượng vật chất (ion hoá, vòng cảm ứng, Meissner, sắt từ, plasma/silicon) cố ý hoãn, không tự mở rộng.
- **Đơn vị** (`docs/don-vi-dirac.md`): quy ước SI–weber cho điện tích từ (từ tích), g_D = h/e ≈ 4,14×10⁻¹⁵ Wb, B = g/(4πr²). Đừng lẫn h/2e, đó là lượng tử từ thông siêu dẫn (lỗi thừa số 2 đã sửa 2026-12-12, xem `docs/hoi-dong/003-g-dirac-thua-so-hai.md`).
- **Cốt lõi thiết kế** (`docs/cau-truc-toan.md`, chốt 21/11/2026): app phải hiện cả cấu trúc toán của hiện tượng — công thức tổng quát kèm hình hình học, thay số cụ thể đang chạy, đối chiếu gần đúng với giá trị thật. Lớp cấu trúc toán là khuôn dùng lại được cho hiện tượng khác (ứng viên: trường điện tích điểm so với monopole, hạt mang điện trong trường monopole, Wu–Yang); monopole là hiện tượng đầu tiên.
- **Genesis** (`docs/genesis-thuc-te.md`) chỉ là cảm hứng giao diện ở mức quan sát bên ngoài — phần mềm độc quyền, không có mã nguồn để tham khảo hay sao chép.
- **Ví dụ thứ hai kiểm khuôn cấu trúc toán**: ảnh Taylor/mặt phẳng tiếp tuyến thuần toán (Bình chọn 24/11/2026, ghi chính thức trong `docs/hoi-dong/001-cau-truc-toan.md` ngày 10/12/2026). Triển khai sau khi monopole chạy được; hạt mang điện trong trường monopole để làm ứng viên ví dụ thứ ba.
- **Giao diện đầu tiên** (`docs/thiet-ke-v0.1.md`, quyết định 3, Bình chốt 13/12/2026): chọn **3D xoay được** ngay từ đầu (không hạ xuống 2D theo đề xuất cũ).

## Quyết định đang chờ Bình chốt

- Bước 3 của khuôn cấu trúc toán: đổi "đối chiếu gần đúng với giá trị thật" thành "phép kiểm tra", và viết monopole thẳng trước khi trừu tượng hoá khuôn code (đề xuất của Claude, 21/11/2026; Muse và Gemini đồng tình). Thuộc chủ đề đang mở trong `docs/hoi-dong/001-cau-truc-toan.md` — không tự quyết thay Bình.
- V0.1 có thêm hạt mang điện làm đầu dò hay chỉ vẽ trường và quỹ đạo (`docs/thiet-ke-v0.1.md`, quyết định 1).

## Hội đồng góp ý

`docs/hoi-dong/` là phòng họp của dự án theo mẫu Delphi; luật chơi đầy đủ ở `docs/hoi-dong/README.md` (Bình chủ trì chốt, Muse làm thư ký thường trực, các AI khác góp ý độc lập). Ý kiến chỉ tính khi nằm trong file chủ đề; không sửa mục góp ý của phía khác.

## Quy trình làm việc qua repo

- Mọi plan, báo cáo, bản rà soát đều ghi thành file trong repo (`docs/`, hoặc `docs/hoi-dong/` khi là chủ đề hội đồng), không để trong thư mục riêng của tool.
- Mọi đợt làm việc kết thúc bằng commit + push lên `main`; báo cáo phải ghi rõ mã commit. Báo cáo không nhắc commit/push thì coi như chưa xong.
- Không mở rộng phạm vi ngoài hồ sơ đã khóa khi chưa có quyết định của Bình ghi trong repo.

## An toàn dữ liệu

- Chỉ làm việc trong bản clone tại `C:\Users\Binhf\Documents\projects\monopole-lab`. Không làm trong thư mục mặc định của tool (scratch của Antigravity, thư mục theo ngày của Codex).
- Không xóa thư mục hay bản sao nào khi chưa kiểm tra git sạch và đã push hết; xóa là quyết định của Bình.
- Không đưa bí mật (token, mật khẩu) vào repo.
