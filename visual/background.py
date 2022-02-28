from pygame import Surface, Rect
from visual.visual import Visual

class Background(Visual):

    def __init__(self, parent, color=(255, 255, 255), z=None):
        self.color = color
        self.rect: Rect = Rect(0, 0, 0, 0)

        self.parent = parent
        self.parent.children.append(self)
        self.parent.gui.visuals.append(self)
        self.z = parent.z if z is None else z


    def _render(self, screen: Surface):
        screen.fill(self.color)
