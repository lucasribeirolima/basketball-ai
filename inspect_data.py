import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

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


fig, ax = plt.subplots(figsize=(12, 6))

ax.set_xlim(0, 94)
ax.set_ylim(0, 50)

ax.set_aspect("equal")
ax.grid(True)





toronto = ax.scatter([], [], color="red")
charlotte = ax.scatter([], [], color="blue")
basketball = ax.scatter([], [], color="orange")

def update(frame):

    moment = moments[frame]
    entities = moment[5]

    toronto_positions = [
        player[2:4] for player in entities
        if player[0] == 1610612761
    ]

    toronto.set_offsets(toronto_positions)
    

    charlotte_positions = [
        player[2:4] for player in entities
        if player[0] == 1610612766

    ]

    charlotte.set_offsets(charlotte_positions)

    basketball_positions = [
        basketball[2:4] for basketball in entities
        if basketball[0] == -1
    ]

    basketball.set_offsets(basketball_positions)


animation = FuncAnimation(
    fig,
    update,
    frames=len(moments),
    interval=40,
    repeat=True
)

plt.show()

plt.show()