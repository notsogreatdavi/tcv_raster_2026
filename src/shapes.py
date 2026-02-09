from .base import Shape
import numpy as np

class Circle(Shape):
    def __init__(self, center, radius):
        super().__init__("circle")
        self.center = center
        self.radius = radius

    def in_out(self, point):
        dx = point[0] - self.center[0]
        dy = point[1] - self.center[1]
        return (dx * dx + dy * dy) <= (self.radius * self.radius)
    
class Triangle(Shape):
    def __init__(self, vertex1, vertex2, vertex3):
        super().__init__("triangle")
        self.v1 = np.array(vertex1)
        self.v2 = np.array(vertex2)
        self.v3 = np.array(vertex3)

    def _edge_func(self, va, vb, p):
        return (p[0] - va[0]) * (vb[1] - va[1]) - (p[1] - va[1]) * (vb[0] - va[0])

    def in_out(self, point):
        p = np.array(point)
        
        w1 = self._edge_func(self.v1, self.v2, p)
        w2 = self._edge_func(self.v2, self.v3, p)
        w3 = self._edge_func(self.v3, self.v1, p)

        return (w1 >= 0 and w2 >= 0 and w3 >= 0) or (w1 <= 0 and w2 <= 0 and w3 <= 0)
    
class ImplicitFunction(Shape):
    def __init__(self, function):
        super().__init__("implicit_function")
        self.func = function

    def in_out(self, point):
        return self.func(point[0], point[1]) <= 0
    
class RotatedShape(Shape):
    def __init__(self, shape, angle_degrees, center):
        super().__init__("rotated_shape")
        self.target_shape = shape
        self.angle = np.radians(angle_degrees)
        self.center = np.array(center)
        
        self.cos_a = np.cos(-self.angle)
        self.sin_a = np.sin(-self.angle)

    def in_out(self, point):
        px = point[0] - self.center[0]
        py = point[1] - self.center[1]

        qx = px * self.cos_a - py * self.sin_a
        qy = px * self.sin_a + py * self.cos_a

        return self.target_shape.in_out((qx + self.center[0], qy + self.center[1]))
    
class Mandelbrot(Shape):
    def __init__(self, max_iter=100):
        super().__init__("mandelbrot")
        self.max_iter = max_iter

    def in_out(self, point):
        c = complex(point[0], point[1])
        z = 0j
        for i in range(self.max_iter):
            z = z*z + c
            if abs(z) > 2.0:
                return False 
        return True 