from assignment_22 import longest_increasing_run


class TestLongestIncreasingRun:
    def test_basic(self):
        assert longest_increasing_run([1, 2, 3, 1, 2]) == 3

    def test_all_increasing(self):
        assert longest_increasing_run([1, 2, 3, 4, 5]) == 5

    def test_all_decreasing(self):
        assert longest_increasing_run([5, 4, 3, 2, 1]) == 1

    def test_constant(self):
        assert longest_increasing_run([5, 5, 5]) == 1

    def test_single(self):
        assert longest_increasing_run([42]) == 1

    def test_empty(self):
        assert longest_increasing_run([]) == 0

    def test_multiple_runs(self):
        assert longest_increasing_run([1, 2, 1, 2, 3, 1]) == 3
