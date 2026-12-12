# Chốt đơn vị Dirac cho v0.1 — đã chốt SI–weber

*Which definition of the Dirac unit should the app use?*

Trạng thái: đã chốt quy ước SI–weber, ghi trong mục "Quyết định đã khóa" của `AGENTS.md`. Ngày 2026-12-12 hồ sơ được sửa một lỗi thừa số 2: g_D đúng là h/e, không phải h/2e (Claude phát hiện bảng tự mâu thuẫn, thư ký đối chiếu nguồn, Bình chốt sửa; chi tiết ở `docs/hoi-dong/003-g-dirac-thua-so-hai.md`).

## Vì sao cùng một monopole phải cho cùng một con số

Vật lý không đổi, chỉ cách đặt đơn vị đổi. Với $1\,g_D$ tại $r = 1\,\text{nm}$, mọi quy ước đều phải cho cùng một trường $B \approx 329\,\text{T}$. Đây là phép kiểm tra chéo quan trọng nhất của file này: nếu hai quy ước cho hai con số khác nhau cho cùng một monopole thì một trong hai định nghĩa $g_D$ đã sai. Hồ sơ trước 2026-12-12 từng ghi SI–weber cho 165 T, lệch đúng thừa số 2 so với Gauss, vì đã lẫn $h/e$ với $h/2e$.

## Ba quy ước thường gặp

| Quy ước | $g_D$ (với $n=1$) | Công thức $B$ | $B$ tại $1\,\text{nm}$ |
|---|---|---|---|
| SI, weber (Wb) — đã chốt | $g_D = h/e \approx 4{,}14\times10^{-15}\,\text{Wb}$ | $B = g/(4\pi r^2)$ | $\approx 329\,\text{T}$ |
| SI, ampere-mét (A·m) | $g_D \approx 3{,}29\times10^{-9}\,\text{A·m}$ | $B = (\mu_0/4\pi)\, g/r^2$ | $\approx 329\,\text{T}$ |
| Gauss (CGS) | $g_D = 68{,}5\,e \approx 3{,}29\times10^{-8}\,\text{statC}$ | $B = g/r^2$ | $\approx 329\,\text{T}$ |

Hai dòng SI cho cùng một $B$, chỉ khác đơn vị của $g$; quan hệ giữa chúng là $g_{\text{Wb}} = \mu_0\, g_{\text{A·m}}$. Con số 330 T của prototype thuộc quy ước Gauss và, sau khi sửa lỗi thừa số 2, cũng là con số đúng của SI–weber cho cùng monopole $1\,g_D$.

## Điều kiện lượng tử hoá Dirac, viết theo từng quy ước

Ở quy ước SI–weber, điều kiện là $eg = nh$, với $e$ là điện tích nguyên tố và $n$ nguyên, nên từ tích nhỏ nhất là $g_D = h/e$. Ở quy ước Gauss / đơn vị tự nhiên, dạng quen thuộc là $eg = n\hbar c/2$, và MoEDAL ghi $g_D = \hbar c/2e = 68{,}5\,e$. Hai dạng này là cùng một điều kiện vật lý viết trong hai hệ đơn vị.

Cảnh báo lẫn hằng số: $h/2e \approx 2{,}07\times10^{-15}\,\text{Wb}$ là lượng tử từ thông trong siêu dẫn $\Phi_0$, xuất hiện vì cặp Cooper mang điện tích $2e$. Nó không phải $g_D$. Hồ sơ đã lẫn hai hằng số này một lần; đừng lẫn lại.

## Vì sao chọn SI–weber

Hằng số trong Python đều dùng SI, công thức $B = g/(4\pi r^2)$ song song với $E = q/(4\pi\varepsilon_0 r^2)$, và thông lượng qua mặt cầu bao quanh monopole bằng đúng $g$, tức $\Phi = 4{,}14\times10^{-15}\,\text{Wb}$ với $1\,g_D$.

## Giá trị kiểm tra cho hàm $B$ của Bình (quy ước SI–weber, $1\,g_D$)

Các số này để Bình đối chiếu với hàm thuần mình tự viết, không phải để chép vào code trước khi tự tính:

| $r$ | $B$ |
|---|---|
| $1\,\text{nm}$ | $\approx 329\,\text{T}$ |
| $2\,\text{nm}$ | $\approx 82{,}3\,\text{T}$ |
| $10\,\text{nm}$ | $\approx 3{,}29\,\text{T}$ |
| $100\,\text{nm}$ | $\approx 32{,}9\,\text{mT}$ |
| $1\,\mu\text{m}$ | $\approx 0{,}329\,\text{mT}$ |

Ba phép kiểm tra đi kèm: tăng gấp đôi $r$ thì $B$ còn một phần tư; thông lượng $4\pi r^2 B$ luôn bằng $4{,}14\times10^{-15}\,\text{Wb}$ dù đổi $r$; và $B$ phân kỳ khi $r \to 0$, nên trong app cần một giới hạn dưới cho $r$ hoặc một cách xử lý riêng tại điểm đặt monopole, thay vì để hàm chia cho 0.

## Đã chốt (sửa lỗi thừa số 2 ngày 2026-12-12)

- Quy ước đã chọn: SI–weber (Wb).
- $g_D$ trong app (giá trị + đơn vị): $g_D = h/e \approx 4{,}14\times10^{-15}\,\text{Wb}$ với $n=1$; monopole tổng quát $g = n\,g_D$. Điều kiện lượng tử hoá viết là $eg = nh$.
- Công thức $B$ dùng trong code: $B = g/(4\pi r^2)$, hướng tâm; thông lượng qua mặt cầu bao quanh monopole bằng đúng $g$.
- Ghi chú đặt cạnh hằng số trong code: "SI–weber: $g_D = h/e$, $1\,g_D$ cho $B \approx 329\,\text{T}$ tại $1\,\text{nm}$. Đừng lẫn $h/2e$, đó là lượng tử từ thông siêu dẫn."

Nguồn đối chiếu: MoEDAL, "The search for the magnetic monopole" (https://moedal.web.cern.ch/node/512) ghi $g = n\hbar c/2e = ng_D$, $g_D = 68{,}5\,e$; Wikipedia, "Magnetic monopole" (https://en.wikipedia.org/wiki/Magnetic_monopole), bảng điều kiện lượng tử hoá theo hệ đơn vị, SI–weber là $eg/(2\pi\hbar)$ nguyên; bài arXiv:1701.00592 ghi điều kiện Dirac là $qm_0 = nh$ trong SI và $4\pi qm_0 = nhc$ trong hệ Gauss. Các con số $B$ trong bảng trên do thư ký tính lại từ $h = 6{,}62607015\times10^{-34}\,\text{J·s}$ và $e = 1{,}602176634\times10^{-19}\,\text{C}$.
