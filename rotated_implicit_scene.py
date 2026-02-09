from src.base import BaseScene, Color
from src.shapes import ImplicitFunction, RotatedShape

class Scene(BaseScene):
    def __init__(self):
        super().__init__("Rotated Implicit Scene")
        self.background = Color(1, 1, 1)

        def f(x, y):
            res = 0.004 + 0.110*x - 0.177*y
            res += - 0.174*x**2 + 0.224*x*y - 0.303*y**2
            res += - 0.168*x**3 + 0.327*x**2*y - 0.087*x*y**2 - 0.013*y**3
            res += 0.235*x**4 - 0.667*x**3*y + 0.745*x**2*y**2 - 0.029*x*y**3 + 0.072*y**4
            return res

        implicit = ImplicitFunction(f)

        angle = 45
        center = (0.0, 0.0)
        rotated_shape = RotatedShape(implicit, angle, center)

        self.add(rotated_shape, Color(0.4, 0.0, 0.7))