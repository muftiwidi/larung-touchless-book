import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    print("Larung Touchless Book — setup OK.")
    print(f"PYTHONPATH: {os.environ.get('PYTHONPATH', '')}")
