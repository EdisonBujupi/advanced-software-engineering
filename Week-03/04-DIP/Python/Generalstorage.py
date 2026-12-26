from abc import ABC, abstractmethod


class GeneralStorage(ABC):
    @abstractmethod
    def save(self, reservation):
        ...

    @abstractmethod
    def count(self):
        ...
