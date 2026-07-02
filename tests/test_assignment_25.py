from Assignment_25 import count_time_spikes


class TestCountTimeSpikes:
    def test_no_spikes(self):
        assert count_time_spikes([10, 15, 20]) == 0

    def test_spike_detected(self):
        assert count_time_spikes([10, 25]) == 1

    def test_boundary_not_spike(self):
        # 20 is NOT > 2*10=20
        assert count_time_spikes([10, 20]) == 0

    def test_multiple_spikes(self):
        assert count_time_spikes([1, 10, 100]) == 2

    def test_single(self):
        assert count_time_spikes([5]) == 0

    def test_empty(self):
        assert count_time_spikes([]) == 0
