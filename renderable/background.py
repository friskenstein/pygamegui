from .renderable import Renderable

class Background(Renderable):

    def __init__(self, color=(255, 255, 255), z=0):
        self.color = color
        self.z = z

    def render(self, gui_screen):
        gui_screen.fill(self.color)
