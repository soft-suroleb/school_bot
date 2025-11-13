from abc import ABC, abstractmethod

class IBot(ABC):
    @abstractmethod
    def run(self):
        pass
