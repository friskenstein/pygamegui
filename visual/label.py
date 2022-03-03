from pygame import Rect, Surface
from pygame.font import Font

from frame import Frame
from visual.visual import Visual

class Label(Visual):
    surface: Surface | None = None

    def __init__(self, frame: Frame, text: str, font: Font, **kwargs):
        self.text = text
        self.font = font
        self.color = kwargs.get('color', (0, 0, 0, 255))
        self.antialias = kwargs.get('antialias', True)
        self.background = kwargs.get('background', None)

        super().__init__(frame, **kwargs)
        self._render_surface()

    
    def _render_surface(self):
        """Saves self.surface and modifies self.rect size"""
        self.surface = self.font.render(self.text, self.antialias, self.color, self.background)
        self.rect.size = self.font.size(self.text)

    def _render(self, screen: Surface):
        screen.blit(self.surface, self.rect)

    def set_text(self, text):
        self.text = text
        self._render_surface()
        self.dirty = True

    def get_rect(self) -> Rect:
        return self.rect
