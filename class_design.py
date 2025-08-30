# class_design.py
# Assignment 1: Design Your Own Class
# Example: Smartphone class with inheritance (Smartphone -> GamingSmartphone)

# Base class
class Smartphone:
    # Constructor to initialize unique values for each object
    def __init__(self, brand, model, storage):
        self.brand = brand          # Attribute: brand of the phone
        self.model = model          # Attribute: model name
        self.storage = storage      # Attribute: storage capacity in GB
    
    # Method to display details
    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")
    
    # Method to simulate calling
    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

# Derived class (Inheritance Example)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        # Use parent constructor for common attributes
        super().__init__(brand, model, storage)
        self.gpu = gpu  # New attribute specific to GamingSmartphone
    
    # Override method (Polymorphism example)
    def display_info(self):
        print(f"Gaming Phone - Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, GPU: {self.gpu}")
    
    # New method
    def play_game(self, game_name):
        print(f"Playing {game_name} on {self.brand} {self.model} with {self.gpu} GPU!")
        

# Testing the classes
if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", 256)
    phone1.display_info()
    phone1.make_call("123-456-7890")

    gaming_phone = GamingSmartphone("Asus", "ROG Phone 7", 512, "Adreno 740")
    gaming_phone.display_info()
    gaming_phone.play_game("Call of Duty Mobile")
