import unittest
from fractions import Fraction

import chargeresponse_lab as h


class TestChargeResponseLab(unittest.TestCase):
    def setUp(self):
        self.c = h.census()

    def test_examples_not_uniform_over_site_sizes(self):
        self.assertEqual(self.c["examples_per_site_size_if_uniform"],
                         Fraction(115328, 5))
        self.assertTrue(self.c["examples_divisible_by_32"])

    def test_win_rate_collapses_with_data(self):
        self.assertEqual(self.c["win_rate_32"], Fraction(1))
        self.assertEqual(self.c["win_rate_512"], Fraction(7, 27))
        self.assertEqual(self.c["win_rate_drop_pp"], Fraction(20, 27))
        self.assertEqual(self.c["data_growth_32_to_512"], Fraction(16))

    def test_sign_test_toy(self):
        self.assertAlmostEqual(h.sign_test_p_le(0), 2**-27)
        self.assertAlmostEqual(h.sign_test_p_le(7), 0.0095786452293396)
        self.assertLess(h.sign_test_p_le(7), 0.01)

    def test_error_reduction_at_1024(self):
        self.assertEqual(self.c["err_reduction_1024"], Fraction(31, 86))
        self.assertEqual(h.ERR_BEFORE - h.ERR_AFTER, Fraction(31, 2))

    def test_reduction_persists_but_shrinks_under_cap(self):
        self.assertEqual(self.c["err_reduction_cap"], Fraction(25, 91))
        self.assertEqual(self.c["gain_shrink"], Fraction(21, 31))

    def test_baseline_itself_drops_more_than_transform_gain(self):
        self.assertEqual(self.c["baseline_drop_under_cap"], Fraction(124, 215))
        self.assertGreater(h.ERR_BEFORE - h.ERR_BEFORE_CAP,
                           h.ERR_BEFORE - h.ERR_AFTER)

    def test_signed_gap_small_under_cap(self):
        self.assertEqual(self.c["signed_gap_vs_after_cap"], Fraction(1, 44))

    def test_per_site_and_coupling_ratio(self):
        self.assertEqual(self.c["err_per_site_before"], Fraction(43, 10))
        self.assertEqual(self.c["err_per_site_after"], Fraction(11, 4))
        self.assertEqual(self.c["u_over_disorder_width"], Fraction(3))


if __name__ == "__main__":
    unittest.main()
