# Chốt đơn vị Dirac cho v0.1 — đã chốt SI–weber

*Which definition of the Dirac unit should the app use?*

Trạng thái: đã chốt quy ước SI–weber, ghi trong mục "Quyết định đã khóa" của `AGENTS.md`; file này đồng bộ lại ngày 2026-12-10 sau khi Gemini rà soát hồ sơ và chỉ ra chỗ lệch. Phần bảng đối chiếu bên dưới giữ làm hồ sơ lý do chọn; kết luận nằm ở mục cuối.

## Vì sao cùng một monopole lại có hai con số khác nhau

Vật lý không đổi, chỉ cách đặt đơn vị đổi. Với $1\,g_D$ tại $r = 1\,\text{nm}$, quy ước Gauss cho $B \approx 329\,\text{T}$, còn quy ước SI cho $B \approx 165\,\text{T}$. Chênh lệch đúng một thừa số 2, không phải một sai số nhỏ, nên không thể sao chép con số từ prototype sang app SI mà không ghi rõ quy ước đi kèm.

## Ba quy ước thường gặp

| Quy ước | $g_D$ (với $n=1$) | Công thức $B$ | $B$ tại $1\,\text{nm}$ |
|---|---|---|---|
| SI, weber (Wb) — đề xuất | $g_D = h/2e \approx 2{,}07\times10^{-15}\,\text{Wb}$ | $B = g/(4\pi r^2)$ | $\approx 165\,\text{T}$ |
| SI, ampere-mét (A·m) | $g_D \approx 1{,}65\times10^{-9}\,\text{A·m}$ | $B = (\mu_0/4\pi)\, g/r^2$ | $\approx 165\,\text{T}$ |
| Gauss (CGS) | $g_D = 68{,}5\,e \approx 3{,}29\times10^{-8}\,\text{statC}$ | $B = g/r^2$ | $\approx 329\,\text{T}$ |

Hai dòng SI cho cùng một $B$, chỉ khác đơn vị của $g$; quan hệ giữa chúng là $g_{\text{Wb}} = \mu_0\, g_{\text{A·m}}$. Dòng Gauss là nguồn của con số 330 T trong prototype, vì ở đó không có thừa số $4\pi$ trong công thức $B$.

## Điều kiện lượng tử hoá Dirac, viết theo từng quy ước

Ở quy ước SI–weber, điều kiện viết gọn là $eg = nh/2$, với $e$ là điện tích nguyên tố và $n$ nguyên. Ở quy ước Gauss / đơn vị tự nhiên, dạng quen thuộc là $eg = n\hbar/2$, và MoEDAL ghi $g_D = \hbar c/2e = 68{,}5\,e$. Hai dạng này không mâu thuẫn nhau; chúng chỉ khác nhau ở hệ đơn vị và ở cách $2\pi$ được hấp thụ vào định nghĩa của $g$.

## Đề xuất, Bình tự quyết

Mình đề xuất quy ước SI–weber cho v0.1, vì hằng số trong Python đều dùng SI, công thức $B = g/(4\pi r^2)$ song song với $E = q/(4\pi\varepsilon_0 r^2)$, và thông lượng qua mặt cầu bao quanh monopole bằng đúng $g$, tức $\Phi = 2{,}07\times10^{-15}\,\text{Wb}$ với $1\,g_D$. Nếu Bình thích giữ con số 330 T của prototype thì phải chọn quy ước Gauss và dùng nhất quán $B = g/r^2$ trong toàn bộ app, kể cả phần kiểm tra.

## Giá trị kiểm tra cho hàm $B$ của Bình (quy ước SI–weber, $1\,g_D$)

Các số này để Bình đối chiếu với hàm thuần mình tự viết, không phải để chép vào code trước khi tự tính:

| $r$ | $B$ |
|---|---|
| $1\,\text{nm}$ | $\approx 165\,\text{T}$ |
| $2\,\text{nm}$ | $\approx 41{,}1\,\text{T}$ |
| $10\,\text{nm}$ | $\approx 1{,}65\,\text{T}$ |
| $100\,\text{nm}$ | $\approx 16{,}5\,\text{mT}$ |
| $1\,\mu\text{m}$ | $\approx 0{,}165\,\text{mT}$ |

Ba phép kiểm tra đi kèm: tăng gấp đôi $r$ thì $B$ còn một phần tư; thông lượng $4\pi r^2 B$ luôn bằng $2{,}07\times10^{-15}\,\text{Wb}$ dù đổi $r$; và $B$ phân kỳ khi $r \to 0$, nên trong app cần một giới hạn dưới cho $r$ hoặc một cách xử lý riêng tại điểm đặt monopole, thay vì để hàm chia cho 0.

## Đã chốt (đồng bộ 2026-12-10)

- Quy ước đã chọn: SI–weber (Wb).
- $g_D$ trong app (giá trị + đơn vị): $g_D = h/2e \approx 2{,}07\times10^{-15}\,\text{Wb}$ với $n=1$; monopole tổng quát $g = n\,g_D$. Điều kiện lượng tử hoá viết là $eg = nh/2$.
- Công thức $B$ dùng trong code: $B = g/(4\pi r^2)$, hướng tâm; thông lượng qua mặt cầu bao quanh monopole bằng đúng $g$.
- Ghi chú đặt cạnh hằng số trong code, để sau này không nhầm với prototype: "SI–weber: $1\,g_D$ cho $B \approx 165\,\text{T}$ tại $1\,\text{nm}$; con số 330 T của prototype thuộc quy ước Gauss, không dùng ở đây."

Nguồn đối chiếu: MoEDAL, “The search for the magnetic monopole” (https://moedal.web.cern.ch/node/512) ghi $g = n\hbar c/2e = ng_D$, $g_D = 68{,}5\,e$; và bài tổng quan về điều kiện Dirac trên Eur. Phys. J. C (https://link.springer.com/article/10.1140/epjc/s10052-023-11684-8) ghi $qg = n\hbar/2$. Các con số $B$ trong bảng trên do mình tính lại từ $h = 6{,}62607015\times10^{-34}\,\text{J·s}$ và $e = 1{,}602176634\times10^{-19}\,\text{C}$.
