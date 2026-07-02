from assignment_9 import find_rate_violations


class TestFindRateViolations:
    def test_no_violations(self):
        requests = [(1, 0), (1, 0), (1, 0)]
        assert find_rate_violations(requests) == []

    def test_violation_at_4(self):
        requests = [(1, 0), (1, 0), (1, 0), (1, 0)]
        assert find_rate_violations(requests) == [1]

    def test_different_minutes_no_violation(self):
        requests = [(1, 0), (1, 1), (1, 2), (1, 3)]
        assert find_rate_violations(requests) == []

    def test_multiple_users(self):
        requests = [(1, 0)] * 4 + [(2, 0)] * 4
        assert find_rate_violations(requests) == [1, 2]

    def test_empty(self):
        assert find_rate_violations([]) == []
