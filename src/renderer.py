import os
import pyglet
import time
from typing import List, Optional
from src.config import FULLSCREEN, WINDOW_WIDTH, WINDOW_HEIGHT

class Renderer:
    def __init__(self, window_width: int = None, window_height: int = None, on_page_commit=None):
        # Use config defaults if not specified
        width = window_width or WINDOW_WIDTH
        height = window_height or WINDOW_HEIGHT
        self.window = pyglet.window.Window(
            width=width, 
            height=height, 
            caption='Larung Touchless Book',
            fullscreen=FULLSCREEN
        )
        self.pages: List[pyglet.image.AbstractImage] = []
        self.sprites: List[pyglet.sprite.Sprite] = []
        self.current_index = 0
        self.transitioning = False
        self._transition_alpha = 0.0
        self._transition_target: Optional[int] = None
        self._transition_duration = 0.4  # seconds
        self._on_page_commit = on_page_commit
        self._transition_start_ts: Optional[float] = None

        @self.window.event
        def on_draw():
            self.window.clear()
            self.draw_frame()

    def _make_centered_sprite(self, image: pyglet.image.AbstractImage) -> pyglet.sprite.Sprite:
        sprite = pyglet.sprite.Sprite(image)
        sprite.x = (self.window.width - sprite.width) // 2
        sprite.y = (self.window.height - sprite.height) // 2
        return sprite

    def load_pages(self, page_paths: List[str]):
        self.pages = []
        self.sprites = []
        for path in page_paths:
            img = pyglet.image.load(path)
            self.pages.append(img)
            self.sprites.append(self._make_centered_sprite(img))
        self.current_index = 0

    def draw_frame(self):
        if not self.sprites:
            return
        if not self.transitioning or self._transition_target is None:
            self.sprites[self.current_index].opacity = 255
            self.sprites[self.current_index].draw()
            return

        # Crossfade between current and target using alpha
        src = self.sprites[self.current_index]
        dst = self.sprites[self._transition_target]

        # Draw destination underneath at partial opacity
        dst.opacity = int(255 * self._transition_alpha)
        src.opacity = int(255 * (1.0 - self._transition_alpha))
        dst.draw()
        src.draw()

    def _update_transition(self, dt: float):
        if not self.transitioning or self._transition_target is None:
            return
        # Accumulate elapsed using dt from scheduler for compatibility across pyglet versions
        if self._transition_start_ts is None:
            self._transition_start_ts = 0.0
        self._transition_start_ts += dt
        elapsed = self._transition_start_ts
        t = min(max(elapsed / self._transition_duration, 0.0), 1.0)
        self._transition_alpha = t
        if t >= 1.0:
            # Commit transition
            self.current_index = self._transition_target
            self.transitioning = False
            self._transition_target = None
            self._transition_alpha = 0.0
            self._transition_start_ts = None
            # Ensure final sprite is fully opaque
            self.sprites[self.current_index].opacity = 255
            pyglet.clock.unschedule(self._update_transition)
            if callable(self._on_page_commit):
                try:
                    self._on_page_commit(self.current_index)
                except Exception:
                    pass

    def _begin_transition_to(self, target_index: int):
        if target_index == self.current_index:
            return
        if target_index < 0 or target_index >= len(self.sprites):
            return
        if self.transitioning:
            return
        self.transitioning = True
        self._transition_target = target_index
        self._transition_alpha = 0.0
        self._transition_start_ts = None
        # Schedule crossfade updates
        pyglet.clock.schedule_interval(self._update_transition, 1/60.0)

    def next_page(self):
        if not self.sprites:
            return
        target = min(self.current_index + 1, len(self.sprites) - 1)
        self._begin_transition_to(target)

    def prev_page(self):
        if not self.sprites:
            return
        target = max(self.current_index - 1, 0)
        self._begin_transition_to(target)

    def run(self):
        pyglet.app.run()
