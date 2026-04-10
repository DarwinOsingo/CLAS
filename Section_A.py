# SECTION A - Individual Assignment
# Combines all executable code from Section A

# ===== PART I =====
# Read an exam score from the user
score = int(input("Enter your exam score: "))


# ===== PART II =====
# Assign letter grade and determine pass/fail
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f"Your grade is: {grade}")

if grade in ['A', 'B', 'C']:
    print("Pass")
else:
    print("Fail")


# ===== PART IV =====
# Inheritance example with Animal and Dog classes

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


# ===== PART V =====
# Polymorphism example with Shape classes

import math


class Circle:
    """Circle class with area calculation."""
    
    def __init__(self, radius):
        self.radius = radius
    
    def calculate_area(self):
        """Calculate area of circle: π * r²"""
        return math.pi * self.radius ** 2
    
    def get_description(self):
        """Return description of circle."""
        return f"Circle with radius {self.radius}"


class Rectangle:
    """Rectangle class with area calculation."""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def calculate_area(self):
        """Calculate area of rectangle: width * height"""
        return self.width * self.height
    
    def get_description(self):
        """Return description of rectangle."""
        return f"Rectangle with width {self.width} and height {self.height}"


def process_shape(shape):
    """
    Process any shape without checking its type.
    Works with Circle and Rectangle through polymorphism.
    """
    description = shape.get_description()
    area = shape.calculate_area()
    print(f"{description}")
    print(f"Area: {area:.2f} square units")


# Example usage:
circle = Circle(5)
rectangle = Rectangle(4, 6)

print("=== Processing Shapes ===\n")
process_shape(circle)
process_shape(rectangle)
