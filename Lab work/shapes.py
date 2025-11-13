import math

class Cylinder:
    def __init__(self, radius, height):
        self.r = radius
        self.h = height

    def Calculate_csa(self):
        return 2 * math.pi * self.r * self.h

    def Calculate_tsa(self):
        return 2 * math.pi * self.r * (self.r + self.h)

    def Calculate_volume(self):
        return math.pi * self.r**2 * self.h


class Cone:
    def __init__(self, radius, height):
        self.r = radius
        self.h = height
        self.l = math.sqrt(radius**2 + height**2)

    def Calculate_csa(self):
        return math.pi * self.r * self.l

    def Calculate_tsa(self):
        return math.pi * self.r * (self.l + self.r)

    def Calculate_volume(self):
        return (1/3) * math.pi * self.r**2 * self.h


class Cube:
    def __init__(self, side):
        self.a = side

    def Calculate_csa(self):
        return 4 * self.a**2

    def Calculate_tsa(self):
        return 6 * self.a**2

    def Calculate_volume(self):
        return self.a**3


class Cuboid:
    def __init__(self, length, breadth, height):
        self.l = length
        self.b = breadth
        self.h = height

    def Calculate_csa(self):
        return 2 * self.h * (self.l + self.b)

    def Calculate_tsa(self):
        return 2 * (self.l*self.b + self.b*self.h + self.h*self.l)

    def Calculate_volume(self):
        return self.l * self.b * self.h


class Sphere:
    def __init__(self, radius):
        self.r = radius

    def Calculate_csa(self):
        return 4 * math.pi * self.r**2  # same as TSA for sphere

    def Calculate_tsa(self):
        return 4 * math.pi * self.r**2

    def Calculate_volume(self):
        return (4/3) * math.pi * self.r**3
