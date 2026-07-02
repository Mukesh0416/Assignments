from assignment_29 import is_valid_transaction_sequence


class TestIsValidTransactionSequence:
    def test_valid(self):
        assert is_valid_transaction_sequence([10, -5, 20, -10]) is True

    def test_invalid(self):
        assert is_valid_transaction_sequence([10, -20]) is False

    def test_all_positive(self):
        assert is_valid_transaction_sequence([1, 2, 3]) is True

    def test_starts_negative(self):
        assert is_valid_transaction_sequence([-1, 10]) is False

    def test_empty(self):
        assert is_valid_transaction_sequence([]) is True

    def test_exact_zero(self):
        assert is_valid_transaction_sequence([10, -10]) is True
