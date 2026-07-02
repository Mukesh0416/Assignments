from Assignment_10 import average_waiting_time


class TestAverageWaitingTime:
    def test_basic(self):
        # sorted: [1, 2, 3]. waits: 0, 1, 3. total=4, avg=4//3=1
        assert average_waiting_time([3, 1, 2]) == 1

    def test_equal_durations(self):
        # sorted: [5, 5, 5]. waits: 0, 5, 10. total=15, avg=15//3=5
        assert average_waiting_time([5, 5, 5]) == 5

    def test_single_call(self):
        assert average_waiting_time([10]) == 0

    def test_already_sorted(self):
        # [1, 2, 3]. waits: 0, 1, 3. total=4, avg=4//3=1
        assert average_waiting_time([1, 2, 3]) == 1
