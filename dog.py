class Dog:
    animal = "Dog"
    def __init__(self, breed, color):
        self.breed = breed
        self.color = color
    def display_details(self):
        print(f"Animal: {Dog.animal}")
        print(f"Breed: {self.breed}")
        print(f"Color: {self.color}")
        print("-" * 25)

dog1 = Dog("Golden Retriever", "Golden")
dog2 = Dog("German Shepherd", "Black and Tan")

dog1.display_details()
dog2.display_details()
