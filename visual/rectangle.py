from visual.visual import Visual

from pygame import draw

class Rectangle(Visual):
    
    def __init__(self, frame, size: tuple[float, float], **kwargs):
        kwargs['size'] = size
        self.color = kwargs.get('color', (0, 0, 0, 255))
        self.width = kwargs.get('width', 0)
        self.radius = kwargs.get('radius', -1)

        super().__init__(frame, **kwargs)

    def _render(self, screen):
        draw.rect(screen, self.color, self.rect, self.width, self.radius)