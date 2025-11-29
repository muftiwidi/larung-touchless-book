import os
from typing import List

def list_pngs(directory: str) -> List[str]:
    return [os.path.join(directory, f) for f in sorted(os.listdir(directory)) if f.lower().endswith('.png')]
