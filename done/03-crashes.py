# CRASH RACE - Same as 02-improved.py, but turtles curve and can crash into each other!
# Look for the comments marked NEW

import random
import time
import turtle

# NEW: Turn off automatic screen updates. We call turtle.update() ourselves,
# which is much faster than letting turtle animate every tiny move.
turtle.tracer(0)
race_delay = 0.05  # NEW: Seconds between race turns. Bigger = slower race.

# IMPROVEMENT #1: Using a list to store many colors instead of creating separate variables
# Original had: red = turtle.Turtle(), blue = turtle.Turtle(), etc.
# This is much cleaner and lets us have as many racers as we want!
colors = [
    'blue', 'green', 'khaki', 'maroon', 'orange', 'peru',
    'pink', 'purple', 'red', 'salmon', 'yellow'
]

# IMPROVEMENT #2: Using variables to store important numbers
# This makes it easy to change the race setup without hunting through code
players = []  # List to store all our racing turtles
players_start = 220  # Y-coordinate where first turtle starts
players_step = 40  # How far apart each turtle lane is


# IMPROVEMENT #3: Using functions to organize code
# Instead of repeating turtle setup code, we write it once in a function
def create_turtle(color, start_position):
    """
  Creates a racing turtle with the given color at the starting position.
  This is much better than copying the same 7 lines of code over and over!
  """
    # Create a new turtle instance
    new_turtle = turtle.Turtle()
    new_turtle.color(color)
    new_turtle.shape('turtle')
    new_turtle.penup()
    new_turtle.goto(-230, start_position)  # Start on the left side
    new_turtle.pendown()

    # IMPROVEMENT #4: Add some randomness to make turtles face different directions
    # This makes the race more interesting visually
    if random.randint(0, 1) == 1:
        new_turtle.left(360)  # Spin left
    else:
        new_turtle.right(360)  # Spin right

    # Add this turtle to our list of players
    players.append(new_turtle)


# IMPROVEMENT #5: Better race track with start AND finish line numbers
# Original only had numbers at the start - this shows progress better
print("Drawing improved race track...")
turtle.speed(10)
turtle.penup()
turtle.goto(-200, 250)

for step in range(20):
    # Write step number at START of each section
    turtle.write(step + 1, align='center')
    turtle.right(90)
    turtle.forward(10)
    turtle.pendown()

    # IMPROVEMENT #6: Longer dashed lines (30 dashes vs 15)
    # Makes the track look more professional
    for dash in range(30):
        turtle.forward(10)  # Longer dashes (10 vs 7)
        turtle.penup()
        turtle.forward(5)  # Bigger gaps (5 vs 3)
        turtle.pendown()

    turtle.penup()
    turtle.forward(20)  # Move to end of this section

    # IMPROVEMENT #7: Write step number at END too!
    # Now you can see progress from both sides
    turtle.pendown()
    turtle.write(step + 1, align='center')
    turtle.penup()

    # Move back to start the next lane
    turtle.backward(480)  # Go all the way back
    turtle.left(90)
    turtle.forward(20)  # Move down to next lane

    turtle.update()  # NEW: Show each lane as it is finished

# IMPROVEMENT #8: Random turtle order each race!
# Original always had red, blue, green, yellow in same order
# This shuffles the colors so each race is different
random.shuffle(colors)
print(f"Today's racers: {colors}")

# IMPROVEMENT #9: Using loops and math instead of hardcoded positions
# Original had: goto(-160, 100), goto(-160, 80), goto(-160, 60), goto(-160, 40)
# This calculates positions automatically based on how many turtles we have
for color in colors:
    # Calculate where this turtle should start
    start_y = players_start - len(players) * players_step
    create_turtle(color, start_y)

print(f"Created {len(players)} racing turtles!")

# IMPROVEMENT #10: More exciting race with variable speed
# Original: each turtle moved 1-5 steps
# New: each turtle moves 1-15 steps (more variation = more excitement!)
crashed = []  # NEW: Turtles that crash are out of the race

print("Ready... Set... GO!")
for turn in range(50):  # 50 turns instead of 100 (but turtles move faster)
    for player in players:
        if player in crashed:
            continue  # Crashed turtles stay where they crashed

        # NEW: Turn a little each step so turtles curve across the lanes
        player.right(random.randint(-10, 10))

        # Each turtle moves a random amount between 1-15
        player.forward(random.randint(1, 15))

        # NEW: If two turtles get too close, they both crash!
        for other in players:
            if other is not player and other not in crashed and player.distance(other) < 15:
                print(f"CRASH! {player.pencolor()} hit {other.pencolor()}!")
                crashed.extend([player, other])
                player.shape('circle')  # Crashed turtles turn into dots
                other.shape('circle')
                break

    turtle.update()  # NEW: Show all turtles moving together
    time.sleep(race_delay)  # NEW: Short pause so we can watch the race

    # NEW: Stop the race early if only one turtle (or none) is left
    if len(players) - len(crashed) <= 1:
        break

# IMPROVEMENT #11: Automatic winner detection!
# NEW: The winner is the last turtle left, or the one farthest to the right
survivors = [player for player in players if player not in crashed]
winner = None

if len(survivors) == 1:
    winner = survivors[0]
    print("Only one turtle is left!")
elif len(survivors) > 1:
    # xcor() is how far right the turtle is
    winner = max(survivors, key=lambda player: player.xcor())

# IMPROVEMENT #12: Winner celebration!
# Make the winning turtle do a victory spin
if winner:
    print(f"The winner is the {winner.pencolor()} turtle!")
    turtle.tracer(1)  # NEW: Turn animation back on to watch the spin
    winner.right(1710)  # Spin around multiple times (1710 = 4.75 full rotations)
else:
    print("Everyone crashed! No winner.")

print("Race complete!")
input('Press enter to quit')

# NEW IN THIS VERSION:
# - Turtles curve a little every step, so they drift into other lanes
# - Turtles that get too close crash and are out of the race
# - The winner is the last turtle left, or the farthest right survivor
# - tracer(0) + update() draws faster, and race_delay sets the race speed
