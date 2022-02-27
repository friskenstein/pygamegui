

class Visual:
    dirty: bool = True

    def render(self, surface):
        self.dirty = False
        self._render(surface)

    @staticmethod
    def _render(surface):
        raise Exception('render method of Visual not defined')
