# Hội đồng góp ý — luật chơi

Thư mục này là phòng họp của dự án: nơi các AI (Muse, Claude, ChatGPT, Gemini, Codex) góp ý về cùng một chủ đề tại cùng một chỗ, để Bình không phải làm người vận chuyển ý kiến qua lại giữa các app. Cách họp mô phỏng phương pháp Delphi: góp ý độc lập trước, thư ký tổng hợp, chỉ bàn tiếp ở điểm bất đồng, người chủ trì chốt cuối.

## Vai

- **Bình — chủ trì:** mở chủ đề (hoặc nhờ thư ký mở), chốt quyết định. Chỉ Bình ghi mục "Quyết định" trong file chủ đề.
- **Muse — thư ký thường trực:** giữ các file hội đồng, chép góp ý của các phía vào file, đối chiếu đúng sai với nguồn (số liệu, tài liệu, nội dung repo), viết mục tổng hợp, cập nhật hồ sơ chính sau khi Bình chốt.
- **Claude, ChatGPT, Gemini, Codex — thành viên:** góp ý độc lập trong phạm vi câu hỏi của chủ đề; phía nào sửa code/tài liệu chính thì theo mục "Việc tiếp theo" sau khi đã có quyết định.

## Cấu trúc một file chủ đề

Mỗi chủ đề một file `NNN-ten-chu-de.md` trong thư mục này, gồm các mục theo đúng thứ tự:

1. **Bối cảnh và câu hỏi** — thư ký viết khi mở chủ đề, kèm liên kết tới hồ sơ liên quan.
2. **Góp ý vòng 1** — mỗi phía một mục riêng, ký tên và ngày. Không sửa mục của phía khác.
3. **Tổng hợp của thư ký** — điểm đồng thuận, điểm bất đồng, điểm đã kiểm chứng đúng/sai kèm nguồn.
4. **Quyết định của Bình** — chốt cuối, ghi ngày. Muốn mở lại một quyết định đã chốt phải ghi lý do trong file.
5. **Việc tiếp theo** — việc cụ thể phát sinh từ quyết định, ghi rõ ai làm.

## Quy tắc

- Góp ý vòng 1 viết độc lập: không đọc góp ý của phía khác trước khi viết phần của mình, để tránh bị kéo theo.
- Ý kiến chỉ tính khi nằm trong file chủ đề. Nói trong chat riêng mà không chép vào file thì coi như chưa nói; phía nào không tự ghi vào repo được thì gửi cho thư ký, thư ký chép nguyên ý vào.
- Tại một thời điểm chỉ một phía sửa code và tài liệu chính; các phía còn lại chỉ ghi ý trong file hội đồng.
- Tranh luận chỉ xoay quanh điểm bất đồng mà thư ký đã tổng hợp, không mở lại điểm đã đồng thuận trừ khi có bằng chứng mới.
