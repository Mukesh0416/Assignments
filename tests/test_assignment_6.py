from Assignment_6 import detect_spikes


class TestDetectSpikes:
    def test_no_spikes(self):
        assert detect_spikes([10, 10, 10, 10, 10]) == []

    def test_spike_detected(self):
        assert detect_spikes([1, 1, 1, 100]) == [3]

    def test_multiple_spikes(self):
        assert detect_spikes([1, 1, 1, 100, 1, 1, 1, 200]) == [3, 7]

    def test_too_few_elements(self):
        assert detect_spikes([1, 2, 3]) == []

    def test_boundary_not_spike(self):
        # 2x avg of [10,10,10] = 20; value=20 is NOT > 20
        assert detect_spikes([10, 10, 10, 20]) == []

    def test_boundary_spike(self):
        # 2x avg of [10,10,10] = 20; value=21 IS > 20
        assert detect_spikes([10, 10, 10, 21]) == [3]
