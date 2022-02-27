from pygame import Surface
from visual.visual import Renderable

class Background(Renderable):

    def __init__(self, color=(255, 255, 255), z=0):
        self.color = color
        self.z = z

    def _render(self, screen: Surface):
        screen.fill(self.color)
