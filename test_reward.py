import unittest

from reward import score_answer


class MultiNumberScoringTests(unittest.TestCase):
    def test_repeated_values_need_distinct_occurrences(self):
        for value in (5, 0):
            with self.subTest(value=value):
                gold = f"{value} and {value}"
                self.assertEqual(score_answer(gold, f"{value} and 9"), 0.0)
                self.assertEqual(score_answer(gold, gold), 1.0)

    def test_overlapping_tolerances_need_a_complete_matching(self):
        # 100 can satisfy either value, but 99 can only satisfy the first.
        self.assertEqual(score_answer("100 and 101", "100 and 99", 0.01), 1.0)
        self.assertEqual(score_answer("100 and 101", "100 and 98", 0.01), 0.0)

    def test_order_depends_on_answer_format(self):
        self.assertEqual(score_answer("5 and 9", "9 and 5"), 1.0)
        self.assertEqual(score_answer("[5, 9]", "[9, 5]"), 0.0)
