from abc import ABC, abstractmethod


class BookingPortal(ABC):
    @abstractmethod
    def reserve(self, student):
        ...
