from visual.visual import Visual

from pygame import Rect, draw

class Rectangle(Visual):
    
    def __init__(self, parent, size: tuple[float, float], color=(0,0,0,255), width=0, radius=-1, z=None):
        self.color = color
        self.rect = Rect((0, 0), size)
        self.width = width
        self.radius = radius

        self.parent = parent
        self.parent.children.append(self)
        self.parent.gui.visuals.append(self)
        self.z = parent.z + 1 if z is None else z

    def _render(self, screen):
        draw.rect(screen, self.color, self.rect, self.width, self.radius)