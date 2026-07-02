from Assignment_24 import min_consecutive_diff


class TestMinConsecutiveDiff:
    def test_basic(self):
        assert min_consecutive_diff([1, 5, 3, 19, 18]) == 1

    def test_equal_elements(self):
        assert min_consecutive_diff([5, 5, 5]) == 0

    def test_sorted(self):
        assert min_consecutive_diff([1, 3, 6, 10]) == 2

    def test_two_elements(self):
        assert min_consecutive_diff([10, 20]) == 10

    def test_unsorted(self):
        assert min_consecutive_diff([100, 1, 50, 51]) == 1
