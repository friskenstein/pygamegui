from pygame import Surface, Rect
from visual.visual import Visual

class Background(Visual):

    def __init__(self, frame, color=(255, 255, 255), z=None):
        self.color = color
        self.rect: Rect = Rect(0, 0, 0, 0)
        self.z = frame.z if z is None else z


        super().__init__(frame)


    def _render(self, screen: Surface):
        screen.fill(self.color)
