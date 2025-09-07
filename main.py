# Importing nessesary elements
from abc import ABC, abstractmethod

# Create an abstract class
class abcclass(ABC):
    def print(self, x):
        print(f"Passed value: {self.x}")
    
    @abstractmethod
    def display(self):
        print("We are inside Absclass task")

# creating a sub class

class text_class(abcclass):
    def display(self):
        print("We're inside text_class task")

text_object = text_class()
text_object.display()
text_object.print(100)
