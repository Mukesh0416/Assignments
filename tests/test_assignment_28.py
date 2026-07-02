from Assignment_28 import max_consecutive_zeros


class TestMaxConsecutiveZeros:
    def test_basic(self):
        assert max_consecutive_zeros([1, 0, 0, 1, 0, 0, 0]) == 3

    def test_all_zeros(self):
        assert max_consecutive_zeros([0, 0, 0]) == 3

    def test_no_zeros(self):
        assert max_consecutive_zeros([1, 2, 3]) == 0

    def test_single_zero(self):
        assert max_consecutive_zeros([1, 0, 1]) == 1

    def test_empty(self):
        assert max_consecutive_zeros([]) == 0

    def test_zeros_at_start(self):
        assert max_consecutive_zeros([0, 0, 1, 0]) == 2
