import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle, Circle, Arc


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


unique_moments = {}

for event in data["events"]:
    for moment in (event["moments"] or []):

        timestamp = moment[1]

        unique_moments[timestamp] = moment

moments = sorted(
    unique_moments.values(),
    key=lambda moment: moment[1]
)

print("Total unique frames:", len(moments))

print(type(event))
print(event.keys())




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







toronto = ax.scatter(
    [], [], color="red",
    s=120, edgecolors="white", zorder=3
)

charlotte = ax.scatter(
    [], [], color="blue",
    s=120, edgecolors="white", zorder=3
)

basketball = ax.scatter(
    [], [], color="orange",
    s=50, edgecolors="black", zorder=4
)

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


def draw_court(ax):
    ax.set_facecolor("darkorange")

    ax.add_patch(
        Circle((47,25), 6, fill=False, color="white")
    )

    ax.add_patch(
    Rectangle(
        (0, 0), 94, 50,
        facecolor="#dfb887",
        edgecolor="white",
        zorder=0
    )
)

    ax.plot([47,47], [0,50], color="white")

    for x in [5.25, 88.75]:
       ax.add_patch(
            Circle((x, 25), 0.75,
                   fill=False, color="red")
        )

  
    for x in [0, 75]:
        ax.add_patch(
            Rectangle((x, 17), 19, 16,
                      fill=False, color="white")
        )
    for x in [19, 75]:
        ax.add_patch(
            Circle((x, 25), 6,
                   fill=False, color="white")
        )

    radius = 23.75

    angle = np.degrees(np.arcsin(22 / radius))
    intersection = 5.25 + np.sqrt(radius**2 - 22**2)

  
    ax.add_patch(
        Arc((5.25, 25), 2*radius, 2*radius,
            theta1=-angle, theta2=angle,
            color="white")
    )

   
    ax.add_patch(
        Arc((88.75, 25), 2*radius, 2*radius,
            theta1=180-angle, theta2=180+angle,
            color="white")
    )

   
    for y in [3, 47]:
        ax.plot([0, intersection], [y, y],
                color="white")

        ax.plot([94-intersection, 94], [y, y],
                color="white")

    ax.add_patch(
        Rectangle(
            (-5, -5), 104, 60,
            facecolor="#7e4f17",
            edgecolor="white",
            zorder=-1
        )
    )


draw_court(ax)

ax.set_xlim(-5, 100)
ax.set_ylim(-5, 55)
ax.set_aspect("equal")
ax.axis("off")


plt.show()

