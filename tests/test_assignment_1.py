from assignment_1 import total_time


class TestTotalTime:
    def test_single_interval(self):
        assert total_time([(0, 10)]) == 10

    def test_multiple_intervals(self):
        assert total_time([(0, 5), (10, 20), (30, 35)]) == 20

    def test_zero_duration(self):
        assert total_time([(5, 5)]) == 0

    def test_empty(self):
        assert total_time([]) == 0

    def test_large_values(self):
        assert total_time([(100, 1000), (2000, 3000)]) == 1900
