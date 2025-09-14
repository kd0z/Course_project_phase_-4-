# ********************************************************
# Name: Kogee Dozier
# Class: CIS261
# Lab: Rectangle Class Program
# ********************************************************

class Rectangle:
    # constructor (__init__) to initialize height and width
    def __init__(self, height, width):
        self.height = height
        self.width = width

    # method to calculate perimeter
    def calculate_perimeter(self):
        return 2 * (self.height + self.width)

    # method to calculate area
    def calculate_area(self):
        return self.height * self.width

    # method to print rectangle details
    def print_rectangle(self):
        print(f"Rectangle:")
        print(f"  Height: {self.height}")
        print(f"  Width:  {self.width}")
        print(f"  Perimeter: {self.calculate_perimeter()}")
        print(f"  Area: {self.calculate_area()}")


# Test your Rectangle class here
def main():
    # Create rectangle object(s)
    rect1 = Rectangle(5, 10)
    rect2 = Rectangle(3, 7)

    # Test all methods
    rect1.print_rectangle()
    print()
    rect2.print_rectangle()


if __name__ == "__main__":
    main()