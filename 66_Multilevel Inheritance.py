class Animal:
    def __init__(self, name, owner):
        self.name = name
        self.owner = owner

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Owner: {self.owner}")


class Dog(Animal):
    def __init__(self, name, owner, breed):
        Animal.__init__(self, name, owner)
        self.breed = breed

    def show_details(self):
        Animal.show_details(self)
        print(f"Breed: {self.breed}")

class Food(Dog):
    def __init__(self, name, owner, breed, food):
        Dog.__init__(self, name, owner, breed)
        self.food = food

    def show_details(self):
        Dog.show_details(self)
        print(f"Food : {self.food}")

obj = Food("Zoe", "Dog", "Loyal", "Veg. or Non veg.")
obj.show_details()
print(Food.mro())
