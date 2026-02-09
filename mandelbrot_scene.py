from src.base import BaseScene, Color
from src.shapes import Mandelbrot

class Scene(BaseScene):
    def __init__(self):
        super().__init__("Mandelbrot Set")
        self.background = Color(0, 0, 0) 

        self.add(Mandelbrot(max_iter=100), Color(1, 1, 1)) 