from assignment_12 import find_booking_violators


class TestFindBookingViolators:
    def test_no_violations(self):
        bookings = [(1, 10), (1, 10), (1, 10)]
        assert find_booking_violators(bookings) == []

    def test_violation_at_4(self):
        bookings = [(1, 10), (1, 10), (1, 10), (1, 10)]
        assert find_booking_violators(bookings) == [1]

    def test_different_hours(self):
        bookings = [(1, 10), (1, 11), (1, 12), (1, 13)]
        assert find_booking_violators(bookings) == []

    def test_multiple_violators(self):
        bookings = [(1, 10)] * 4 + [(2, 5)] * 4
        assert find_booking_violators(bookings) == [1, 2]

    def test_empty(self):
        assert find_booking_violators([]) == []
