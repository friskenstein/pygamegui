from pygame import Rect


class Clickable:
    
    def event(self):
        raise Exception('clickable event not defined')

    def __init__(self, gui, rect, z=0, event=None) -> None:
        self.rect: Rect = rect
        self.z = z
        if event: self.event = event
        self.gui = gui if type(gui).__name__ == 'Gui' else gui.gui  # can give another type that has a gui prop
        self.gui.clickables.append(self)

    def test(self, pos: tuple[int, int]):
        return self.rect.collidepoint(pos)

    def set_event(self, event):
        self.event = event

    def destroy(self):
        self.gui.clickables.remove(self)
