from visual.visual import Renderable

from pygame import draw

class Rectangle(Renderable):
    
    def __init__(self, rect, color=(0,0,0,255), width=0, radius=-1, z=1):
        self.color = color
        self.rect = rect
        self.width = width
        self.radius = radius
        self.z = z

    def _render(self, screen):
        draw.rect(screen, self.color, self.rect, self.width, self.radius)