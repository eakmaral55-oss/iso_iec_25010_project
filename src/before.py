class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self):
        return f"Привет, {self.name}!"

    def is_adult(self):
        return self.age >= 18

    def change_name(self, new_name: str):
        self.name = new_name

    def birthday(self):
        self.age += 1
