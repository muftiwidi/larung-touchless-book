import pyglet
from typing import Dict, Optional

class AudioManager:
    def __init__(self):
        self.players: Dict[int, pyglet.media.Player] = {}
        self._current_index: Optional[int] = None
        self._fade_duration = 0.4  # seconds
        self._fading = False

    def load(self, page_index: int, filepath: str):
        try:
            src = pyglet.media.load(filepath, streaming=False)
            player = pyglet.media.Player()
            player.queue(src)
            player.volume = 0.0
            self.players[page_index] = player
        except Exception:
            # Ignore missing/bad audio files
            pass

    def _set_volume(self, player: pyglet.media.Player, vol: float):
        player.volume = max(0.0, min(1.0, vol))

    def _ramp(self, from_player: Optional[pyglet.media.Player], to_player: Optional[pyglet.media.Player]):
        # Crossfade by scheduling volume updates
        self._fading = True
        start_time = pyglet.clock.get_time()

        def step(dt):
            elapsed = pyglet.clock.get_time() - start_time
            t = max(0.0, min(elapsed / self._fade_duration, 1.0))
            if to_player is not None:
                if to_player.playing is False:
                    to_player.play()
                self._set_volume(to_player, t)
            if from_player is not None:
                self._set_volume(from_player, 1.0 - t)
                if t >= 1.0:
                    try:
                        from_player.pause()
                    except Exception:
                        pass
            if t >= 1.0:
                pyglet.clock.unschedule(step)
                self._fading = False

        pyglet.clock.schedule_interval(step, 1/60.0)

    def play(self, index: int):
        if self._fading:
            return
        to_player = self.players.get(index)
        from_player = self.players.get(self._current_index) if self._current_index is not None else None
        self._ramp(from_player, to_player)
        self._current_index = index
