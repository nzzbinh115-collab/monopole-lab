# Chủ đề 001 — Lớp cấu trúc toán: hình dạng của khuôn và ví dụ thứ hai

- Mở ngày: 2026-11-21
- Trạng thái: ví dụ thứ hai đã chốt (Taylor); còn chờ Bình chốt định nghĩa bước 3

## Bối cảnh và câu hỏi

Bình chốt ngày 21/11/2026: cốt lõi của app là lớp cấu trúc toán (xem `docs/cau-truc-toan.md`), monopole chỉ là hiện tượng đầu tiên; mỗi hiện tượng đưa vào app đi qua một khuôn trình bày gồm công thức tổng quát kèm hình hình học → thay số cụ thể đang chạy → đối chiếu gần đúng với giá trị thật.

Hai câu hỏi của chủ đề:

1. Khuôn ba bước trên đã đúng hình dạng chưa, nhất là bước 3?
2. Ví dụ thứ hai để kiểm chứng khuôn nên là gì?

## Góp ý vòng 1

### Claude — 2026-11-21 (đọc trực tiếp repo rồi góp ý)

- Đồng ý với hướng Bình chốt: cái hấp dẫn ở hai ảnh matheorems là cách công thức, hình hình học và con số cụ thể đứng cạnh nhau, chứ không riêng monopole. Monopole làm hiện tượng đầu tiên là hợp lý vì Bình đã có sẵn nền (Dirac, thế vectơ, Wu–Yang).
- Đừng thiết kế "khuôn" trước khi có hai ví dụ. Hiện chỉ có một hiện tượng, mà khuôn trừu tượng rút ra từ một ví dụ thường sai hình dạng. Cách an toàn: làm monopole xong theo cách viết thẳng, rồi đến ví dụ thứ hai mới tách phần chung ra. Ví dụ thứ hai nên là chính ảnh tiếp tuyến/Taylor của matheorems, vì nó thuần toán, không có vật lý, nên thử được khuôn có thật sự tổng quát hay chỉ vừa với monopole.
- Bước 3 của khuôn ("đối chiếu gần đúng với giá trị thật") chỉ tự nhiên ở ảnh Taylor, vì ở đó có phép gần đúng. Với trường monopole không có gần đúng nào để đối chiếu; cách xử lý bằng thông lượng ở r và 2r hoặc khoảng cách tới số nguyên n gần nhất cho thấy bước 3 thật ra là "một phép kiểm tra", rộng hơn "gần đúng so với thật". Nên nới định nghĩa này sớm.
- Một mối nối hữu ích: ảnh vectơ cơ sở/metric chính là thứ nằm sau các hệ số hình học trong curl ở tọa độ cầu, chỗ Bình từng vướng; cơ sở và metric tại một điểm cho phép nhìn thấy chỗ đó.
- Lưu ý: hồ sơ giờ khoảng 16KB mà chưa có dòng code nào, còn mục tiêu của Bình là học Python. "Bước nhỏ đầu tiên" (hàm tính B) mới là việc tiếp theo thật. Claude đã tính lại nhanh số 165 T tại 1 nm thì khớp.

### Thư ký đối chiếu — Muse, 2026-11-21

- Điểm bước 3 là điểm bắt đúng nhất: đồng ý đổi cách định nghĩa bước 3 thành "một phép kiểm tra mà người xem tự chạy được". Ở Taylor phép kiểm tra là sai số gần đúng; ở monopole là các bất biến và tính nhất quán (thông lượng không đổi, tỉ số 1/r², khoảng cách tới số nguyên Dirac).
- Điểm trừu tượng hoá khuôn: đúng ở tầng code — chưa nên xây bộ máy dùng chung từ một ví dụ. Nhưng "khuôn" trong hồ sơ hiện tại mới là danh sách cách trình bày, chưa phải kiến trúc code; giữ nó làm ghi nhớ thì không tốn gì. Hiểu gọn: trình bày theo khuôn, code viết thẳng cho monopole trước, ví dụ thứ hai xong mới tách phần chung.
- Câu hỏi ví dụ thứ hai: thư ký nghiêng về ảnh Taylor. Nó thuần toán nên mới kiểm được khuôn có là khuôn cấu trúc toán hay chỉ là khuôn vật lý; nó nhỏ và làm được sớm; và nó là chính ảnh tham khảo Bình đã chọn. Hạt mang điện trong trường monopole nặng hơn, vẫn nằm trong vật lý và phải chờ mô-đun monopole, hợp làm ví dụ thứ ba.
- Mối nối metric với curl tọa độ cầu: đúng. Các hệ số hình học trong công thức curl/div ở tọa độ cong là căn của các thành phần metric (hệ số tỉ lệ h_i = √g_ii).
- Số 165 T tại 1 nm mà Claude tính lại khớp file `docs/don-vi-dirac.md` (quy ước SI–weber; con số 330 T thuộc quy ước Gauss). Hai phía đã tự đối chiếu nhau qua repo, đúng mục đích của hội đồng.

### Gemini — 2026-12-10 (đọc bản gộp hồ sơ; đã thấy góp ý của Claude trong file này nên không phải vòng độc lập)

- Đồng tình nới bước 3 thành "phép kiểm tra" và viết thẳng cho monopole trước, chưa trừu tượng hoá khuôn ở tầng code khi mới có một ví dụ.
- Ví dụ thứ hai: mặt phẳng tiếp tuyến/Taylor hợp để thử độ tổng quát của khuôn vì thuần toán và nhẹ; hạt mang điện trong trường monopole nặng hơn, phải chờ lõi monopole chạy ổn. Tuy vậy chưa cần vội triển khai ví dụ thứ hai, cứ để monopole có hình hài chạy được đã.
- Bắt được chỗ lệch giữa các file mà vòng trước chưa chỉ ra: `AGENTS.md` ghi SI–weber là quyết định đã khóa nhưng `docs/don-vi-dirac.md` vẫn để trống mục điền chốt và `docs/thiet-ke-v0.1.md` vẫn liệt kê đơn vị là chưa chốt, dùng công thức hệ A·m ở đoạn 330 T; hai câu hỏi hạt dò và 2D/3D cũng chưa có trong `AGENTS.md`. Thư ký đã đối chiếu khớp file thật và đồng bộ trong cùng mẻ đẩy ngày 2026-12-10.
- Rủi ro lớn nhất hiện tại là thiết kế dày hơn thực hành: hồ sơ, luật nhà, quy trình hội đồng đã tròn trịa nhưng repo chưa có dòng code nào. Bước tiếp theo vẫn là hàm Python thuần tính B với ba phép kiểm tra (1/r², thông lượng không đổi, chặn chia cho 0 khi r → 0).
- Gợi ý thực tế: thiết bị chính của Bình là điện thoại (Surface 3 lag), nên hàm B đầu tiên có thể viết và kiểm tra trên Google Colab hoặc trình chạy Python nhẹ trên điện thoại trước, chạy đúng rồi mới đưa vào repo, thay vì chờ ngồi máy Windows theo đường dẫn local trong `AGENTS.md`.

## Tổng hợp của thư ký

- Đồng thuận: hướng cấu trúc toán là cốt lõi; monopole là hiện tượng đầu tiên; chưa trừu tượng hoá code khi mới có một ví dụ; mối nối metric ↔ hệ số hình học trong curl tọa độ cầu là đúng và đáng giữ.
- Bất đồng nhẹ, đã hoà giải ở trên: phạm vi áp dụng của cảnh báo "đừng thiết kế khuôn sớm" — áp dụng cho code, không áp dụng cho danh sách trình bày trong hồ sơ.
- Chưa chốt: định nghĩa bước 3 (xem mục dưới). Ví dụ thứ hai đã chốt là Taylor.
- Gemini (2026-12-10) đồng tình với cả hai hướng trên, nhưng vì đọc bản gộp có sẵn góp ý của Claude nên đây là xác nhận sau khi thấy bài, không phải hội tụ độc lập; giá trị mới của Gemini nằm ở chỗ lệch file và gợi ý Colab/điện thoại.

## Quyết định của Bình

- [ ] Bước 3: đổi tên/định nghĩa thành "phép kiểm tra" như thư ký đề xuất ở trên. (Claude, thư ký và Gemini đều đồng tình; chờ Bình chốt.)
- [x] Ví dụ thứ hai: ảnh Taylor thuần toán. Bình chọn ngày 2026-11-24 khi trao đổi với Claude ("mình chọn A"), thư ký ghi vào file này ngày 2026-12-10 nên quyết định chính thức từ đây. Thời điểm triển khai để sau khi monopole chạy được, theo lưu ý của Gemini.

## Việc tiếp theo

- Sau khi Bình chốt bước 3: thư ký cập nhật định nghĩa khuôn trong `docs/cau-truc-toan.md` cho khớp quyết định, rồi đóng chủ đề này.
