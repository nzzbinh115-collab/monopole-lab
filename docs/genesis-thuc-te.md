# Genesis thật sự có gì để học — kiểm tra lại repo ngày 2026-11-11

*Bình gửi link https://github.com/Lightminedust/genesis-releases làm cảm hứng giao diện/tổ chức cho app monopole. Ghi chú này kiểm tra lại repo đó trực tiếp, để khỏi mất công tìm thứ không có ở đó.*

## Kết quả kiểm tra

Repo này chỉ chứa bản phát hành (releases), không chứa mã nguồn. README ghi rõ đây là phần mềm độc quyền (proprietary): được cài và dùng miễn phí, nhưng không được bán, phân phối lại hay sửa đổi; "source repository is maintained separately" — kho mã nguồn nằm riêng, không phải repo này.

Vì vậy không thể mở code Genesis ra xem họ tách engine khỏi giao diện như thế nào. Phần học được chỉ là những gì quan sát được từ bên ngoài và từ README: một Python physics engine chạy phía dưới, Java và Python engine được đóng gói sẵn nên không cần cài riêng, giao diện có sân khấu mô phỏng ở giữa, thông số chỉnh được xung quanh, trường/lực hiện trực tiếp và có báo cáo kèm phép tính đằng sau hiện tượng.

## Hai điểm dễ nhầm cần tránh

Thứ nhất, đừng nhầm Genesis này với một dự án khác cùng tên là Genesis-Embodied-AI / genesis-world, một engine vật lý cho robotics, mã nguồn mở Apache 2.0. Hai dự án không liên quan nhau; kết quả tìm kiếm trên mạng rất dễ trộn lẫn chúng.

Thứ hai, câu "Nothing is scripted. A Python physics engine moves time forward..." là mô tả trong README của Genesis, không phải một cấu trúc code đã kiểm chứng được. Dùng nó làm nguyên tắc tổ chức thì được — lõi vật lý thuần, không biết gì về nút bấm hay canvas — nhưng đừng coi đó là bằng chứng về cách Genesis viết code bên trong.

## Vậy Bình học được gì từ Genesis cho v0.1

Chỉ ba thứ, đều ở mức quan sát được: bố cục sân khấu ở giữa + panel thông số + số liệu/báo cáo bên cạnh; nguyên tắc lõi vật lý chạy độc lập với giao diện, kiểm tra được bằng số mà không cần mở giao diện; và cách đóng gói cuối cùng cho Windows/Linux/macOS để người dùng chỉ cần tải về chạy, không cần cài Python riêng — nhưng đó là chuyện của giai đoạn đóng gói sau này, không phải v0.1.

## Quan sát trực tiếp Genesis bằng cua-driver — thí nghiệm tối 2026-11-23

*Neon (Gemini 4 Neon trong Antigravity) lái app Genesis - Atomic Simulator trên máy của Bình qua cua-driver, theo khung đã chốt trước: tối đa 15 thao tác, chỉ quan sát và điều hướng, không lưu, không đổi cài đặt, gặp hộp thoại xác nhận thì dừng. Thực tế dùng 14 thao tác và trả giao diện về đúng trạng thái ban đầu (Atom + tab Orbital). Ghi chú này giữ lại kết luận kỹ thuật và phần quan sát giao diện, vì cả hai đều dùng được cho monopole-lab.*

### Kết luận kỹ thuật: cua-driver với app JavaFX

- Ảnh chụp màn hình thấy 100% giao diện, kể cả khi cửa sổ chạy nền.
- Cây UIA (cây trợ năng của Windows) mù hoàn toàn ở mọi vùng vẽ bằng canvas JavaFX: sân khấu mô phỏng ở giữa, các thẻ overlay trên sân khấu, toàn bộ đồ thị ở panel phải (cả ba tab Orbital, Light, Nucleus), và chuỗi phân rã ở thanh đáy. Hệ quả: số liệu nằm trong đồ thị không đọc trực tiếp bằng máy được, chỉ nhìn qua ảnh chụp.
- Vùng đọc được qua UIA là các control chuẩn của JavaFX: thanh thông số trên cùng, thanh điều khiển sân khấu và thanh thời gian ở đáy, các tab, nội dung chữ của JOURNAL; riêng tab Nucleus đọc được trọn văn bản vì nó là ScrollPane + Text chuẩn.
- Bẫy timeout: để mặc định 1000 ms thì UIA trả về 0 phần tử vì JavaFX phản hồi chậm, nâng lên 5000 ms mới đọc được 43–47 phần tử. Kết luận “cây UIA trống” ở mức mặc định là kết luận sai.
- Bấm được cả hai đường ở chế độ nền, không cướp focus: theo element_token của UIA, và theo toạ độ pixel (PostMessage) lên thẳng vùng canvas — đã thử mở bảng SHELLS · FILLING ORDER · SPINS nằm trên canvas và đóng lại bình thường.

Kết luận giữ nguyên từ vòng kiểm chứng trước: việc cần nhìn cảm nhận thị giác thì ảnh chụp là đủ. Chỗ cua-driver hơn agent-desktop là đọc được cây UIA của các control chuẩn và bấm nền theo pixel, chứ không phải “nhìn” tốt hơn.

### Quan sát giao diện Genesis: phần học được và phần cần tránh

Học được: bố cục ba vùng rất rõ — thanh thông số ngang trên cùng, sân khấu tối ở giữa làm vật thể nổi hẳn lên, panel phải chia hai tầng (đồ thị/mô hình ở trên, nhật ký sự kiện JOURNAL ở dưới), thanh thời gian nằm riêng ở đáy.

Cần tránh, đều là lỗi trình bày thấy tận mắt:

- Chữ bị cắt đuôi ngay ở khổ cửa sổ thường: “GENE...”, “Fire a phot...”, “Laborator...”, “SIMULATED T...”.
- Nhãn đồ thị chồng lên nhau khi dày: các mức năng lượng gần nhau ở tab Light (−46.2, 5d, 6p) và các nhãn orbital ở chế độ Scale gap bị đè chữ.
- Trộn hai thứ tiếng trong cùng một tab: tab Nucleus lẫn Pháp–Anh (“Radioactif · demi-vie...” xen “probability per second...”).

## Thông tin repo đã kiểm tra (2026-11-11)

Repo công khai, tạo 2026-10-13, phiên bản mới nhất lúc kiểm tra là 0.5.0, có bản cho Windows, Linux và macOS Apple Silicon. Nguồn kiểm tra: trang repo https://github.com/Lightminedust/genesis-releases và README trong đó.
