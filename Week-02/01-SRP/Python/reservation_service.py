from reservation import Reservation
from pricing import Pricing
from memory_storage import MemoryStorage
from sms_notifier import SmsNotifier


class ReservationService:
    def __init__(self, course):
        self.course = course
        self.pricing = Pricing()
        self.storage = MemoryStorage()
        self.notifier = SmsNotifier()
        self.charges = []
        self.rows = self.storage.rows
        self.messages = self.notifier.messages

    def reserve(self, student):
        if self.course.seats <= 0:
            return "FULL"
        fee = self.course.fee
        total = self.pricing.price(student.plan, fee)
        self.charges.append(total)
        self.course.seats -= 1
        self.storage.save(Reservation(student.name, self.course.title, total))
        self.notifier.send(student.name, self.course.title, total)
        return "CONFIRMED"