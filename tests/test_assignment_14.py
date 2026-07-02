from assignment_14 import separate_even_odd


class TestSeparateEvenOdd:
    def test_mixed(self):
        result = separate_even_odd([1, 2, 3, 4])
        # evens=[2,4], odds=[1,3], interleaved starting with evens
        assert result == [2, 1, 4, 3]

    def test_all_even(self):
        assert separate_even_odd([2, 4, 6]) == [2, 4, 6]

    def test_all_odd(self):
        assert separate_even_odd([1, 3, 5]) == [1, 3, 5]

    def test_single_even(self):
        assert separate_even_odd([2]) == [2]

    def test_single_odd(self):
        assert separate_even_odd([1]) == [1]

    def test_empty(self):
        assert separate_even_odd([]) == []
