class Person:
    def __init__(self, name, age, country):
        self.name = name
        self.age = age
        self.country = country
    def say_hello(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old and I am from {self.country}")

person = Person("Juan", 30, "Mexico")
person.say_hello()