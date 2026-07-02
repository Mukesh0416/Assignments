from Assignment_18 import count_above_average


class TestCountAboveAverage:
    def test_basic(self):
        # avg=50, above: 60,70,80 => 3
        assert count_above_average([10, 20, 30, 60, 70, 80]) == 3

    def test_all_same(self):
        assert count_above_average([50, 50, 50]) == 0

    def test_single(self):
        assert count_above_average([100]) == 0

    def test_two_elements(self):
        # avg=15, above: 20 => 1
        assert count_above_average([10, 20]) == 1
