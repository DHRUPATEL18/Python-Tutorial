class animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def make_sound(self):
        print("Sound made by the animal")

# class dog(animal):
#     def __init__(self, name, breed):
#         super().__init__(name, species="Dog")
#         self.breed = breed
#
#     def make_sound(self):
#         print("Bark!")
#
# o = animal("Dog", "Doggerman")
# o.make_sound()
#
# b = dog("Dog", "Loyal")
# b.make_sound()

class cat(animal):
    def __init__(self, name, species, food):
        super().__init__(name, species)
        self.food = food

    def info(self):
        super().make_sound()
        print(f"Name : {self.name}")
        print(f"Species : {self.species}")
        print(f"Food : {self.food}")

obj = cat("Zoe", "Cat", "Fish & Milk")
obj.info()