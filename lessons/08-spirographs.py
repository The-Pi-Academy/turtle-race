# Lesson 8: Spirographs
# Learn how to draw spirograph patterns with several turtles at the same time

import math
import turtle

screen = turtle.Screen()
screen.setup(900, 650)
screen.tracer(0)  # Turn off automatic drawing so every turtle can move together

colors = ['red', 'orange', 'gold', 'green', 'blue', 'purple']


# ---------- Pattern 1-3: loops and turns ----------
# Each function draws ONE piece of the pattern. The main loop at the bottom
# calls it over and over for every turtle, so all the patterns grow together.

def circle_step(t, i):
    t.color('red')
    t.circle(50)
    t.right(10)  # 36 circles x 10 degrees = 360 degrees


def square_step(t, i):
    t.color(colors[i % len(colors)])
    for side in range(4):
        t.forward(80)
        t.right(90)
    t.right(5)  # 72 squares x 5 degrees = 360 degrees


def star_step(t, i):
    t.color(colors[i % len(colors)])
    for point in range(5):
        t.forward(80)
        t.right(144)
    t.right(10)  # 36 stars x 10 degrees = 360 degrees


# ---------- Pattern 4-6: gears and a pencil ----------
# A real spirograph has a small gear (radius r) rolling inside a big ring
# (radius R). The pencil sits d units from the center of the small gear.
# The pencil's position after the gear has turned by angle a is:
#   x = (R - r) * cos(a) + d * cos((R - r) / r * a)
#   y = (R - r) * sin(a) - d * sin((R - r) / r * a)

DEGREES_PER_STEP = 2


def gear_step(t, i, big_r, small_r, pencil_d):
    angle = math.radians(i * DEGREES_PER_STEP)
    ratio = (big_r - small_r) / small_r
    x = (big_r - small_r) * math.cos(angle) + pencil_d * math.cos(ratio * angle)
    y = (big_r - small_r) * math.sin(angle) - pencil_d * math.sin(ratio * angle)

    # Add the center of this turtle's drawing area
    x += t.center_x
    y += t.center_y

    if i == 0:
        t.penup()  # Jump to the start without drawing a line
        t.goto(x, y)
        t.pendown()
    else:
        t.goto(x, y)


def gear_steps(big_r, small_r):
    # The pattern closes after the small gear goes around
    # small_r / gcd(big_r, small_r) times
    turns = small_r // math.gcd(big_r, small_r)
    return turns * 360 // DEGREES_PER_STEP + 1


# ---------- Set up one turtle per pattern ----------
# Each entry: (center x, center y, color, number of steps, step function, extra settings)
patterns = [
    (-300, 150, 'red',        36, circle_step, ()),
    (0,    150, 'blue',       72, square_step, ()),
    (300,  150, 'purple',     36, star_step,   ()),
    (-300, -150, 'darkgreen', gear_steps(96, 36), gear_step, (96, 36, 50)),
    (0,    -150, 'orangered', gear_steps(105, 60), gear_step, (105, 60, 60)),
    (300,  -150, 'deeppink',  gear_steps(90, 50), gear_step, (90, 50, 80)),
]

turtles = []
for x, y, color, steps, step_function, settings in patterns:
    t = turtle.Turtle()
    t.shape('turtle')
    t.color(color)
    t.speed(0)
    t.center_x = x
    t.center_y = y
    if step_function != gear_step:
        # Loop-and-turn patterns start from the center and draw from there
        t.penup()
        t.goto(x, y)
        t.pendown()
    turtles.append(t)

# ---------- Draw everything at the same time ----------
print("Drawing 6 spirographs at once...")
most_steps = max(pattern[3] for pattern in patterns)

for i in range(most_steps):
    for t, pattern in zip(turtles, patterns):
        steps, step_function, settings = pattern[3], pattern[4], pattern[5]
        if i < steps:
            step_function(t, i, *settings)
    screen.update()  # Show this round of drawing for all turtles

print("Done!")
input('Press enter to close')
