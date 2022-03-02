from pygame import Rect


class Clickable:
    
    def event(self):
        raise Exception('clickable event not defined')

    def __init__(self, host, rect=None, z=None, event=None) -> None:

        self.host = host
        self.host.parasites.append(self)
        self.gui = host if type(host).__name__ == 'Gui' else host.gui  # if host is Frame or Visual
        self.rect = host.rect if rect is None else rect
        self.z = host.z if z is None else z
        self.event = event

        self.gui.add(self)

    def test(self, pos: tuple[int, int]):
        return self.rect.collidepoint(pos)

    def set_event(self, event):
        self.event = event

    def destroy(self, render=True):
        self.host.parasites.remove(self)  # remove itself ?
        self.gui.remove(self, render=render)
