import os
import time
import threading
import pyglet
from src.config import PAGES_DIR
from src.utils import list_pngs
from src.renderer import Renderer
from src.leap_bridge import LeapBridge

class App:
    def __init__(self):
        self.renderer = Renderer()
        self.leap = LeapBridge()

    def load_content(self):
        pages = list_pngs(PAGES_DIR)
        if not pages:
            print(f"No pages found in {PAGES_DIR}. Add PNG files.")
        else:
            self.renderer.load_pages(pages)

    def start_gestures(self):
        def loop():
            self.leap.start()
            while True:
                action = self.leap.get_action()
                if action == 'next':
                    self.renderer.next_page()
                elif action == 'prev':
                    self.renderer.prev_page()
                time.sleep(0.05)
        t = threading.Thread(target=loop, daemon=True)
        t.start()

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
