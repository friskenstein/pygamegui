from pygame import Rect, Surface
from pygame.font import Font

from visual.visual import Renderable

class Label(Renderable):
    surface: Surface | None = None

    def __init__(
        self,
        text: str,
        rect: Rect,
        font: Font,
        color = (0, 0, 0, 255),
        z: int = 1,
        antialias: bool = True,
        background=None,
    ):
        self.text = text
        self.rect = rect
        self.font = font
        self.color = color
        self.antialias = antialias
        self.background = background
        self.z = z

        self._render_surface()

    
    def _render_surface(self):
        self.surface = self.font.render(self.text, self.antialias, self.color, self.background)
        self.rect.size = self.font.size(self.text)

    def set_text(self, text):
        self.text = text
        self._render_surface()

    def _render(self, screen: Surface):
        screen.blit(self.surface, self.rect)

    def get_rect(self) -> Rect:
        return self.rect
