import pytest
from Assignment_4 import green_times


class TestGreenTimes:
    def test_equal_vehicles(self):
        result = green_times([10, 10, 10])
        assert result == [40.0, 40.0, 40.0]

    def test_unequal_vehicles(self):
        result = green_times([10, 20, 30])
        assert result == pytest.approx([20.0, 40.0, 60.0])

    def test_single_lane(self):
        result = green_times([5])
        assert result == [120.0]

    def test_custom_total_seconds(self):
        result = green_times([10, 10], total_seconds=60)
        assert result == [30.0, 30.0]

    def test_proportional_distribution(self):
        result = green_times([1, 3])
        assert result == pytest.approx([30.0, 90.0])
