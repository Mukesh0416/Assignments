from assignment_27 import has_window_exceeding_sum


class TestHasWindowExceedingSum:
    def test_first_window_exceeds(self):
        assert has_window_exceeding_sum([10, 20, 30], 2, 25) is True

    def test_later_window_exceeds(self):
        assert has_window_exceeding_sum([1, 1, 10, 20], 2, 25) is True

    def test_no_window_exceeds(self):
        assert has_window_exceeding_sum([1, 2, 3, 4], 2, 100) is False

    def test_k_equals_n(self):
        assert has_window_exceeding_sum([10, 20, 30], 3, 50) is True

    def test_k_greater_than_n(self):
        assert has_window_exceeding_sum([1, 2], 5, 0) is False

    def test_boundary_not_exceeding(self):
        # sum=30 is NOT > 30
        assert has_window_exceeding_sum([10, 20], 2, 30) is False

    def test_empty(self):
        assert has_window_exceeding_sum([], 1, 0) is False
