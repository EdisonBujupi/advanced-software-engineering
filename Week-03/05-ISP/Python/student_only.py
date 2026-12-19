from booking_portal import BookingPortal


class StudentOnly(BookingPortal):
    def reserve(self, student):
        return "TEST"
