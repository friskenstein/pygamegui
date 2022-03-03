from __future__ import annotations
from typing import Literal

from gui import Gui


from pygame import Rect

from visual.visual import Visual


class Frame:

    """
    position = 'static'  # fixed (rel to gui.screen.get_rect())
                         # relative, absolute, sticky
    padding = 0  # left, right etc. no margin. makes no sense.
    x = 0
    y = 0
    width = '100%'
    height = '100%'
    """

    def __init__(self, parent: 'Frame' | Gui, **kwargs) -> None:
        self.parent = parent
        self.gui = parent if isinstance(parent, Gui) else parent.gui   # inherit gui from parent
        
        self.children: list['Frame' | Visual] = []
        
        self.rect: Rect = kwargs.get('rect', Rect(0, 0, 0, 0))  #  all have a mutable master Rect repr the REAL area
        self.z = kwargs.get('z', parent.z + 1)   # 0 if isinstance(parent, Gui) else parent.z + 1  === Gui has z now

        if isinstance(parent, Gui): self.gui.frames.append(self)
        elif type(parent) is type(self): parent.children.append(self)

        self.parasites = []

        """Optional keyword arguments"""
        self.size: Literal['parent', 'children', 'fixed'] = kwargs.get('size', 'children')
        self.direction: Literal['column', 'row'] = kwargs.get('direction', 'column')
        self.alignx = kwargs.get('alignx', 'left')
        self.aligny = kwargs.get('aligny', 'top')
        self.envelop = kwargs.get('envelop', False)

    """
    # Decided not to use this.
    # It allows you to attach the same frame to many parents, would make the recursive size check yield weird results
    def add(self, *children: 'Frame' | Visual):
        for child in children:
            child.gui = self.gui
            child.z = self.z + 1
            # child.parent = self
            self.children.append(child)
    """

    def update_size(self, free_area: Rect):
        # PACK
        if self.size == 'children':
            self.rect.topleft = free_area.topleft
            self.rect.size = self.children_size(free_area)
        
        if self.size == 'parent':
            self.rect.topleft = free_area.topleft
            self.rect.size = self.parent.get_rect().size
            # call this to keep the process going, but ignore the size
            # re set size but children can make it overflow
            self.children_size(free_area, width=self.rect.w, height=self.rect.h)

        # FIXED
        if self.size == 'fixed':
            # rect stays the same
            self.children_size(free_area, width=self.rect.w, height=self.rect.h)


    def children_size(self, free_area: Rect, width=0, height=0):
        intw, inth = 0, 0  # internal / minimal

        for child in self.children:  # child is frame or Visual
            # move the elemeent to its calculated position
            if isinstance(child, Frame):
                child.update_size(free_area)  # treat Frames differently
            elif isinstance(child, Visual):
                child.rect.topleft = free_area.topleft

            # calculate position of next element
            if self.direction == 'column':
                intw = child.rect.w if child.rect.w > intw else intw
                inth += child.rect.h if not child.envelop else 0
                free_area.move_ip(0, child.rect.h)
                
            elif self.direction == 'row':
                intw += child.rect.w if not child.envelop else 0
                inth = child.rect.h if child.rect.h > inth else inth
                free_area.move_ip(child.rect.w, 0)

        """ do another loop to align items"""
        for child in self.children:
            if self.aligny == 'mid' and self.direction == 'row':
                child.rect.move_ip(0, (height-child.rect.h)/2)
            if self.aligny == 'mid' and self.direction == 'column':
                child.rect.move_ip(0, (height-inth)/2)
            if self.alignx == 'center' and self.direction == 'row':
                child.rect.move_ip((width-intw)/2, 0)  # will move left if it has overflown TODO do I want to max(0, ...)?
            if self.alignx == 'center' and self.direction == 'column':
                child.rect.move_ip((width-child.rect.w)/2, 0)

        return max(width, intw), max(height, inth)

    def destroy(self):
        while self.children:  # can't remove() in a for loop
            self.children[0].destroy()

        if isinstance(self.parent, Gui):        # dedicated remove methods could solve this nicer
            self.parent.frames.remove(self)
        elif type(self.parent) is type(self):
            self.parent.children.remove(self)

        for parasite in self.parasites:
            parasite.destroy(render=False)

        self.gui.schedule_render = True

    def get_rect(self) -> Rect:
        return self.rect
