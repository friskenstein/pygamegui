from pygame import Rect


class Clickable:
    
    def event(self):
        raise Exception('clickable event not defined')

    def __init__(self, rect, z=0, event=None) -> None:
        self.rect: Rect = rect
        self.z = z
        if event: self.event = event

    def test(self, pos: tuple[int, int]):
        return self.rect.collidepoint(pos)

    def set_event(self, event):
        self.event = event
