from assignment_5 import format_percentages


class TestFormatPercentages:
    def test_basic(self):
        assert format_percentages([10, 20, 30]) == "10 20 30"

    def test_single(self):
        assert format_percentages([100]) == "100"

    def test_empty(self):
        assert format_percentages([]) == ""

    def test_zeros(self):
        assert format_percentages([0, 0, 0]) == "0 0 0"
