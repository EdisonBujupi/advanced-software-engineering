from booking import Booking
from administration import Administration
from student import Student
from payment_port import PaymentPort
from card import Card
from reservation_service import ReservationService


def check(ok, message):
    if not ok:
        raise AssertionError(message)


class DecliningPayment(PaymentPort):
    def charge(self, cents: int) -> bool:
        return False


def student_screen(access: Booking):
    return access.reserve(Student("Student1", "STUDENT"))


def admin_screen(access: Administration):
    return access.count()


def main():
    card = Card()
    service = ReservationService(card)
    course = service.course
    store = service.store
    sms = service.notifier
    first = student_screen(service)
    second = service.reserve(Student("Student2", "STANDARD"))
    print("Student1", first, "Student2", second, card.charges)
    check(first == "CONFIRMED" and second == "FULL", "Kapaciteti")
    check(card.charges == [9000] and course.seats == 0, "Pagesa")
    check(len(store.rows) == 1 and store.rows[0].student == "Student1", "Ruajtja")
    check(sms.messages == ["Student1, Java Advanced u konfirmua për 90,00 €"], "SMS")

    declined = ReservationService(DecliningPayment())
    result = declined.reserve(Student("Student3", "STANDARD"))
    print("Student3", result, "vende", declined.course.seats,
          "rezervime", declined.count(), "SMS", len(declined.notifier.messages))
    check(result == "DECLINED" and declined.course.seats == 1
          and declined.count() == 0 and len(declined.notifier.messages) == 0, "Refuzimi")


if __name__ == "__main__":
    main()
