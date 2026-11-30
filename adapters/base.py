from abc import ABC, abstractmethod

class DataAdapter(ABC):
    @abstractmethod
    def read_data(self, file_path: str) -> list:
        """повертає список об'єктів"""
        pass