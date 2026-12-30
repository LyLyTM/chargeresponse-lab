"""Phân tích số liệu abstract arXiv:2612.44135 bằng phân số chính xác.

Chỉ đọc abstract chính thức (Victor Zhang, nộp 28/12/2026) nên không tái lập
thí nghiệm exact-diagonalization gốc. Mọi tỉ lệ dưới đây suy trực tiếp từ các
con số abstract công bố; chỗ abstract không nêu được ghi rõ là không suy được.
"""
from fractions import Fraction
from math import comb

EXAMPLES = 115_328          # ví dụ exact-diagonalization
SITES = (6, 7, 8, 9, 10)    # chuỗi Hubbard mở, half-filled
CELLS = 27                  # ô tham số
WINS_AT_32 = 27             # mạng thế năng lõm thắng ở 32 thế năng huấn luyện
WINS_AT_512 = 7             # ... và ở 512 thế năng
ERR_BEFORE = Fraction(430, 10)      # 43.0 (10^-6 t), 10 site, U/t=12,
ERR_AFTER = Fraction(275, 10)       # disorder half-width 2t, 1.024 mẫu
ERR_BEFORE_CAP = Fraction(182, 10)  # dữ liệu độc lập, trần vòng lặp gấp đôi
ERR_AFTER_CAP = Fraction(132, 10)
SIGNED_GAP_CAP = Fraction(3, 10)    # khoảng cách hai mô hình signed dưới trần


def win_rate(wins: int) -> Fraction:
    return Fraction(wins, CELLS)


def sign_test_p_le(k: int, n: int = CELLS) -> float:
    """P(X <= k) với X ~ Binomial(n, 1/2) — đồ chơi, các ô không độc lập."""
    return sum(comb(n, i) for i in range(k + 1)) / 2**n


def relative_reduction(before: Fraction, after: Fraction) -> Fraction:
    return (before - after) / before


def census() -> dict:
    return {
        "examples_per_site_size_if_uniform": Fraction(EXAMPLES, len(SITES)),
        "examples_divisible_by_32": EXAMPLES % 32 == 0,
        "win_rate_32": win_rate(WINS_AT_32),
        "win_rate_512": win_rate(WINS_AT_512),
        "win_rate_drop_pp": win_rate(WINS_AT_32) - win_rate(WINS_AT_512),
        "data_growth_32_to_512": Fraction(512, 32),
        "err_reduction_1024": relative_reduction(ERR_BEFORE, ERR_AFTER),
        "err_reduction_cap": relative_reduction(ERR_BEFORE_CAP, ERR_AFTER_CAP),
        "baseline_drop_under_cap": relative_reduction(ERR_BEFORE, ERR_BEFORE_CAP),
        "gain_shrink": relative_reduction(
            ERR_BEFORE - ERR_AFTER, ERR_BEFORE_CAP - ERR_AFTER_CAP
        ),
        "signed_gap_vs_after_cap": SIGNED_GAP_CAP / ERR_AFTER_CAP,
        "err_per_site_before": ERR_BEFORE / 10,
        "err_per_site_after": ERR_AFTER / 10,
        "u_over_disorder_width": Fraction(12, 4),
    }
