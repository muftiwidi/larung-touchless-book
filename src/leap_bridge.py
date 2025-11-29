import threading
import time
from dataclasses import dataclass
from typing import Callable, Optional

"""
LeapBridge provides a minimal API: call `on_swipe(direction)` when a swipe is detected.
Use `start()` to begin processing in a background thread.

This file currently contains a placeholder detection loop that you can replace
with actual Leap SDK integration. Wire SDK frame events into `_process_frame()`
and call `_emit_swipe('left'|'right')` when thresholds are met.
"""

@dataclass
class SwipeParams:
    min_speed: float = 500.0       # mm/s or SDK units
    min_distance: float = 50.0     # mm
    debounce_ms: int = 250         # ms window to ignore repeat swipes
    palm_normal_z_max: float = 0.6 # facing user constraint (example)


class LeapBridge:
    def __init__(self, on_swipe_callback: Callable[[str], None], params: Optional[SwipeParams] = None):
        self.on_swipe = on_swipe_callback
        self.params = params or SwipeParams()
        self._running = False
        self._last_emit_ts: float = 0.0
        # TODO: Initialize Leap SDK controller here, e.g.:
        # import Leap
        # self.controller = Leap.Controller()

    def start(self):
        """Start processing frames in a background thread."""
        if self._running:
            return
        self._running = True
        t = threading.Thread(target=self._run_loop, daemon=True)
        t.start()

    def stop(self):
        self._running = False

    def _run_loop(self):
        """Main loop: poll frames and process gestures."""
        while self._running:
            # Placeholder: replace with Leap frame polling
            # frame = self.controller.frame()
            # self._process_frame(frame)

            # Simulated idle loop. Replace with actual frame handling.
            time.sleep(0.01)

    def _process_frame(self, frame):
        """Convert Leap frame into swipe events.

        Implement logic:
        - Track hand/palm velocity and direction
        - Compute horizontal movement (x-axis) and speed
        - Check palm normal to ensure facing user
        - Apply distance and speed thresholds
        - Debounce within params.debounce_ms
        """
        # Example pseudocode (replace with real Leap API fields):
        # hands = frame.hands
        # if not hands: return
        # hand = hands[0]
        # velocity = hand.palm_velocity[0]  # x component
        # normal = hand.palm_normal        # vector
        # travel_x = compute_travel_x_over_window()
        # facing_ok = abs(normal.z) <= self.params.palm_normal_z_max
        # fast_enough = abs(velocity) >= self.params.min_speed
        # far_enough = abs(travel_x) >= self.params.min_distance
        # if facing_ok and fast_enough and far_enough:
        #     direction = 'right' if velocity > 0 else 'left'
        #     self._emit_swipe(direction)
        pass

    def _emit_swipe(self, direction: str):
        now = time.time() * 1000.0
        if (now - self._last_emit_ts) < self.params.debounce_ms:
            return
        self._last_emit_ts = now
        if direction in ("left", "right"):
            try:
                self.on_swipe(direction)
            except Exception:
                # Avoid crashing the gesture thread
                pass
