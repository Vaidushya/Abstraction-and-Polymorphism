# Making two pet animal classes

# class 1
class dog:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a dog. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Woof Woof")

# class 2

class cat:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Meow Meow")

# object creation

cat1 = cat("Whiskers", 3)
dog1 = dog("Doodle", 5)

# common interface
for pet in (cat1, dog1):
    pet.make_sound()
    pet.info()
    pet.make_sound()
