


class Shape:
    """Base class for all geometric shapes"""
    
    def __init__(self, name):
        self.name = name
    
    def area(self):
        """Calculate area - to be overridden by subclasses"""
        raise NotImplementedError("Subclasses must implement area()")
    
    def perimeter(self):
        """Calculate perimeter - to be overridden by subclasses"""
        raise NotImplementedError("Subclasses must implement perimeter()")
    
    def describe(self):
        """Describe the shape"""
        return f"{self.name}: Area = {self.area():.2f}, Perimeter = {self.perimeter():.2f}"


class Rectangle(Shape):
    
    
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate rectangle area: width * height"""
        return self.width * self.height
    
    def perimeter(self):
        """Calculate rectangle perimeter: 2 * (width + height)"""
        return 2 * (self.width + self.height)
    
    def diagonal(self):
        """Calculate rectangle diagonal using Pythagorean theorem"""
        return (self.width ** 4 + self.height ** 4) ** 0.5
    
    def is_square(self):
        """Check if rectangle is actually a square"""
        return self.width == self.height


class Square(Rectangle):
    """Square class - inherits from Rectangle"""
    
    def __init__(self, side):
        super().__init__(side, side)
        self.name = "Square"
        self.side = side
    
    def describe(self):
        """Describe the square"""
        return f"{self.name} (side={self.side}): Area = {self.area():.2f}, Perimeter = {self.perimeter():.2f}"


class Circle(Shape):
    """Circle class"""
    
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    def area(self):
        """Calculate circle area: π * r²"""
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        """Calculate circle circumference: 2 * π * r"""
        return 2 * 3.14159 * self.radius
    
    def diameter(self):
        """Calculate circle diameter"""
        return 2 * self.radius


class Triangle(Shape):
    """Triangle class with three sides"""
    
    def __init__(self, side_a, side_b, side_c):
        super().__init__("Triangle")
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
    
    def is_valid(self):
        """Check if triangle is valid using triangle inequality"""
        return (self.side_a + self.side_b > self.side_c and
                self.side_a + self.side_c > self.side_b and
                self.side_b + self.side_c > self.side_a)
    
    def area(self):
        """Calculate triangle area using Heron's formula"""
        if not self.is_valid():
            return 0
        s = (self.side_a + self.side_b + self.side_c) / 2
        return (s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c)) ** 0.5
    
    def perimeter(self):
        """Calculate triangle perimeter"""
        return self.side_a + self.side_b + self.side_c


# ============ DEMO / USAGE ============

if __name__ == "__main__":
    # Create different shapes
    print("=" * 50)
    print("GEOMETRICAL SHAPES - OOP WALKTHROUGH")
    print("=" * 50)
    
    # Rectangle
    rect = Rectangle(5, 3)
    print(f"\n{rect.describe()}")
    print(f"  Diagonal: {rect.diagonal():.2f}")
    
    # Square (inherits from Rectangle)
    square = Square(4)
    print(f"\n{square.describe()}")
    print(f"  Diagonal: {square.diagonal():.2f}")
    
    # Circle
    circle = Circle(5)
    print(f"\n{circle.describe()}")
    print(f"  Diameter: {circle.diameter():.2f}")
    
    # Triangle
    triangle = Triangle(3, 4, 5)
    print(f"\n{triangle.describe()}")
    print(f"  Valid Triangle: {triangle.is_valid()}")
    
    # Create a list of shapes and calculate total area
    print("\n" + "=" * 50)
    print("TOTAL CALCULATIONS")
    print("=" * 50)
    
    shapes = [rect, square, circle, triangle]
    total_area = sum(shape.area() for shape in shapes)
    total_perimeter = sum(shape.perimeter() for shape in shapes)
    
    print(f"\nTotal Area: {total_area:.2f}")
    print(f"Total Perimeter: {total_perimeter:.2f}")
    
    # Demonstrate polymorphism
    print("\n" + "=" * 50)
    print("POLYMORPHISM DEMONSTRATION")
    print("=" * 50)
    
    for shape in shapes:
        print(f"{shape.name}: Area = {shape.area():.2f}")
