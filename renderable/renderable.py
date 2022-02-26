

class Renderable:
    z = 0
    dirty: bool = True

    def render(self, surface):
        self.dirty = False
        self._render(surface)

    @staticmethod
    def _render(surface):
        raise Exception('_render function of Renderable not defined')
