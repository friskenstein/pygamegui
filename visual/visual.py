from pygame import Rect

class Visual:
    dirty: bool = True
    frame = None
    gui = None
    rect = None


    def __init__(self, frame, **kwargs) -> None:
        size = kwargs.get('size', (0, 0))
        self.rect = Rect((0, 0), size)
        self.z = kwargs.get('z', frame.z + 1)  # BEFORE  gui.add()  it uses z to sort
        self.envelop = kwargs.get('envelop', False)
        
        self.frame = frame
        self.frame.children.append(self)  # TODO DONT ACCESS INTERNALS - USE EXPOSED METHOD .add
        self.gui = frame.gui
        self.gui.add(self)   # TODO LIKE THIS!

        self.parasites = []  # Clickable


    def render(self, surface):
        self.dirty = False
        self._render(surface)

    @staticmethod
    def _render(surface):
        raise Exception('render method of Visual not defined')

    def destroy(self):
        self.frame.children.remove(self)
        self.gui.remove(self, render=False)
        # don't render because might remove a lot of elements at once recursively
        # dirty flag has no effect here since it is no longer in gui.visuals
        self.gui.schedule_render = True

        for parasite in self.parasites:
            parasite.destroy(render=False)

    def get_rect(self):
        return self.rect
