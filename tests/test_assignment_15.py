from assignment_15 import calculate_total_fine


class TestCalculateTotalFine:
    def test_basic(self):
        assert calculate_total_fine([1, 2, 3]) == 12

    def test_zero_days(self):
        assert calculate_total_fine([0, 0]) == 0

    def test_custom_rate(self):
        assert calculate_total_fine([5], rate=10) == 50

    def test_empty(self):
        assert calculate_total_fine([]) == 0

    def test_single(self):
        assert calculate_total_fine([7]) == 14
