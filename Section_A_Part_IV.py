# Section A - Part IV
# Inheritance: Parent class Animal and subclass Dog that overrides a method

class Animal:
    """Parent class representing a generic animal."""
    
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        """Generic animal sound."""
        return "Some generic animal sound"
    
    def move(self):
        """Generic animal movement."""
        return f"{self.name} is moving"


class Dog(Animal):
    """Subclass Dog that inherits from Animal and overrides the speak method."""
    
    def speak(self):
        """Override: Dogs bark."""
        return "Woof!"
    
    def fetch(self):
        """Additional behavior specific to Dog."""
        return f"{self.name} is fetching the ball"


# Example usage:
my_animal = Animal("Generic")
print(my_animal.speak())  # Output: Some generic animal sound
print(my_animal.move())   # Output: Generic is moving

my_dog = Dog("Buddy")
print(my_dog.speak())      # Output: Woof! (overridden method)
print(my_dog.move())       # Output: Buddy is moving (inherited method)
print(my_dog.fetch())      # Output: Buddy is fetching the ball (Dog-specific method)
