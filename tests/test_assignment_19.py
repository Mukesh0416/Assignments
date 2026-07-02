from Assignment_19 import find_delayed_deliveries


class TestFindDelayedDeliveries:
    def test_no_delays(self):
        deliveries = [(10, 20), (30, 40)]
        assert find_delayed_deliveries(deliveries) == []

    def test_delay_detected(self):
        deliveries = [(10, 30)]  # 30-10=20 > 15
        assert find_delayed_deliveries(deliveries) == [0]

    def test_boundary_not_delayed(self):
        deliveries = [(10, 25)]  # 25-10=15, NOT > 15
        assert find_delayed_deliveries(deliveries) == []

    def test_multiple_delays(self):
        deliveries = [(10, 30), (5, 10), (20, 50)]
        assert find_delayed_deliveries(deliveries) == [0, 2]

    def test_custom_threshold(self):
        deliveries = [(10, 20)]  # 10 > 5
        assert find_delayed_deliveries(deliveries, threshold=5) == [0]

    def test_empty(self):
        assert find_delayed_deliveries([]) == []
