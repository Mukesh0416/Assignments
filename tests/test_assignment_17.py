from assignment_17 import total_distance


class TestTotalDistance:
    def test_basic(self):
        assert total_distance([10, 20, 30]) == 60

    def test_single(self):
        assert total_distance([42]) == 42

    def test_empty(self):
        assert total_distance([]) == 0

    def test_zeros(self):
        assert total_distance([0, 0, 0]) == 0
