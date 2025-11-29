import os
import pyglet
from typing import List

class Renderer:
    def __init__(self, window_width: int = 1024, window_height: int = 768):
        self.window = pyglet.window.Window(width=window_width, height=window_height, caption='Larung Touchless Book')
        self.pages: List[pyglet.sprite.Sprite] = []
        self.current_index = 0
        @self.window.event
        def on_draw():
            self.window.clear()
            if self.pages:
                self.pages[self.current_index].draw()

    def load_pages(self, page_paths: List[str]):
        self.pages = []
        for path in page_paths:
            image = pyglet.image.load(path)
            sprite = pyglet.sprite.Sprite(image)
            sprite.x = (self.window.width - sprite.width) // 2
            sprite.y = (self.window.height - sprite.height) // 2
            self.pages.append(sprite)

    def next_page(self):
        if self.pages:
            self.current_index = min(self.current_index + 1, len(self.pages) - 1)

    def prev_page(self):
        if self.pages:
            self.current_index = max(self.current_index - 1, 0)

    def run(self):
        pyglet.app.run()
