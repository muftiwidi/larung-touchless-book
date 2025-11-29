import os
import sys
import time
import threading
import pyglet

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import PAGES_DIR
from src.utils import list_pngs, get_logger
from src.renderer import Renderer
from src.leap_bridge import LeapBridge
from src.audio import AudioManager

class App:
    def __init__(self):
        self.renderer = Renderer()
        self.logger = get_logger()
        self.audio = AudioManager()
        # Renderer will call back when page transition commits
        self.renderer = Renderer(on_page_commit=self._on_page_commit)
        # LeapBridge expects a callback: on_swipe(direction)
        self.leap = LeapBridge(self._on_swipe)

    def load_content(self):
        pages = list_pngs(PAGES_DIR)
        if not pages:
            print(f"No pages found in {PAGES_DIR}. Add PNG files.")
        else:
            self.renderer.load_pages(pages)
        # Attempt to load optional per-page audio files with same base name and .wav
        for idx, path in enumerate(pages):
            base, _ = os.path.splitext(path)
            audio_path = base + ".wav"
            self.audio.load(idx, audio_path)

    def start_gestures(self):
        # Start the Leap gesture bridge in its own thread
        self.leap.start()

    def _on_swipe(self, direction: str):
        if direction == 'right':
            self.renderer.next_page()
        elif direction == 'left':
            self.renderer.prev_page()
        self.logger.info(f"Swipe detected: {direction}")

    def _on_page_commit(self, index: int):
        # Called when renderer finishes crossfade to a new page
        self.logger.info(f"Page committed: {index}")
        try:
            self.audio.play(index)
        except Exception:
            pass

    def bind_keys(self):
        @self.renderer.window.event
        def on_key_press(symbol, modifiers):
            if symbol == pyglet.window.key.RIGHT:
                self.renderer.next_page()
            elif symbol == pyglet.window.key.LEFT:
                self.renderer.prev_page()

    def run(self):
        self.load_content()
        self.bind_keys()
        self.start_gestures()
        self.renderer.run()

if __name__ == '__main__':
    App().run()
