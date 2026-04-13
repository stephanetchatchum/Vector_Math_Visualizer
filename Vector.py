import math
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        pass

    def magnitude(self):
        mag = math.sqrt((self.x**2 + self.y**2))
        return mag

    def dot(self, other):
        dot_pro = (self.x*other.x + self.y*other.y)
        return dot_pro
    
    def angle_to(self, other):
        dot_pro = self.dot(other)
        mag_v1 = self.magnitude() 
        mag_v2 = other.magnitude()
        angle = math.acos(dot_pro / (mag_v1 * mag_v2))
        return math.degrees(angle)

    def cross_2d(self, other):
        return (self.x*other.y - self.y*other.x)

