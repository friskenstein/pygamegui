import pygame
from pygame import Rect

from random import randrange

from renderable.renderable import Renderable
from renderable.background import Background
from renderable.rectangle import Rectangle
from renderable.label import Label

class Gui:
    screen: pygame.Surface = None
    render_queue: list[Renderable] = []

    def __init__(self, width: int = 1280, height: int = 800):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))

    def render(self):
        for renderable in self.render_queue:
            renderable.render(self.screen)
        pygame.display.flip()

    def add_to_render_queue(self, renderable: Renderable):
        self.render_queue.append(renderable)
        self.render_queue.sort(key=lambda x: x.z)

    def eventloop(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return


if __name__ == '__main__':
    gui = Gui()
    bkg = Background((128,128,128))
    gui.add_to_render_queue(bkg)
    for i in range(10):
        r = Rect(randrange(1280),randrange(800),randrange(200),randrange(200))
        gui.add_to_render_queue(Rectangle(Rect(r), width=4))
    gui.add_to_render_queue(Label('Hello world!', (100,100), pygame.font.Font(pygame.font.match_font('avenirnext'), 16)))
    gui.render()
    gui.eventloop()
