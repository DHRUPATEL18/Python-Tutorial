# Create Class
# it used to map real word entity, to create a logical group
class person:
    # these are default value you csn also change it.
    name = "DHRU"
    occupation = "Software Developer"
    networth = 100

    def info(self):
        # What is a self ? --> it is a reference to the current instance of the class,
        # it is used to access variables that belongs class.
        # it must be provided as the extra parameter inside the method definition.
        print(f"{self.name} is a {self.occupation}")


# Object
a = person()
b = person()
c = person()
# print(a.name, a.occupation) # --> Output is DHRU Software Developer
# a.name = "DP18"
# a.occupation = "Gamer"
# print(a.name, a.occupation) # --> Output is DP18 Gamer
a.info()

b.name = "DP18"
b.occupation = "Gamer"
b.info()

# it will be print default values of the class
c.info()
