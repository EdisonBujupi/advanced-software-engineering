class SmsNotifier:
    def __init__(self):
        self.messages = []

    def send(self, name, title, total):
        price = f"{total // 100},{total % 100:02d} €"
        self.messages.append(f"{name}, {title} u konfirmua për {price}")