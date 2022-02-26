from distutils.debug import DEBUG
import pygame
from pygame import Rect

from random import randrange

from clickable.clickable import Clickable

from renderable.renderable import Renderable
from renderable.background import Background
from renderable.rectangle import Rectangle
from renderable.label import Label

DEBUG_RENDERED = True

class Gui:
    screen: pygame.Surface = None
    render_queue: list[Renderable] = []
    clickables: list[Clickable] = []

    def __init__(self, width: int = 1280, height: int = 800):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))

    def render(self):
        for renderable in self.render_queue:
            renderable.render(self.screen)
        pygame.display.flip()
        if DEBUG_RENDERED: print('RENDERED')

    def add(self, *elements: Renderable | Clickable):
        for element in elements:
            if isinstance(element, Renderable):
                self.render_queue.append(element)
                self.render_queue.sort(key=lambda x: x.z)
            elif isinstance(element, Clickable):
                self.clickables.append(element)
                self.clickables.sort(key=lambda x: x.z)
            else:
                raise Exception('unsupported element type')

    def remove(self, *elements: Renderable | Clickable):
        for element in elements:
            if isinstance(element, Renderable):
                self.render_queue.remove(element)
            elif isinstance(element, Clickable):
                self.clickables.remove(element)
            else:
                raise Exception('unsupported element type')
        self.render()

    def click(self, pos):
        for clickable in reversed(self.clickables):
            if clickable.test(pos):
                clickable.event()
                return

    def eventloop(self):
        while True:
            dirty_renderables = filter(lambda r: r.dirty, self.render_queue)
            if any(True for _ in dirty_renderables):
                self.render()

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONUP:
                    self.click(event.pos)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
