from Assignment_30 import can_sort_with_one_swap


class TestCanSortWithOneSwap:
    def test_already_sorted(self):
        assert can_sort_with_one_swap([1, 2, 3, 4]) is True

    def test_one_swap_needed(self):
        assert can_sort_with_one_swap([1, 3, 2, 4]) is True

    def test_two_swaps_needed(self):
        assert can_sort_with_one_swap([4, 3, 2, 1]) is False

    def test_single_element(self):
        assert can_sort_with_one_swap([1]) is True

    def test_two_elements_sorted(self):
        assert can_sort_with_one_swap([1, 2]) is True

    def test_two_elements_swapped(self):
        assert can_sort_with_one_swap([2, 1]) is True

    def test_three_positions_differ(self):
        assert can_sort_with_one_swap([3, 1, 2]) is False
