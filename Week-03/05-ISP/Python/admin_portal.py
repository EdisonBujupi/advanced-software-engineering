from abc import ABC, abstractmethod


class AdminPortal(ABC):
    @abstractmethod
    def add_seats(self, number):
        ...

    @abstractmethod
    def count(self):
        ...
