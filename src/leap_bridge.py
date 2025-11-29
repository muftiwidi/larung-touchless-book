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
        self.controller = None
        self._sdk_available = False

        # Try to initialize Leap SDK (Ultraleap Tracking Software / Leap Motion)
        try:
            import Leap  # Provided by Ultraleap SDK installer on Windows
            self.controller = Leap.Controller()
            self.controller.set_policy(Leap.Controller.POLICY_BACKGROUND_FRAMES)
            self._sdk_available = True
        except Exception:
            # SDK not installed or import failed; keep fallback loop running
            self._sdk_available = False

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
        """Main loop: poll frames (if SDK available) and process gestures."""
        while self._running:
            if self._sdk_available and self.controller is not None:
                try:
                    frame = self.controller.frame()
                    self._process_frame(frame)
                except Exception:
                    # Swallow errors to keep thread alive
                    pass
            time.sleep(0.01)

    def _process_frame(self, frame):
        """Convert Leap frame into swipe events using palm velocity and normal.

        Heuristic:
        - Use palm x-velocity for swipe direction and speed threshold.
        - Ensure palm facing roughly toward device: |normal.z| <= palm_normal_z_max.
        - Distance threshold approximated via instantaneous velocity; for robust
          distance, track positions over a window (left as future improvement).
        - Debounce repeated detections.
        """
        try:
            hands = frame.hands
            if hands.is_empty:
                return
            # Choose the first hand; could be improved to prefer frontmost
            hand = hands[0]
            # Leap vectors: palm_velocity (x,y,z), palm_normal (x,y,z)
            vel = hand.palm_velocity  # Leap.Vector
            normal = hand.palm_normal  # Leap.Vector

            vx = vel.x
            facing_ok = abs(normal.z) <= self.params.palm_normal_z_max
            fast_enough = abs(vx) >= self.params.min_speed
            # Simple distance proxy: if speed exceeds threshold briefly, count as swipe
            if facing_ok and fast_enough:
                direction = 'right' if vx > 0 else 'left'
                self._emit_swipe(direction)
        except Exception:
            # If SDK structure differs, avoid crashing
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
