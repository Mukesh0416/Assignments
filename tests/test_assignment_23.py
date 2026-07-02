from assignment_23 import max_subarray_sum


class TestMaxSubarraySum:
    def test_basic(self):
        assert max_subarray_sum([1, -2, 3, 4, -1]) == 7

    def test_all_positive(self):
        assert max_subarray_sum([1, 2, 3]) == 6

    def test_all_negative(self):
        assert max_subarray_sum([-3, -2, -1]) == -1

    def test_single(self):
        assert max_subarray_sum([5]) == 5

    def test_single_negative(self):
        assert max_subarray_sum([-5]) == -5

    def test_mixed(self):
        assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
