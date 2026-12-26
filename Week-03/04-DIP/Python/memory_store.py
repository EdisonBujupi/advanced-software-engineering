from Generalstorage import GeneralStorage


class MemoryStore(GeneralStorage):
    def __init__(self):
        self.rows = []

    def count(self):
        return len(self.rows)

    def save(self, reservation):
        self.rows.append(reservation)
