from Assignment_20 import max_streak_under_limit


class TestMaxStreakUnderLimit:
    def test_basic(self):
        assert max_streak_under_limit([1, 2, 3, 100, 1, 2], 50) == 3

    def test_all_under(self):
        assert max_streak_under_limit([1, 2, 3], 10) == 3

    def test_all_over(self):
        assert max_streak_under_limit([100, 200, 300], 50) == 0

    def test_single_under(self):
        assert max_streak_under_limit([5], 10) == 1

    def test_single_over(self):
        assert max_streak_under_limit([15], 10) == 0

    def test_streak_at_end(self):
        assert max_streak_under_limit([100, 1, 2, 3, 4], 50) == 4

    def test_empty(self):
        assert max_streak_under_limit([], 10) == 0
