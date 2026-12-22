from pprint import pprint
import numpy as np

import json
from pathlib import Path

raw_dir = Path(__file__).resolve().parent / "data" / "raw"

json_path = next(raw_dir.glob("*.json"))

with json_path.open(encoding="utf-8") as file:
    data = json.load(file)


print(type(data))
print(data.keys())
print(len(data["events"]))


event = data["events"][0]

print(type(event))
print(event.keys())


moments = event["moments"]

print(type(moments))
print(len(moments))



moment = moments[0]

print(type(moment))
print(len(moment))
pprint(moment)



entities = moment[5]

ball = entities[0]
players = entities[1:]


ball_position = np.array(ball[2:4])

player_positions = np.array([
    player[2:4] for player in players
])