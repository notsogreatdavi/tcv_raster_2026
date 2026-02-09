from src.base import BaseScene, Color
from src.shapes import Triangle

class Scene(BaseScene):
    def __init__(self):
        super().__init__("Distanced Triangles Test")
        self.background = Color(1, 1, 1)

        dist = 0.05 

        v_left_bottom = (1.0, 1.0)
        v_shared_bottom = (3.0, 1.0)
        v_shared_top = (2.0, 3.0)
        v_right_top = (4.0, 4.0)

        self.add(
            Triangle(v_left_bottom, v_shared_bottom, v_shared_top), 
            Color(1.0, 0.0, 0.0)
        )

        self.add(
            Triangle(
                (v_shared_bottom[0] + dist, v_shared_bottom[1]), 
                (v_right_top[0] + dist, v_right_top[1]), 
                (v_shared_top[0] + dist, v_shared_top[1])
            ), 
            Color(0.0, 0.0, 1.0)
        )