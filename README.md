# chargeresponse-lab

Phân tích số liệu trong abstract của *Charge response and the choice of
learning variables in half-filled Hubbard chains* (Victor Zhang,
[arXiv:2612.44135](https://arxiv.org/abs/2612.44135), nộp 28/12/2026) bằng
phân số chính xác. Chỉ đọc abstract chính thức nên repo này **không** tái lập
thí nghiệm exact-diagonalization gốc; nó kiểm tra những gì các con số trong
abstract tự chúng hàm ý, và ghi rõ chỗ abstract không nêu.

## Bài toán gốc

Nên khớp trực tiếp phiếm hàm mật độ, hay học năng lượng nền như hàm lõm của
thế năng ngoài rồi lấy liên hợp? So sánh trên 115.328 ví dụ
exact-diagonalization từ chuỗi Hubbard mở 6–10 site. Với chuẩn hóa vô hướng,
mạng thế năng lõm cho lỗi năng lượng nền trung bình nhỏ hơn mạng mật độ có
dấu ở cả 27 ô tham số khi có 32 thế năng huấn luyện, và ở 7 ô khi có 512.
Khai triển liên kết mạnh cho một Laplacian đường trọng số spin quyết định đáp
ứng điện tích bậc dẫn đầu; dùng căn bậc hai và nghịch đảo căn bậc hai của nó
để biến đổi biến liên hợp làm đổi thứ hạng ở liên kết mạnh. Tại 10 site,
U/t = 12, disorder half-width 2t, biến đổi giảm lỗi mạng mật độ lồi từ 43,0
xuống 27,5 (đơn vị 10⁻⁶t) ở 1.024 mẫu; trên dữ liệu độc lập với trần vòng lặp
gấp đôi, giảm 18,2 → 13,2, và khoảng cách gốc giữa hai mô hình signed co còn
0,3. Độ cảm cục bộ đầy đủ dự đoán năng lượng thu được khi tối ưu dual đã học
chính xác hơn nhiều so với xấp xỉ vô hướng.

## Phát hiện

- **Lợi thế lõm là lợi thế ít dữ liệu, và nó đảo chiều.** Dữ liệu tăng 16 lần
  (32 → 512 thế năng) thì tỉ lệ thắng rơi 27/27 (100%) xuống 7/27 (~25,9%),
  mất đúng 20/27 ≈ 74,1 điểm phần trăm. Sign-test đồ chơi (các ô không độc
  lập): 27/27 cho p = 2⁻²⁷ ≈ 7,5×10⁻⁹, nhưng 7/27 cũng lệch khỏi đồng xu
  theo hướng ngược, P(X ≤ 7) ≈ 0,0096. Đọc đúng: tính lõm giúp khi mẫu ít;
  khi mẫu nhiều, mạng mật độ có dấu thắng đa số ô. Abstract không nêu độ lớn
  lỗi từng ô ở hai mức dữ liệu nên không biết thắng/thua sâu cỡ nào.
- **Biến đổi Laplacian giảm lỗi thật nhưng gain co lại khi trần vòng lặp
  tăng.** 43,0 → 27,5 là giảm đúng 31/86 ≈ 36,0%; trên dữ liệu độc lập với
  trần gấp đôi, 18,2 → 13,2 là giảm 25/91 ≈ 27,5%. Gain tuyệt đối co từ 15,5
  xuống 5,0, tức co 21/31 ≈ 67,7% — một phần "gain" ban đầu là tối ưu chưa
  tới nơi chứ không phải biểu diễn.
- **Chính baseline giảm nhiều hơn toàn bộ gain biến đổi.** Khi gấp đôi trần,
  baseline tự đi 43,0 → 18,2 (giảm 124/215 ≈ 57,7%), lớn hơn mức giảm 15,5 mà
  biến đổi mang lại ở trần cũ. Thứ tự ưu tiên thực tế: tăng ngân sách tối ưu
  trước, đổi biểu diễn sau — đúng thông điệp "tách lợi ích của tính lõm trong
  tối ưu khỏi lợi ích chọn biểu diễn" của bài, nhưng số liệu cho thấy vế tối
  ưu nặng hơn.
- **Khoảng cách signed 0,3 dưới trần gấp đôi chỉ bằng 1/44 ≈ 2,3% lỗi sau
  biến đổi (13,2).** Hai mô hình signed gần như hòa khi tối ưu đủ lâu; abstract
  không nêu khoảng cách này ở trần gốc nên không đo được nó co bao nhiêu.
- **Census không chia đều được.** 115.328 ví dụ trên 5 kích thước chuỗi
  (6–10 site) cho 115328/5 không nguyên, nên phân phối theo kích thước không
  đều hoặc không chia theo kích thước — abstract không nêu. Lỗi mỗi site tại
  điểm báo cáo: 4,3 → 2,75 (10⁻⁶t). U gấp 3 lần bề rộng disorder (12t so với
  4t), đúng chế độ liên kết mạnh mà khai triển nhắm tới.
- **Chưa suy được từ abstract:** lỗi tuyệt đối từng ô ở 32/512 thế năng, kiến
  trúc và số tham số hai mạng, seed/khoảng tin cậy, số liệu độ chính xác dự
  đoán của độ cảm cục bộ so với xấp xỉ vô hướng ("chính xác hơn nhiều" không
  kèm số), và chi phí tính Laplacian đường trọng số spin.

## Chạy

```bash
python3 -m unittest test_chargeresponse_lab.py -v   # 8 test
python3 benchmark.py                               # in 3 bảng census
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

---

*English summary: exact-fraction audit of the numbers in arXiv:2612.44135's
abstract. The concave potential network's win rate collapses from 27/27 cells
at 32 training potentials to 7/27 at 512 (16x data), so concavity is a
low-data advantage that reverses. The spin-weighted path-Laplacian transform
cuts convex density-network error 43.0 -> 27.5 (x10^-6 t, -36.0%) at 1,024
samples, but under a doubled iteration cap on independent data the gain
shrinks to 18.2 -> 13.2 (-27.5%, absolute gain down 67.7%), while the baseline
itself drops 57.7% from the larger cap alone — optimization budget outweighs
representation at this operating point. Abstract only; no reproduction of the
exact-diagonalization experiments.*
