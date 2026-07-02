from Assignment_26 import first_duplicate


class TestFirstDuplicate:
    def test_has_duplicate(self):
        assert first_duplicate([1, 2, 3, 2, 4]) == 2

    def test_no_duplicate(self):
        assert first_duplicate([1, 2, 3, 4]) == -1

    def test_first_element_duplicated(self):
        assert first_duplicate([5, 1, 2, 5]) == 5

    def test_all_same(self):
        assert first_duplicate([7, 7, 7]) == 7

    def test_empty(self):
        assert first_duplicate([]) == -1

    def test_single(self):
        assert first_duplicate([1]) == -1
