

class Visual:
    dirty: bool = True
    parent = None  # Frame

    def render(self, surface):
        self.dirty = False
        self._render(surface)

    @staticmethod
    def _render(surface):
        raise Exception('render method of Visual not defined')

    def destroy(self):
        self.parent.children.remove(self)
        self.parent.gui.visuals.remove(self)
        # dirty flag has no effect here since it is no longer in gui.visuals
        self.parent.gui.schedule_render = True
        