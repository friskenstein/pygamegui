from pygame import Rect


class Renderable:
    z = 0
    dirty: bool = True
    rect: Rect = Rect(0, 0, 0, 0)   # mandatory overridable Rect

    def render(self, surface):
        self.dirty = False
        self._render(surface)

    @staticmethod
    def _render(surface):
        raise Exception('_render function of Renderable not defined')
