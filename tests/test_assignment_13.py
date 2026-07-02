from Assignment_13 import calculate_balance


class TestCalculateBalance:
    def test_positive(self):
        assert calculate_balance([10, 20, 30]) == 60

    def test_mixed(self):
        assert calculate_balance([100, -50, 25]) == 75

    def test_all_negative(self):
        assert calculate_balance([-10, -20]) == -30

    def test_empty(self):
        assert calculate_balance([]) == 0

    def test_single(self):
        assert calculate_balance([42]) == 42
