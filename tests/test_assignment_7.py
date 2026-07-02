from assignment_7 import find_suspicious_users


class TestFindSuspiciousUsers:
    def test_no_suspicious(self):
        assert find_suspicious_users([(1, 100, 1)]) == []

    def test_suspicious_found(self):
        assert find_suspicious_users([(1, 9001, 1)]) == [1]

    def test_boundary_not_suspicious(self):
        # speed=900 is not > 900
        assert find_suspicious_users([(1, 900, 1)]) == []

    def test_multiple_users(self):
        records = [(1, 100, 1), (2, 10000, 1), (3, 500, 1), (4, 9999, 1)]
        assert find_suspicious_users(records) == [2, 4]

    def test_empty(self):
        assert find_suspicious_users([]) == []
