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

## Thông tin repo đã kiểm tra (2026-11-11)

Repo công khai, tạo 2026-10-13, phiên bản mới nhất lúc kiểm tra là 0.5.0, có bản cho Windows, Linux và macOS Apple Silicon. Nguồn kiểm tra: trang repo https://github.com/Lightminedust/genesis-releases và README trong đó.
