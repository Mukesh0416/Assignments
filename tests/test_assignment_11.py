from assignment_11 import detect_abnormal_steps


class TestDetectAbnormalSteps:
    def test_no_abnormal(self):
        assert detect_abnormal_steps([10, 10, 10, 10, 10, 10]) == []

    def test_abnormal_detected(self):
        steps = [1, 1, 1, 1, 1, 100]
        assert detect_abnormal_steps(steps) == [5]

    def test_too_few_elements(self):
        assert detect_abnormal_steps([1, 2, 3, 4, 5]) == []

    def test_boundary_not_abnormal(self):
        # avg of [10]*5 = 10; 2*10=20; value=20 is NOT > 20
        steps = [10, 10, 10, 10, 10, 20]
        assert detect_abnormal_steps(steps) == []

    def test_boundary_abnormal(self):
        steps = [10, 10, 10, 10, 10, 21]
        assert detect_abnormal_steps(steps) == [5]

    def test_multiple_abnormal(self):
        steps = [1, 1, 1, 1, 1, 100, 1, 1, 1, 1, 1, 200]
        assert detect_abnormal_steps(steps) == [5, 11]
