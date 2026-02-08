class Animal:
    # Class Attribute: shared by all instance of Animal
    zoo_name = "varia zoo"

    # Constructor: initializes unique
    def __init__(self, name, species, age, sound):
        # Instance
        self.name = name

        # Instance
        self.species = species

        # Instance
        self.age = age

        # Instance
        self.sound = sound

    # Method to print the animal's sound
    def make_sound(self):
        print(f"the {self.name} says: {self.sound}")

    # Method to display formatted
    def info(self):
        print(
            f"welcome to {self.zoo_name}:\n name:{self.name},\n age:{self.age},\n specie:{self.species} \n"
        )

    # Magic Method: defines what happens when you print object itself
    def __str__(self):
        return f" name:{self.name},\n age:{self.age},\n specie:{self.species}"


# Creating an instance of the Animal class
lion = Animal("Lion", "Persian", 22, "Roar")
lion.info()

# Inheritance: Bird class inherits attributes and methods from Animal
class Bird(Animal):
    def __init__(self, name, species, age, sound, wing_span):
        # super() calls the constructor of the parent class (Animal)
        super().__init__(name, species, age, sound)
        self.wing_span = wing_span

    # Polymorphism: Overriding the parent's make_sound() method
    def make_sound(self):
        print(
            f"the bird {self.name} with wings {self.wing_span}cm, sings: {self.sound}"
        )


# Creating an instance of the Bird class
b1 = Bird("Eagle", "Americans", 14, "Screech", 20)
# b1.make_sound()

# Printing the object calls __str__ method
print(b1)