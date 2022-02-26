from pygame import Rect
from pygame.font import Font

from .renderable import Renderable

class Label(Renderable):

    def __init__(
        self,
        text: str,
        position: tuple[int, int] | Rect,
        font: Font,
        color = (0, 0, 0, 255),
        z: int = 1,
        antialias: bool = True,
        background=None,
    ):
        self.text = text
        self.position = position
        self.font = font
        self.color = color
        self.antialias = antialias
        self.background = background
        self.z = z

    def render(self, screen):
        surface = self.font.render(self.text, self.antialias, self.color, self.background)
        screen.blit(surface, self.position)

    def size(self) -> tuple[int, int]:
        return self.font.size(self.text)
