from pygame import Surface
from visual.visual import Visual

class Background(Visual):

    def __init__(self, frame, **kwargs):
        self.color = kwargs.get('color', (255, 255, 255))
        kwargs['z'] = kwargs.get('z', frame.z)  # overrride Super default

        super().__init__(frame, **kwargs)


    def _render(self, screen: Surface):
        screen.fill(self.color)
