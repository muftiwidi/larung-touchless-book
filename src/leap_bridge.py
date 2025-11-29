# Placeholder for Leap Motion or other gesture SDK bridge
# Implement concrete adapter to read gestures and map to actions.

class LeapBridge:
    def __init__(self):
        self.available = False

    def start(self):
        # Initialize SDK here
        self.available = True

    def get_action(self):
        # Return 'next', 'prev', or None based on gesture
        return None
