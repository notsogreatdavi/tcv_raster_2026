from src.base import BaseScene, Color
from src.shapes import Triangle

class Scene(BaseScene):
    def __init__(self):
        super().__init__("Two Triangles Shared Edge")
        self.background = Color(1, 1, 1)

        v_shared_top = (2.0, 3.0)
        v_shared_bottom = (3.0, 1.0)


        self.add(
            Triangle((1.0, 1.0), v_shared_bottom, v_shared_top), 
            Color(1.0, 0.0, 0.0)
        )

        self.add(
            Triangle(v_shared_bottom, (4.0, 4.0), v_shared_top), 
            Color(0.0, 0.0, 1.0)
        )