from visual.visual import Visual

from pygame import Rect, draw

class Rectangle(Visual):
    
    def __init__(self, frame, size: tuple[float, float], color=(0,0,0,255), width=0, radius=-1, z=None):
        self.color = color
        self.rect = Rect((0, 0), size)
        self.width = width
        self.radius = radius
        self.z = frame.z + 1 if z is None else z

        super().__init__(frame)

    def _render(self, screen):
        draw.rect(screen, self.color, self.rect, self.width, self.radius)