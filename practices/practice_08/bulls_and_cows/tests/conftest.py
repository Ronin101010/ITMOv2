import os
import sys

# Ensure parent directory (containing game.py, main.py, progress.py) is importable
PARENT = os.path.dirname(os.path.dirname(__file__))
if PARENT not in sys.path:
    sys.path.insert(0, PARENT)
