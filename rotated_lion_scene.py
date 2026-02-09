from src.shapes import Triangle, RotatedShape
from src.base import BaseScene, Color

class Scene(BaseScene):
    def __init__(self):
        super().__init__("Rotated Lion Scene")
        self.background = Color(1, 1, 1)
        self.file = "lion.txt"

        # Definimos o centro do leão para a rotação (baseado no Bounding Box)
        lion_center = (191.0, 192.0) 
        rotation_angle = 30 # graus

        with open(self.file, 'r') as f:
            lines = f.readlines()

        for line in lines[::-1]:
            r, g, b, x1, y1, x2, y2, x3, y3 = list(map(float, line.strip().split()))
            
            v1, v2, v3 = (x1, -y1 + 381), (x2, -y2 + 381), (x3, -y3 + 381)

            tri = Triangle(v1, v2, v3)

            rotated_tri = RotatedShape(tri, rotation_angle, lion_center)
            
            self.add(rotated_tri, Color(r, g, b))