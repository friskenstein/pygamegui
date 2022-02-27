from __future__ import annotations
from typing import Literal

from gui import Gui


from pygame import Rect

from visual.visual import Visual


class Frame:

    size: Literal['parent', 'children', 'set'] = 'children'
    direction: Literal['column', 'row'] = 'column'

    """
    position = 'static'  # fixed (rel to gui.screen.get_rect())
                         # relative, absolute, sticky
    padding = 0  # left, right etc. no margin. makes no sense.
    x = 0
    y = 0
    width = '100%'
    height = '100%'
    """

    def __init__(self, parent: 'Frame' | Gui) -> None:
        self.children: list['Frame' | Visual] = []
        self.rect: Rect = Rect(0, 0, 0, 0)  #  all have a mutable master Rect repr the REAL area

        self.parent = parent
        self.gui = parent if isinstance(parent, Gui) else parent.gui   # inherit gui from parent
        self.z = 0 if isinstance(parent, Gui) else parent.z + 1   # parent z + 1

        if isinstance(parent, Gui): self.gui.frames.append(self)
        elif type(parent) is type(self): parent.children.append(self)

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
        if self.size == 'children':
            self.rect.topleft = free_area.topleft
            self.rect.size = self.children_size(free_area)
        """
        if self.size == 'parent':
            self.rect.topleft = free_area.topleft
            self.rect.size = free_area.size
        """

    def children_size(self, free_area: Rect):
        width, height = 0, 0

        for child in self.children:  # child is frame or Renderable
            if isinstance(child, Frame):
                child.update_size(free_area)

            if self.direction == 'column':
                width = child.rect.w if child.rect.w > width else width
                height += child.rect.h
                free_area.move_ip(0, child.rect.h)
                
            elif self.direction == 'row':
                width += child.rect.w
                height = child.rect.h if child.rect.h > height else height
                free_area.move_ip(child.rect.w, 0)

        return width, height

    def destroy(self):
        self.parent.children.remove(self)
        self.gui.render()
