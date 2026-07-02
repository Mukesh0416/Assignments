from assignment_16 import max_crowd


class TestMaxCrowd:
    def test_no_overlap(self):
        assert max_crowd([(1, 2), (3, 4)]) == 1

    def test_full_overlap(self):
        assert max_crowd([(1, 10), (2, 9), (3, 8)]) == 3

    def test_partial_overlap(self):
        assert max_crowd([(1, 5), (3, 7), (6, 10)]) == 2

    def test_single(self):
        assert max_crowd([(0, 100)]) == 1

    def test_empty(self):
        assert max_crowd([]) == 0
