from assignment_21 import max_streak_above_threshold


class TestMaxStreakAboveThreshold:
    def test_basic(self):
        assert max_streak_above_threshold([10, 20, 30, 1, 40, 50], 5) == 3

    def test_all_above(self):
        assert max_streak_above_threshold([10, 20, 30], 5) == 3

    def test_all_below(self):
        assert max_streak_above_threshold([1, 2, 3], 10) == 0

    def test_reset_streak(self):
        assert max_streak_above_threshold([10, 20, 1, 30, 40, 50], 5) == 3

    def test_empty(self):
        assert max_streak_above_threshold([], 5) == 0

    def test_single_above(self):
        assert max_streak_above_threshold([10], 5) == 1
