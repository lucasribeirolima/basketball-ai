import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle, Circle, Arc


from pprint import pprint
import numpy as np

import json
from pathlib import Path



event = data["events"][100]
moments = event["moments"]