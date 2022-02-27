from pygame import Rect, Surface
from pygame.font import Font

from visual.visual import Visual

class Label(Visual):
    surface: Surface | None = None

    def __init__(
        self,
        parent,
        text: str,
        font: Font,
        color = (0, 0, 0, 255),
        z=None,
        antialias: bool = True,
        background=None,
    ):
        self.text = text
        self.font = font
        self.color = color
        self.antialias = antialias
        self.background = background

        self.rect = Rect(0, 0, 0, 0)
        self._render_surface()

        self.parent = parent  # always Frame
        self.parent.children.append(self)
        self.parent.gui.visuals.append(self)
        self.z = parent.z + 1 if z is None else z

    
    def _render_surface(self):
        """Saves self.surface and modifies self.rect size"""
        self.surface = self.font.render(self.text, self.antialias, self.color, self.background)
        self.rect.size = self.font.size(self.text)

    def _render(self, screen: Surface):
        screen.blit(self.surface, self.rect)

    def set_text(self, text):
        self.text = text
        self._render_surface()
        self.dirty=True

    def get_rect(self) -> Rect:
        return self.rect
