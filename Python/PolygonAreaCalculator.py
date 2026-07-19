import math
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, new_width):
        self.width = new_width

    def set_height(self, new_height):
        self.height = new_height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return math.sqrt(self.width**2 + self.height**2)

    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        output = ''
        i = 0
        while(i < self.height):
            output += self.width * '*'
            output += '\n'
            i+=1
        return output

    def get_amount_inside(self, sq):
        return math.floor(self.get_area() / sq.get_area())

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Square(Rectangle):
    def __init__(self, length):
        super().__init__(length, length)

    def set_width(self, new_length):
        self.width = new_length
        self.height = new_length

    def set_height(self, new_length):
        self.height = new_length
        self.width = new_length

    def set_side(self, new_length):
        self.height = new_length
        self.width = new_length

    def __str__(self):
        return f"Square(side={self.height})"


rect = Rectangle(50, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))

print(Rectangle(4,8).get_amount_inside(Rectangle(3, 6)))
