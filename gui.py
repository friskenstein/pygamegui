from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from frame import Frame

import pygame
from pygame import Rect

from interactive.clickable import Clickable
from visual.visual import Visual

DEBUG_RENDERED = True

class Gui:

    def __init__(self, width: int = 1280, height: int = 800):
        pygame.init()
        self.screen: pygame.Surface = pygame.display.set_mode((width, height))
        self.visuals: list[Visual] = []
        self.clickables: list[Clickable] = []
        self.frames: list[Frame] = []
        self.schedule_render = False

    def get_rect(self) -> Rect:
        return self.screen.get_rect()

    def render(self):
        for frame in self.frames:
            frame.update_size(self.get_rect())
        for visual in self.visuals:
            visual.render(self.screen)
        pygame.display.flip()
        if DEBUG_RENDERED: print('RENDERED')

    def add(self, *elements: Visual | Clickable):
        for element in elements:
            if isinstance(element, Visual):
                self.visuals.append(element)
                self.visuals.sort(key=lambda x: x.z)
            elif isinstance(element, Clickable):
                self.clickables.append(element)
                self.clickables.sort(key=lambda x: x.z)
            else:
                raise Exception('unsupported element type')

    def remove(self, *elements: Visual | Clickable):
        for element in elements:
            if isinstance(element, Visual):
                self.visuals.remove(element)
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
            dirty_visuals = filter(lambda r: r.dirty, self.visuals)
            if any(True for _ in dirty_visuals):
                self.render()
        
            if self.schedule_render:
                self.render()
                self.schedule_render = False

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONUP:
                    self.click(event.pos)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
