from assignment_8 import find_stock_violations


class TestFindStockViolations:
    def test_no_violations(self):
        changes = [("apple", 10), ("apple", -5)]
        assert find_stock_violations(changes) == []

    def test_violation_detected(self):
        changes = [("apple", 5), ("apple", -10)]
        assert find_stock_violations(changes) == ["apple"]

    def test_multiple_products(self):
        changes = [("a", 5), ("b", 3), ("a", -10), ("b", -1)]
        assert find_stock_violations(changes) == ["a"]

    def test_multiple_violations(self):
        changes = [("a", -1), ("b", -1)]
        assert find_stock_violations(changes) == ["a", "b"]

    def test_empty(self):
        assert find_stock_violations([]) == []
