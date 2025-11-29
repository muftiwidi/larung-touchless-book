import os
from dotenv import load_dotenv

load_dotenv()

CONTENT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'content')
PAGES_DIR = os.path.join(CONTENT_DIR, 'pages')
TRANSITIONS_DIR = os.path.join(CONTENT_DIR, 'transitions')
APP_NAME = os.getenv('APP_NAME', 'Larung Touchless Book')
DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'

# On-site deployment settings
FULLSCREEN = os.getenv('FULLSCREEN', 'false').lower() == 'true'
WINDOW_WIDTH = int(os.getenv('WINDOW_WIDTH', '1920'))
WINDOW_HEIGHT = int(os.getenv('WINDOW_HEIGHT', '1080'))
TARGET_LATENCY_MS = 80  # Swipe-to-transition target
