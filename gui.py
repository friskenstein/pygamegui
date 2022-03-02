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
        self.rect: Rect = self.screen.get_rect()  # KEEP UPDATED AS SCREEN CHANGES SIZE
        self.z = 1

        self.visuals: list[Visual] = []
        self.clickables: list[Clickable] = []
        self.frames: list[Frame] = []
        self.parasites = []

        self.schedule_render = False


    def get_rect(self) -> Rect:
        return self.rect

    def render(self):
        for frame in self.frames:
            frame.update_size(self.get_rect().copy())
        for visual in self.visuals:
            visual.render(self.screen)
        pygame.display.flip()
        if DEBUG_RENDERED: print('RENDERED')

    def add(self, *elements: Visual | Clickable):
        """ don't add to lists manually. use this method. sorts the lists"""
        for element in elements:
            if isinstance(element, Visual):
                self.visuals.append(element)
                self.visuals.sort(key=lambda x: x.z)
            elif isinstance(element, Clickable):
                self.clickables.append(element)
                self.clickables.sort(key=lambda x: x.z)
            else:
                raise Exception('unsupported element type')


    def remove(self, *elements: Visual | Clickable, render=True):
        for element in elements:
            if isinstance(element, Visual):
                self.remove_all(element, self.visuals)
            elif isinstance(element, Clickable):
                self.remove_all(element, self.clickables)
            else:
                raise Exception('unsupported element type')
        if render: self.render()


    @staticmethod
    def remove_all(element, array):
        try:
            while True:
                array.remove(element)
        except ValueError: pass

    def click(self, pos):
        for clickable in reversed(self.clickables):
            if clickable.test(pos):
                clickable.event()
                return

    def eventloop(self):
        while True:
            dirty_visuals = filter(lambda r: r.dirty, self.visuals)
            if any(True for _ in dirty_visuals) or self.schedule_render:
                self.render()
                self.schedule_render = False

            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONUP:
                    self.click(event.pos)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

    def destroy(self):
        for parasite in self.parasites:
            parasite.destroy()
