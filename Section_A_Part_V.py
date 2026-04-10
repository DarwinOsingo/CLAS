# Section A - Part V
# Polymorphism: process_shape function works with Circle and Rectangle WITHOUT isinstance/type checks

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
    
    Args:
        shape: Any object with calculate_area() and get_description() methods
    """
    description = shape.get_description()
    area = shape.calculate_area()
    print(f"{description}")
    print(f"Area: {area:.2f} square units")
    print()


# Example usage:
circle = Circle(5)
rectangle = Rectangle(4, 6)

print("=== Processing Shapes ===\n")
process_shape(circle)      # Works with Circle
process_shape(rectangle)   # Works with Rectangle

# Polymorphism allows process_shape to work with ANY object
# that has calculate_area() and get_description() methods,
# without needing to check the type!
