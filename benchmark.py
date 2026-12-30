"""In các bảng census suy từ abstract arXiv:2612.44135."""
from chargeresponse_lab import census, sign_test_p_le

c = census()

print("== Lợi thế mạng thế năng lõm theo lượng dữ liệu ==")
print(f"32 thế năng : thắng 27/27 ô = {float(c['win_rate_32']):.2%}"
      f"  (sign-test đồ chơi p = {sign_test_p_le(0):.3g})")
print(f"512 thế năng: thắng 7/27 ô  = {float(c['win_rate_512']):.2%}"
      f"  (P(X<=7) đồ chơi = {sign_test_p_le(7):.4f})")
print(f"Dữ liệu x{int(c['data_growth_32_to_512'])}, tỉ lệ thắng rơi "
      f"{float(c['win_rate_drop_pp']) * 100:.1f} điểm phần trăm")

print("\n== Biến đổi Laplacian đường trọng số spin (10 site, U/t=12, half-width 2t) ==")
print(f"1.024 mẫu          : 43,0 -> 27,5 (10^-6 t), giảm "
      f"{float(c['err_reduction_1024']):.2%}")
print(f"Độc lập, trần x2   : 18,2 -> 13,2, giảm "
      f"{float(c['err_reduction_cap']):.2%}")
print(f"Gain tuyệt đối co  : 15,5 -> 5,0, co {float(c['gain_shrink']):.2%}")
print(f"Baseline tự giảm   : 43,0 -> 18,2 ({float(c['baseline_drop_under_cap']):.2%})"
      " khi gấp đôi trần")
print(f"Khoảng cách signed : 0,3 = {float(c['signed_gap_vs_after_cap']):.2%} "
      "của lỗi sau biến đổi")

print("\n== Census ==")
print(f"115.328 ví dụ / 5 kích thước chuỗi = "
      f"{c['examples_per_site_size_if_uniform']} (không nguyên)")
print(f"Lỗi mỗi site: {float(c['err_per_site_before'])} -> "
      f"{float(c['err_per_site_after'])} (10^-6 t)")
print(f"U / bề rộng disorder = {int(c['u_over_disorder_width'])}")
