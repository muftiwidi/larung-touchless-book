import os
import logging
from typing import List

def list_pngs(directory: str) -> List[str]:
    return [os.path.join(directory, f) for f in sorted(os.listdir(directory)) if f.lower().endswith('.png')]

def get_logger(name: str = "larung") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        ch.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s'))
        logger.addHandler(ch)
        # File handler
        try:
            fh = logging.FileHandler('app.log', encoding='utf-8')
            fh.setLevel(logging.INFO)
            fh.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s'))
            logger.addHandler(fh)
        except Exception:
            # If file handler fails, continue with console only
            pass
    return logger
