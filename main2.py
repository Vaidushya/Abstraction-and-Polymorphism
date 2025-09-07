# Importing nessesary elements
from abc import ABC, abstractmethod

# Create a base class
class animal(ABC):
# abstract method
# should be implemented by all sub-classes
    def move(self):
        pass

# adding sub classes

class human(animal):

    def move(self):
        print("I can walk and run")

class snake(animal):

    def move(self):
        print("I can crawl")

class dog(animal):

    def move(self):
        print("I can bark and walk")

class lion(animal):

    def mpove(self):
        print("I can roar and run")

# Driving code

R = human()
R.move()

K = dog()
K.move()

R = snake()
R.move()

K = lion()
K.move()
