from notifier import Notifier


class Sms(Notifier):
    def __init__(self):
        self.messages = []

    def send(self, reservation):
        total = f"{reservation.cents // 100},{reservation.cents % 100:02d}"
        self.messages.append(f"{reservation.student}, {reservation.course} u konfirmua për {total} €")
